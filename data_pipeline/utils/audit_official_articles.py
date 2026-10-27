#!/usr/bin/env python3
"""Screen every exported article against independently downloaded official PDFs.

OCR/text extraction differences remain REVIEW_REQUIRED. No fuzzy score grants
PASS; this screening is not a completed legal review of clauses or tables.
"""
import collections
import csv
import difflib
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data_pipeline/data'
OUT = DATA / 'audit'
HEADING = re.compile(r'(?m)^[ \t]*(?:Điều|ĐIỀU)[ \t]+(\d+)[ \t]*[.:]([^\n]*)')


def norm(s):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', s)).strip()


def source_articles(path):
    text = path.read_text()
    lines = []
    page = 0
    for line in text.splitlines():
        match = re.fullmatch(r'\[\[PDF_PAGE_(\d+)\]\]', line.strip())
        if match:
            page = int(match[1])
            continue
        # Keep numeric lines (including page numbers): deleting them without
        # a layout check could silently remove a legal amount or table cell.
        if not line.strip():
            continue
        if 'CÔNG BÁO/Số' in line:
            continue
        lines.append((line, page))
    joined = '\n'.join(line for line, _ in lines)
    offsets, pos = [], 0
    for line, pg in lines:
        offsets.append((pos, pg))
        pos += len(line) + 1
    heads = list(HEADING.finditer(joined))
    result = []
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(joined)
        body = joined[head.start():end]
        # Tail structure belongs to the next chapter/annex/signature, not this
        # article. This does not strip references embedded inside legal prose.
        tail = re.search(r'(?m)^(?:(?:Chương|CHƯƠNG)\s+[IVXLCDM]+\b|(?:Mục|MỤC)\s+\d+\b|Nơi nhận\s*:|TM\.\s|KT\.\s|CHỦ TỊCH QUỐC HỘI\b|PHỤ LỤC\b|Phụ lục\b)', body)
        if tail:
            body = body[:tail.start()]
        pages = sorted({pg for off, pg in offsets if head.start() <= off < head.start() + len(body)})
        result.append({'number': int(head[1]), 'heading': head.group().strip(), 'text': body,
                       'pages': pages, 'source_text': str(path.relative_to(ROOT))})
    return result


def main():
    attachments = json.loads((OUT / 'attachment_download_manifest.json').read_text())
    sources = collections.defaultdict(list)
    for r in attachments:
        # Correction letter is a separate version relation, not the regulation.
        if r['label'] == 'TT_08_2021_TT_BGDDT_attachment_2':
            continue
        p = ROOT / r['response_file']
        textpath = p.with_suffix('.ocr.txt') if p.with_suffix('.ocr.txt').exists() else p.with_suffix('.txt')
        for article in source_articles(textpath):
            article.update(pdf=r['response_file'], url=r['requested_url'],
                           method='OCR_VISION_VI' if '.ocr.' in textpath.name else 'PDF_TEXT_LAYER')
            sources[r['document_number']].append(article)
    articles = [json.loads(line) for line in (DATA / '02_cleaned/parsed_legal_articles.jsonl').read_text().splitlines() if line.strip()]
    rows, evidence = [], []
    for rec in articles:
        candidates = [s for s in sources[rec['law_id']] if s['number'] == rec['article_number']]
        row = {'record_id': rec['record_id'], 'document_number': rec['law_id'],
               'article_number': rec['article_number'], 'is_annex': rec['is_annex'],
               'candidate_count': len(candidates), 'status': 'UNMATCHED_UNVERIFIED',
               'normalized_equal': False, 'similarity': '', 'source_pdf': '', 'pages': '',
               'source_heading': '', 'source_url': '', 'method': ''}
        if candidates:
            # Candidate ranking only. Multiple same-number articles are explicitly
            # ambiguous and cannot be certified by this numeric key.
            target = norm(rec['full_content'])
            pairs = [(difflib.SequenceMatcher(None, target, norm(s['text']), autojunk=True).ratio(), s) for s in candidates]
            ratio, src = max(pairs, key=lambda pair: pair[0])
            original = norm(src['text'])
            row.update(status='SCREENED_REQUIRES_REVIEW', normalized_equal=target == original,
                       similarity=round(ratio, 6), source_pdf=src['pdf'], pages=','.join(map(str, src['pages'])),
                       source_heading=src['heading'], source_url=src['url'], method=src['method'])
            edits = []
            if target != original:
                matcher = difflib.SequenceMatcher(None, target.split(), original.split(), autojunk=True)
                aa, bb = target.split(), original.split()
                for tag, i, j, k, l in matcher.get_opcodes():
                    if tag != 'equal':
                        edits.append({'op': tag, 'dataset': ' '.join(aa[i:j]), 'official_extraction': ' '.join(bb[k:l]),
                                      'dataset_context': ' '.join(aa[max(0, i-8):min(len(aa), j+8)])})
            evidence.append({'record_id': rec['record_id'], 'source_text': src['source_text'],
                             'source_pdf': src['pdf'], 'pages': src['pages'],
                             'candidate_count': len(candidates), 'differences': edits})
        rows.append(row)
    with (OUT / 'article_source_comparisons.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (OUT / 'article_source_differences.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
    summary = {'total_dataset_article_records': len(rows),
               'number_aligned_records': sum(r['candidate_count'] > 0 for r in rows),
               'normalized_equal_records': sum(r['normalized_equal'] for r in rows),
               'fully_legally_verified_records': 0,
               'reason': 'Automated OCR/PDF text screening is not full legal validation of clauses, points, annexes or tables.',
               'per_document': []}
    for number in dict.fromkeys(r['document_number'] for r in rows):
        rr = [r for r in rows if r['document_number'] == number]
        summary['per_document'].append({'document_number': number, 'dataset_records': len(rr),
            'official_heading_candidates': len(sources[number]),
            'number_aligned_records': sum(r['candidate_count'] > 0 for r in rr),
            'normalized_equal_records': sum(r['normalized_equal'] for r in rr),
            'unmatched_numbers': [r['article_number'] for r in rr if r['candidate_count'] == 0]})
    (OUT / 'article_screening_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
