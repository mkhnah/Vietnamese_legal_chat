#!/usr/bin/env python3
"""Extract text from saved audit PDFs, preserving physical page references.

Requires pypdf. For scanned PDFs, use audit_pdf_ocr.swift; empty extraction
must never be interpreted as missing provisions in the official document.
"""
import hashlib
import json
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'data_pipeline/data/audit'


def main():
    rows = []
    for name in ('attachment_download_manifest.json', 'status_attachment_manifest.json'):
        path = OUT / name
        if not path.exists():
            continue
        for rec in json.loads(path.read_text()):
            if not rec.get('is_pdf'):
                continue
            pdf = ROOT / rec['response_file']
            reader = PdfReader(pdf)
            pages = [p.extract_text() or '' for p in reader.pages]
            text = '\n'.join(f'\n[[PDF_PAGE_{i+1}]]\n{t}' for i, t in enumerate(pages))
            target = pdf.with_suffix('.txt')
            target.write_text(text, encoding='utf-8')
            rows.append({'document_number': rec['document_number'], 'pdf': str(pdf.relative_to(ROOT)),
                         'text': str(target.relative_to(ROOT)), 'pages': len(pages),
                         'characters': len(text), 'nonempty_pages': sum(len(t.strip()) > 50 for t in pages),
                         'text_sha256': hashlib.sha256(text.encode()).hexdigest()})
    (OUT / 'pdf_extraction_manifest.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
