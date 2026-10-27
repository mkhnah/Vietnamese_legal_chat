#!/usr/bin/env python3
"""Stage corpus text from immutable official artifacts, without inventing text.

Extraction keeps every non-whitespace character in HTML/Word body order.
Tables retain rows, cells, spans and a source artifact reference in a sidecar.
Run --promote only after reviewing the staged source validation results.
"""
import argparse
import hashlib
import json
import re
import subprocess
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from bs4 import BeautifulSoup, Tag, Comment, Doctype

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data_pipeline/data'
BASE = DATA / 'audit/remediation_20261026'
SOURCE = BASE / 'official'
STAGED = BASE / 'candidate_raw'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
ARTICLE = re.compile(r'^Điều\s+\d+[.:]')


def norm(text):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', text)).strip()


def chars(text):
    return ''.join(c for c in unicodedata.normalize('NFC', text)
                   if not c.isspace() and unicodedata.category(c) != 'Cf')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def split_heading(text, prefix):
    """A style boundary identifies an untitled article; no title is guessed."""
    text, prefix = norm(text), norm(prefix)
    if ARTICLE.match(prefix) and text.startswith(prefix) and text != prefix:
        return prefix + '\n' + text[len(prefix):].strip()
    return text


def html_text(path):
    soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
    for el in soup(['script','style','head']):
        el.decompose()
    for br in soup.find_all('br'):
        br.replace_with('\n')
    body = soup.body or soup
    pieces, tables = [], []

    def visit(el):
        if isinstance(el, (Comment, Doctype)):
            return
        if not isinstance(el, Tag):
            value = norm(str(el))
            if value:
                pieces.append(value)
            return
        if el.name == 'table':
            rows, spans = [], []
            for tr in el.find_all('tr'):
                if tr.find_parent('table') is not el:
                    continue
                cells = tr.find_all(['td','th'], recursive=False)
                rows.append([norm(c.get_text('',strip=False)) for c in cells])
                spans.append([{'rowspan':c.get('rowspan','1'), 'colspan':c.get('colspan','1')} for c in cells])
            pieces.extend('\t'.join(row) for row in rows)
            tables.append({'source_table_id':f'table-{len(tables)+1}', 'rows':rows, 'cell_spans':spans})
            return
        if el.name in ('p','h1','h2','h3','h4','h5','h6'):
            text = norm(el.get_text('',strip=False))
            if text:
                bold = el.find(['b','strong'])
                prefix = bold.get_text('',strip=False) if bold else ''
                pieces.append(split_heading(text, prefix))
            return
        # A div with only inline children must not get split inside words.
        if not el.find(['div','p','table','h1','h2','h3','h4','h5','h6'], recursive=False):
            value = norm(el.get_text('',strip=False))
            if value:
                pieces.append(value)
            return
        for child in el.children:
            visit(child)

    visit(body)
    text = '\n'.join(pieces).strip() + '\n'
    if chars(text) != chars(body.get_text('',strip=False)):
        raise ValueError(f'HTML character conservation failed: {path}')
    return text, tables, {'method':'HTML block/table extraction v1', 'character_conservation':True}


def word_text(path):
    docx = path if path.suffix == '.docx' else path.with_suffix('.converted.docx')
    if path.suffix == '.doc' and not docx.exists():
        subprocess.run(['textutil','-convert','docx','-output',str(docx),str(path)],check=True,capture_output=True)
    with zipfile.ZipFile(docx) as archive:
        body = ET.fromstring(archive.read('word/document.xml')).find(W+'body')
    pieces, tables = [], []

    def text(el):
        return ''.join((n.text or '') if n.tag == W+'t' else '\t' if n.tag == W+'tab' else '\n'
                       for n in el.iter() if n.tag in (W+'t', W+'tab', W+'br'))

    def paragraph(p):
        value = norm(text(p))
        prefix = ''
        for run in p.findall(W+'r'):
            part = text(run)
            props = run.find(W+'rPr')
            bold = props.find(W+'b') if props is not None else None
            if bold is not None and bold.get(W+'val','true') not in ('false','0'):
                prefix += part
            elif part.strip():
                break
        return split_heading(value, prefix)

    for el in body:
        if el.tag == W+'p':
            value = paragraph(el)
            if value:
                pieces.append(value)
        elif el.tag == W+'tbl':
            rows, spans = [], []
            for tr in el.findall(W+'tr'):
                cells, cell_spans = [], []
                for tc in tr.findall(W+'tc'):
                    cells.append(norm(' '.join(text(p) for p in tc.findall(W+'p'))))
                    props = tc.find(W+'tcPr')
                    grid = props.find(W+'gridSpan') if props is not None else None
                    cell_spans.append({'colspan':grid.get(W+'val','1') if grid is not None else '1'})
                rows.append(cells); spans.append(cell_spans)
            pieces.extend('\t'.join(row) for row in rows)
            tables.append({'source_table_id':f'table-{len(tables)+1}', 'rows':rows, 'cell_spans':spans})
    value = '\n'.join(pieces).strip()+'\n'
    if chars(value) != chars(text(body)):
        raise ValueError(f'Word character conservation failed: {path}')
    return value, tables, {'method':'textutil DOC→DOCX + XML paragraph/table extraction v1',
                          'character_conservation':True, 'converted_docx_sha256':sha(docx)}


def pdf_text(path):
    import fitz
    doc = fitz.open(path)
    pieces, ignored, tables = [], [], []
    for page_index, page in enumerate(doc):
        detected = page.find_tables().tables
        page_tables = []
        for table in detected:
            rows = [[norm(cell or '') for cell in row] for row in table.extract()]
            if path.name == 'congbao_full.pdf' and page_index >= 16:
                # The appendix has seven vertical columns but almost no inner
                # horizontal rules. Native detection merges many violations.
                # Recover row starts from the printed TT column, retaining a
                # blank-TT continuation on page 20 instead of guessing its ID.
                bounds = [65,90.1,279.24,312.24,342.24,376.68,409.68,532]
                top = table.rows[2].bbox[3]
                words = [w for w in page.get_text('words', sort=True)
                         if w[1] >= top and w[3] <= table.bbox[3]+1]
                anchors = sorted((w[1], w[4]) for w in words
                                 if w[0] < 90 and w[4].isdigit())
                starts = [top] + [y-1 for y,num in anchors if y > top+8]
                starts = sorted(set(starts))
                body_rows = []
                for ri, y in enumerate(starts):
                    bottom = starts[ri+1] if ri+1 < len(starts) else table.bbox[3]+1
                    cells = []
                    for x0,x1 in zip(bounds,bounds[1:]):
                        selected = [w for w in words if y <= w[1] < bottom and x0 <= (w[0]+w[2])/2 < x1]
                        selected.sort(key=lambda w:(round(w[1]/2),w[0]))
                        cells.append(norm(' '.join(w[4] for w in selected)))
                    if any(cells):
                        body_rows.append(cells)
                rows = rows[:3] + body_rows
            if rows:
                page_tables.append((table.bbox, rows))
                tables.append({'source_table_id':f'pdf-page-{page_index+1}-table-{len(page_tables)}',
                               'source_page':page_index+1,'bbox':list(table.bbox),'rows':rows})
        emitted = set()
        for block in page.get_text('dict', sort=True)['blocks']:
            if 'lines' not in block:
                continue
            block_pieces = []
            previous_heading = False
            for line in block['lines']:
                cx,cy=(line['bbox'][0]+line['bbox'][2])/2,(line['bbox'][1]+line['bbox'][3])/2
                match = next((i for i,(rect,rows) in enumerate(page_tables)
                              if rect[0]<=cx<=rect[2] and rect[1]<=cy<=rect[3]),None)
                if match is not None:
                    if match not in emitted:
                        block_pieces.extend('\t'.join(row) for row in page_tables[match][1])
                        emitted.add(match)
                    continue
                spans = line['spans']
                text = norm(''.join(s['text'] for s in spans))
                if not text:
                    continue
                if 'CÔNG BÁO/Số' in text or (text.isdigit() and (line['bbox'][1] < 65 or line['bbox'][1] > page.rect.height-45)):
                    ignored.append({'page':page_index+1,'text':text,'reason':'gazette_running_header_or_page_number'})
                    continue
                prefix = ''
                for span in spans:
                    if span['flags'] & 16:
                        prefix += span['text']
                    elif span['text'].strip():
                        break
                all_bold = all((span['flags'] & 16) or not span['text'].strip() for span in spans)
                if previous_heading and all_bold and not re.match(r'^(?:Điều|Chương|Mục|Phần|QUY CHẾ)\b',text):
                    block_pieces[-1] += ' ' + text
                else:
                    block_pieces.append(split_heading(text, prefix))
                previous_heading = all_bold and (ARTICLE.match(text) is not None or previous_heading)
            if block_pieces:
                pieces.append('\n'.join(block_pieces))
    # Hard wraps are presentation only; all retained characters remain in order.
    value = '\n\n'.join(pieces).strip()+'\n'
    if len(value) < 1000:
        raise ValueError('PDF has no usable text layer; OCR must not be promoted as verified text')
    return value, tables, {'method':'PyMuPDF text-layer/styled article boundaries + native table-cell extraction v1',
                      'pages':len(doc), 'ignored_running_headers':ignored,
                      'character_conservation':'all retained text-layer spans; page furniture explicitly listed'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--promote',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((DATA/'law_metadata.json').read_text())
    artifacts = {d['document_number']:d for d in json.loads((SOURCE/'manifest.json').read_text())}
    results = []
    for meta in metadata:
        n = meta['document_number']
        if n == '2699/QĐ-BCT':
            curated = SOURCE / meta['id'] / 'verified_transcription.json'
            if not curated.exists():
                print(n,'NOT_STAGED: requires verified transcription')
                continue
            entry = json.loads(curated.read_text())
            value, tables = entry['text'], entry['tables']
            source_files = entry['source_files']
            method = {'method':'Visually checked transcription of archived official MOIT PDF pages 1–7',
                      'character_conservation':'manual visual comparison recorded in transcription sidecar'}
        else:
            doc = artifacts[n]
            aa = doc['artifacts']
            if n == '08/2021/TT-BGDĐT':
                chosen = next(a for a in aa if a['file'].endswith('.pdf'))
                value,tables,method = pdf_text(ROOT/chosen['file'])
            elif n == '10/2016/TT-BGDĐT':
                evidence = json.loads((SOURCE/meta['id']/'congbao_pdf_manifest.json').read_text())
                chosen = {'source_url':evidence['url'],'file':evidence['file'],
                          'sha256':evidence['sha256'],'method':'GET PDF linked by Official Gazette'}
                value,tables,method = pdf_text(ROOT/chosen['file'])
            elif n in ('74/2024/NĐ-CP','81/2021/NĐ-CP'):
                chosen = next(a for a in aa if a['file'].endswith('.doc'))
                word_value,word_tables,word_method = word_text(ROOT/chosen['file'])
                body = next(a for a in aa if a['related_type']==5 and a['file'].endswith('.html'))
                html_value,tables,html_method = html_text(ROOT/body['file'])
                value=word_value
                # The portal HTML for ND74 repeats its final responsibility
                # sentence. Use the original Word text as authority, restoring
                # table whitespace only when every character matches exactly.
                for table in tables:
                    literal='\n'.join('\t'.join(row) for row in table['rows'])
                    positions=[i for i,c in enumerate(value) if not c.isspace() and unicodedata.category(c)!='Cf']
                    compact=chars(value);needle=chars(literal)
                    start=compact.find(needle)
                    if start<0 or compact.count(needle)!=1:
                        raise ValueError('Table does not match original Word character sequence: '+n)
                    a,b=positions[start],positions[start+len(needle)-1]+1
                    value=value[:a]+literal+value[b:]
                if chars(value)!=chars(word_value):
                    raise ValueError('Word/table restoration changed original characters: '+n)
                source_files = [body,chosen]
                method=dict(word_method,method='Original Word body and annexes; exact-character-matched HTML table whitespace',
                            table_extraction=html_method,character_conservation=True)
            else:
                chosen = next(a for a in aa if a['related_type']==5 and a['file'].endswith('.html'))
                value,tables,method = html_text(ROOT/chosen['file'])
            if n not in ('74/2024/NĐ-CP','81/2021/NĐ-CP'):
                source_files = [chosen]
        target = STAGED / meta['domain'] / Path(meta['file_raw_path']).name
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(value,encoding='utf-8')
        result = {'law_id':n,'raw_path':meta['file_raw_path'],'staged_path':str(target.relative_to(ROOT)),
                  'canonical_sha256':sha(target),'characters':len(value),'source_files':source_files,
                  'extraction':method,'tables':tables,'version_kind':'original',
                  'verification_scope':'source extraction and internal lineage; independent legal expert review not asserted'}
        results.append(result)
        print(n,'staged',len(value),'chars',len(tables),'tables')
    (BASE/'source_extraction_manifest.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    if args.promote:
        if len(results)!=15:
            raise ValueError('Refusing promotion: all 15 documents must be staged')
        if not (BASE/'baseline_before_fixes.tar.gz').exists():
            raise ValueError('Refusing promotion without original baseline archive')
        for result in results:
            target = ROOT/result['raw_path']
            target.write_bytes((ROOT/result['staged_path']).read_bytes())
        print('Promoted 15 original-source transcriptions; baseline retained.')


if __name__ == '__main__':
    main()
