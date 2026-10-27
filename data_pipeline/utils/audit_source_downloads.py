#!/usr/bin/env python3
"""Read-only source collection for the 2026-10-26 audit; never edits corpus files.

Run with a Python environment containing requests and beautifulsoup4.
Saves exact HTTP response bytes, extracted page text, links and request outcomes.
HTTP 200 is deliberately NOT treated as legal verification.
"""
import concurrent.futures
import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'data_pipeline/data/audit'
DOCIDS = {
    '45/2019/QH14': 198540, '145/2020/NĐ-CP': 201967,
    '12/2022/NĐ-CP': 205182, '74/2024/NĐ-CP': 210536,
    '38/2022/NĐ-CP': 205950, '43/2019/QH14': 197310,
    '34/2018/QH14': 206102, '08/2021/TT-BGDĐT': 203159,
    '10/2016/TT-BGDĐT': 184784, '81/2021/NĐ-CP': 203950,
    '97/2023/NĐ-CP': 209344, '91/2015/QH13': 183188,
    '27/2023/QH15': 209627, '25/2018/TT-BCT': 195145,
}
MOIT = 'https://moit.gov.vn/van-ban-phap-luat/van-ban-dieu-hanh/quyet-dinh-quy-dinh-ve-gia-ban-dien.html'


def fetch(item):
    label, number, url = item
    record = {'label': label, 'document_number': number, 'requested_url': url,
              'checked_at': datetime.now().astimezone().isoformat(),
              'method': 'requests GET; User-Agent Mozilla/5.0; timeout 45s',
              'verification_status': 'UNVERIFIED'}
    try:
        r = requests.get(url, timeout=45, headers={'User-Agent': 'Mozilla/5.0'})
        record.update(http_status=r.status_code, final_url=r.url,
                      sha256=hashlib.sha256(r.content).hexdigest(), bytes=len(r.content))
        suffix = '.pdf' if r.content.startswith(b'%PDF') else '.html'
        path = OUT / 'sources' / (label + suffix)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(r.content)
        record['response_file'] = str(path.relative_to(ROOT))
        if suffix == '.html':
            r.encoding = 'utf-8'
            soup = BeautifulSoup(r.text, 'html.parser')
            record['title'] = soup.title.get_text(' ', strip=True) if soup.title else ''
            record['links'] = [
                {'text': a.get_text(' ', strip=True), 'url': urljoin(r.url, a.get('href', a.get('src', '')))}
                for a in soup.select('a[href], iframe[src]')
                if any(x in a.get('href', a.get('src', '')).lower()
                       for x in ('.pdf', '.doc', 'download', 'upload', 'attach'))]
            for el in soup(['script', 'style']):
                el.decompose()
            text = soup.get_text('\n', strip=True)
            (OUT / 'sources' / (label + '.txt')).write_text(text, encoding='utf-8')
            record['contains_document_number'] = number in text
        else:
            record['is_pdf'] = True
    except Exception as exc:
        record['error'] = f'{type(exc).__name__}: {exc}'
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--attachments', action='store_true')
    args = parser.parse_args()
    if args.attachments:
        pages = json.loads((OUT / 'source_download_manifest.json').read_text())
        tasks = []
        for rec in pages:
            if not rec['label'].endswith('_official'):
                continue
            links = rec.get('links', [])
            if rec['document_number'] == '2699/QĐ-BCT':
                links = links[:1]
            for i, link in enumerate(links, 1):
                tasks.append((rec['label'].replace('_official', f'_attachment_{i}'),
                              rec['document_number'], link['url'].split('#')[0]))
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            records = list(pool.map(fetch, tasks))
        (OUT / 'attachment_download_manifest.json').write_text(
            json.dumps(records, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        for rec in records:
            print(rec['label'], rec.get('http_status', 'ERROR'),
                  rec.get('bytes', 0), 'PDF=', rec.get('is_pdf', False))
        return
    metadata = json.loads((ROOT / 'data_pipeline/data/law_metadata.json').read_text())
    tasks = []
    for m in metadata:
        tasks.append((m['id'] + '_metadata', m['document_number'], m['source_url']))
        url = ('https://vanban.chinhphu.vn/?pageid=27160&docid=' + str(DOCIDS[m['document_number']])
               if m['document_number'] in DOCIDS else MOIT)
        tasks.append((m['id'] + '_official', m['document_number'], url))
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        records = list(pool.map(fetch, tasks))
    (OUT / 'source_download_manifest.json').write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for rec in records:
        print(rec['label'], rec.get('http_status', 'ERROR'), rec.get('bytes', 0),
              'number_present=', rec.get('contains_document_number', False),
              'attachments=', len(rec.get('links', [])))


if __name__ == '__main__':
    main()
