#!/usr/bin/env python3
"""Download public official artifacts via the current vbpl.vn portal.

Only public search/detail/file-list operations are invoked. Temporary signed
download query strings are never saved or logged. Corpus files are not edited.
The operation identifiers below are public client read functions discovered in
the portal bundle, not authentication credentials. Fail closed when they change.
"""
import concurrent.futures
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import requests

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'data_pipeline/data/audit/remediation_20261026/official'
PORTAL = 'https://vbpl.vn/'
READ_ACTIONS = {
    'search': 'c529d164f28418e5898a834422629e64c6816af1',
    'detail': '0fb12b3561faa05adec51a82efb3e4f4f427f07b',
    'files': '7b29f485c8e43b71a94bfc11b54459d7e27293e6',
    'related': 'ae8ddf86413544ad267f753f6b61a5f71dd260b2',
}
IDS = {'45/2019/QH14':'139264', '145/2020/NĐ-CP':'152668',
       '12/2022/NĐ-CP':'153913', '74/2024/NĐ-CP':'168670',
       '38/2022/NĐ-CP':'154245', '43/2019/QH14':'136042',
       '34/2018/QH14':'137459', '08/2021/TT-BGDĐT':'147704',
       '10/2016/TT-BGDĐT':'106917', '81/2021/NĐ-CP':'149789',
       '97/2023/NĐ-CP':'167499', '91/2015/QH13':'95942',
       '27/2023/QH15':'169032', '25/2018/TT-BCT':'132200'}


def unsigned(url):
    p = urlsplit(url)
    return urlunsplit((p.scheme, p.netloc, p.path, '', ''))


def redact(value):
    if isinstance(value, str):
        return re.sub(r'(https?[^"\s]*?)\?X-Amz-[^"\s]*', r'\1', value)
    if isinstance(value, list):
        return [redact(v) for v in value]
    if isinstance(value, dict):
        return {k: redact(v) for k, v in value.items() if k != 'presignedUrl'}
    return value


def read_action(kind, params):
    response = requests.post(PORTAL, headers={
        'User-Agent':'Mozilla/5.0', 'Accept':'text/x-component',
        'Content-Type':'text/plain;charset=UTF-8', 'Origin':PORTAL.rstrip('/'),
        'Next-Action':READ_ACTIONS[kind]},
        data=json.dumps(params, ensure_ascii=False).encode('utf-8'), timeout=75)
    response.raise_for_status()
    text = response.content.decode('utf-8')
    # Detail HTML may be an RSC text payload immediately before record 1, not
    # newline-delimited. Parse only the explicit action-result JSON container.
    matches = list(re.finditer(r'(?<![0-9a-f])1:(?=[\[{])', text))
    for match in matches:
        try:
            result, _ = json.JSONDecoder().raw_decode(text[match.end():])
            return result
        except json.JSONDecodeError:
            continue
    raise ValueError(f'No JSON result for public {kind} operation')


def fetch_document(meta):
    number = meta['document_number']
    if number not in IDS:
        return None
    ident = IDS[number]
    folder = OUT / meta['id']
    folder.mkdir(parents=True, exist_ok=True)
    detail = read_action('detail', [ident])
    if detail.get('docNum') != number:
        raise ValueError(f'Official document identity mismatch for {number}')
    (folder / 'detail.json').write_text(json.dumps(redact(detail), ensure_ascii=False, indent=2)+'\n')
    files = read_action('files', [ident])
    safe_files = []
    for i, info in enumerate(files):
        url = info.get('presignedUrl')
        if not url:
            continue
        ext = Path(info['fileName']).suffix.lower()
        if ext not in ('.pdf', '.html', '.doc', '.docx', '.xml'):
            continue
        public_url = unsigned(url)
        response = requests.get(public_url, timeout=90)
        if response.status_code != 200:
            response = requests.get(url, timeout=90)
        response.raise_for_status()
        artifact = folder / f'{i:02d}_{info.get("relatedType") or "meta"}{ext}'
        artifact.write_bytes(response.content)
        safe_files.append({'source_url':public_url, 'portal_file_name':info['fileName'],
            'related_type':info.get('relatedType'), 'file':str(artifact.relative_to(ROOT)),
            'sha256':hashlib.sha256(response.content).hexdigest(), 'bytes':len(response.content),
            'retrieved_at':datetime.now().astimezone().isoformat(),
            'method':'GET official public artifact referenced by vbpl.vn file-list action'})
    result = {'document_number':number, 'portal_document_id':ident,
              'portal_url':f'https://vbpl.vn/van-ban/chi-tiet/{ident}',
              'detail_file':str((folder/'detail.json').relative_to(ROOT)), 'artifacts':safe_files}
    (folder/'manifest.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(number, 'official artifacts',len(safe_files), 'status', detail.get('effStatus',{}).get('name'), flush=True)
    return result


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    metadata = json.loads((ROOT/'data_pipeline/data/law_metadata.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows = [r for r in pool.map(fetch_document, metadata) if r]
    (OUT/'manifest.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
