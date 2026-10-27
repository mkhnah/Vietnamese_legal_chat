#!/usr/bin/env python3
"""Independent, offline, read-only corpus audit. Writes only data/audit.

Does not infer legal authenticity from byte hashes, counts, or unit tests.
Reports literal normalized comparisons as evidence, never as a legal PASS.
"""
import ast
import collections
import csv
import hashlib
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data_pipeline/data'
OUT = DATA / 'audit'


def norm(s):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', s)).strip()


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read_jsonl(p):
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]


def walk(n):
    yield n
    for c in n.get('children', []):
        yield from walk(c)


def ordered_subsequence(needle, haystack):
    it = iter(haystack)
    return all(any(x == token for x in it) for token in needle)


def main():
    OUT.mkdir(exist_ok=True)
    meta = json.loads((DATA / 'law_metadata.json').read_text())
    articles = read_jsonl(DATA / '02_cleaned/parsed_legal_articles.jsonl')
    chunks = read_jsonl(DATA / '03_chunks/legal_chunks.jsonl')
    manifest = {r['document_number']: r for r in csv.DictReader((DATA / '01_raw/manifest.csv').open())}
    groupkey = lambda r: (r['law_id'], r['article_number'], r.get('is_annex'), r.get('annex_title'))
    agroups, cgroups = collections.defaultdict(list), collections.defaultdict(list)
    for r in articles:
        agroups[groupkey(r)].append(r)
    for c in chunks:
        cgroups[groupkey(c)].append(c)
    summary = {'documents': [], 'article_records': len(articles), 'chunks': len(chunks),
               'duplicate_record_ids': len(articles) - len({r['record_id'] for r in articles}),
               'duplicate_chunk_ids': len(chunks) - len({r['chunk_id'] for r in chunks}),
               'ambiguous_article_groups': [], 'chunk_checks': [], 'suspicious_structure_nodes': []}
    for key, group in agroups.items():
        if len(group) > 1:
            summary['ambiguous_article_groups'].append({'key': key, 'record_ids': [r['record_id'] for r in group]})
    for m in meta:
        raw = ROOT / m['file_raw_path']
        clean = DATA / '02_clean' / m['domain'] / raw.name
        cleaned = DATA / '02_cleaned' / m['domain'] / raw.name
        tree = json.loads((DATA / '02_cleaned/parsed_trees' / m['domain'] / raw.with_suffix('.json').name).read_text())
        rs = [r for r in articles if r['law_id'] == m['document_number']]
        cs = [c for c in chunks if c['law_id'] == m['document_number']]
        summary['documents'].append({
            'document_number': m['document_number'], 'raw_path': m['file_raw_path'],
            'raw_sha256': sha(raw), 'clean_sha256': sha(clean), 'cleaned_sha256': sha(cleaned),
            'raw_bytes': raw.stat().st_size, 'manifest_hash_matches': sha(raw) == manifest[m['document_number']]['sha256'],
            'metadata_articles': m['total_articles'], 'manifest_heading_count': int(manifest[m['document_number']]['total_articles']),
            'parsed_articles': len(rs), 'main_articles': sum(not r.get('is_annex') for r in rs),
            'chunks': len(cs), 'all_source_hashes_match_raw': all(r.get('source_hash') == sha(raw) for r in rs + cs),
            'false_part_article_contexts': sum(bool(r.get('part')) and len(r['part']) > 80 for r in rs),
        })
        for node in walk(tree):
            if node['node_type'] == 'PART' and len(node.get('full_title', '')) > 80:
                span = node['source_span']
                summary['suspicious_structure_nodes'].append({
                    'document_number': m['document_number'], 'source': str(cleaned.relative_to(ROOT)),
                    'node_id': node['node_id'], 'span': span, 'full_title': node['full_title'],
                    'text': node.get('text'), 'children': len(node.get('children', []))})
    for c in chunks:
        group = agroups.get(groupkey(c), [])
        body = c['chunk_text']
        header_ok = body.startswith(c['chunk_header'] + '\n\n')
        if header_ok:
            body = body[len(c['chunk_header']):].strip()
        exact = any(norm(body) in norm(r['full_content']) for r in group)
        ordered = any(ordered_subsequence(norm(body).split(), norm(r['full_content']).split()) for r in group)
        # Repeated intros are an intentional chunking design. Flag them for review
        # instead of declaring altered legal text merely because not contiguous.
        line_ok = any(all(norm(line) in norm(r['full_content']) for line in body.splitlines() if line.strip()) for r in group)
        summary['chunk_checks'].append({'chunk_id': c['chunk_id'], 'document_number': c['law_id'],
            'article_number': c['article_number'], 'header_ok': header_ok, 'source_candidates': len(group),
            'normalized_contiguous_excerpt': exact, 'ordered_token_subsequence': ordered,
            'all_lines_in_source': line_ok})
    # Demonstrate whether current raw files are literal generator inputs, without
    # importing or executing a script that would overwrite the original corpus.
    script = ast.parse((ROOT / 'data_pipeline/utils/collect_scoped_laws.py').read_text())
    literals = {n.targets[0].id: n.value.value for n in ast.walk(script)
                if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
                and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)}
    summary['generator_literal_matches'] = []
    for n in ast.walk(script):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'save_raw' and len(n.args) == 3:
            domain, filename, value = n.args
            if isinstance(domain, ast.Constant) and isinstance(filename, ast.Constant) and isinstance(value, ast.Name) and value.id in literals:
                p = DATA / '01_raw' / domain.value / filename.value
                if p.exists() and norm(p.read_text()) == norm(literals[value.id]):
                    summary['generator_literal_matches'].append(str(p.relative_to(ROOT)))
    before = json.loads((OUT / 'corpus_hashes_before.json').read_text())
    summary['original_corpus_unchanged'] = all((ROOT / p).exists() and sha(ROOT / p) == s for p, s in before.items())
    summary['original_files_checked'] = len(before)
    (OUT / 'lineage_checks.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in summary.items() if k not in ('documents', 'chunk_checks', 'suspicious_structure_nodes', 'ambiguous_article_groups')}, ensure_ascii=False, indent=2))
    checks = summary['chunk_checks']
    print('Chunk contiguous excerpts:', sum(x['normalized_contiguous_excerpt'] for x in checks))
    print('Chunk all lines in source:', sum(x['all_lines_in_source'] for x in checks))
    print('Chunk ordered subsequences:', sum(x['ordered_token_subsequence'] for x in checks))
    print('Ambiguous groups:', len(summary['ambiguous_article_groups']))


if __name__ == '__main__':
    main()
