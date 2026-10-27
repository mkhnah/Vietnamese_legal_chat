#!/usr/bin/env python3
"""Rebuild the 15 original document snapshots from archived official sources.

Run rebuild_verified_corpus.py --promote first. This script never downloads or
substitutes a consolidated/current version for a historical original.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT/'data_pipeline/data'
BASE = DATA/'audit/remediation_20261026'
COUNTS = dict(zip(['45/2019/QH14','145/2020/NĐ-CP','12/2022/NĐ-CP','74/2024/NĐ-CP',
    '38/2022/NĐ-CP','43/2019/QH14','34/2018/QH14','08/2021/TT-BGDĐT',
    '10/2016/TT-BGDĐT','81/2021/NĐ-CP','97/2023/NĐ-CP','91/2015/QH13',
    '27/2023/QH15','25/2018/TT-BCT','2699/QĐ-BCT'],
    [220,115,64,5,5,115,3,3,3,33,3,689,198,2,4]))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def update_catalog():
    metas = json.loads((DATA/'law_metadata.json').read_text())
    extraction = {e['law_id']:e for e in json.loads((BASE/'source_extraction_manifest.json').read_text())}
    relationships = {
        '74/2024/NĐ-CP':('replaced_by','293/2025/NĐ-CP','2026-01-01',215832),
        '81/2021/NĐ-CP':('replaced_by','238/2025/NĐ-CP','2025-09-03',215169),
        '97/2023/NĐ-CP':('replaced_by','238/2025/NĐ-CP','2025-09-03',215169),
        '12/2022/NĐ-CP':('replaced_by','283/2026/NĐ-CP','2026-09-10',218871),
        '25/2018/TT-BCT':('repealed_by','60/2025/TT-BCT','2025-12-02',216125),
        '2699/QĐ-BCT':('tariff_superseded_by','1279/QĐ-BCT','2025-05-10',213617),
        '34/2018/QH14':('amended_framework_replaced_by','125/2025/QH15','2026-01-01',216506),
        '43/2019/QH14':('amended_by','123/2025/QH15','2026-01-01',216504),
        '27/2023/QH15':('effective_date_amended_by','43/2024/QH15','2024-08-01',211201),
    }
    rows=[]
    for m in metas:
        lid=m['document_number']; e=extraction[lid]
        if sha(ROOT/m['file_raw_path']) != e['canonical_sha256']:
            raise ValueError('Raw does not match staged official extraction: '+lid)
        detail_path=BASE/'official'/m['id']/'detail.json'
        if detail_path.exists():
            d=json.loads(detail_path.read_text())
            m['source_url']='https://vbpl.vn/van-ban/chi-tiet/'+d['id']
            m['official_title']=d['title']
            m['issue_date']=d['issueDate'][:10]
            m['effective_date']=d['effFrom'][:10]
            m['official_status']=d['effStatus']['name']
            m['status']='Hết hiệu lực' if d['effStatus']['name']=='Hết hiệu lực toàn bộ' else d['effStatus']['name']
            m['expiry_date']=d['effTo'][:10] if d.get('effTo') else None
        else:
            m['official_title']='Quyết định quy định về giá bán điện'
            m['status']='Biểu giá đã được thay thế'
            m['official_status']='Biểu giá được thay thế từ 2025-05-10; chưa xác minh toàn bộ lịch sử quyết định'
        if lid=='10/2016/TT-BGDĐT':
            m['title']='Thông tư 10/2016/TT-BGDĐT ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy'
        m.update(total_articles=COUNTS[lid],last_verified_at='2026-10-26',version_kind='original',
                 temporal_scope='document_snapshot',current_law_eligible=False,
                 source_artifacts=e['source_files'],raw_sha256=e['canonical_sha256'],
                 source_extraction_manifest=str((BASE/'source_extraction_manifest.json').relative_to(ROOT)))
        m['main_article_count']=COUNTS[lid]
        m['attached_regulation_article_count']={'08/2021/TT-BGDĐT':22,'10/2016/TT-BGDĐT':23}.get(lid,0)
        m['annex_form_article_count']=18 if lid=='145/2020/NĐ-CP' else 0
        m['description']='Bản gốc lưu trữ của '+m['title']+'. Chưa hợp nhất sửa đổi; không dùng để khẳng định pháp luật hiện hành.'
        m['version_relationships']=[]
        if lid in relationships:
            kind,target,date,docid=relationships[lid]
            m['version_relationships'].append({'relationship':kind,'document_number':target,'effective_from':date,
                'source_url':f'https://vanban.chinhphu.vn/?pageid=27160&docid={docid}',
                'qualification':'Original provision and transition rules must be checked; not a consolidated version.'})
        if lid=='27/2023/QH15':
            m['original_effective_date']='2025-01-01'
        if lid=='08/2021/TT-BGDĐT':
            pdf=DATA/'audit/sources/TT_08_2021_TT_BGDDT_attachment_2.pdf'
            m['version_relationships'].append({'relationship':'corrected_by','document_number':'2684/BGDĐT-GDĐH',
                'effective_from':'2024-06-05','source_url':'https://congbao.chinhphu.vn/van-ban/cong-van-so-2684-bgddt-gddh-42032.htm',
                'artifact_file':str(pdf.relative_to(ROOT)),'sha256':sha(pdf),
                'scope':'Article 2 legal identifier correction; preserved separately, not silently applied to original.'})
        m['valid_from']=m['effective_date']
        m['valid_to']=m.get('expiry_date') or next((r['effective_from'] for r in m['version_relationships']
            if r['relationship'] in ('replaced_by','repealed_by','tariff_superseded_by')),None)
        if lid=='34/2018/QH14':
            m['temporal_review_note']='Portal declares còn hiệu lực, while Law 125/2025 replaces the amended framework subject to transitions; current applicability is not certified.'
        text=(ROOT/m['file_raw_path']).read_text()
        row={k:m.get(k,'') for k in ['document_number','title','domain','document_type','issuing_authority','issue_date','effective_date','status','total_articles','source_url','last_verified_at']}
        row.update(file_name=Path(m['file_raw_path']).name,sha256=sha(ROOT/m['file_raw_path']),
                   file_size_bytes=(ROOT/m['file_raw_path']).stat().st_size,word_count=len(text.split()),
                   validation_status='SOURCE_EXTRACTED_NOT_EXPERT_CERTIFIED')
        rows.append(row)
    write_json(DATA/'law_metadata.json',metas)
    with (DATA/'01_raw/manifest.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    return metas


def attach_provenance(record, meta):
    annex=record.get('is_annex',False)
    component='body'
    if annex:
        match=re.search(r'ANNEX-([^:]+)',record['record_id'])
        component='regulation' if record['law_id'] in ('08/2021/TT-BGDĐT','10/2016/TT-BGDĐT') and record.get('record_type')=='article' else 'annex-'+(match[1] if match else str(record.get('unit_number','PL')))
    record['document_component_id']=meta['id']+'::'+component
    record['content_kind']='form_template' if annex and record['law_id']=='145/2020/NĐ-CP' else 'original_source_text'
    if record['content_kind']=='form_template':
        from data_pipeline.utils.validate_coverage import get_record_scope
        record['template_id']=get_record_scope(record)
    record.update(source_url=meta['source_url'],source_artifacts=meta['source_artifacts'],
        source_hash=meta['raw_sha256'],version_kind='original',temporal_scope='document_snapshot',
        current_law_eligible=False,validity_as_of='2026-10-26',version_relationships=meta['version_relationships'],
        valid_from=meta['valid_from'],valid_to=meta['valid_to'],
        source_content_sha256=hashlib.sha256(record['full_content'].encode()).hexdigest(),
        source_verification={'status':'source_compared','scope':'artifact extraction and exact cleaned-source slice',
                             'independent_legal_review':False})
    return record


def export_supplements(metas):
    """Export complete annex blocks, with their actual title and source lines.

    Full annexes containing contract/form articles intentionally overlap their
    article projections. Attached regulations already exported as articles do not.
    """
    from data_pipeline.utils.clean_and_parse_laws import ANNEX_PATTERN
    out=[]
    for meta in metas:
        path=ROOT/meta['file_raw_path']
        lines=path.read_text().splitlines()
        starts=[i for i,l in enumerate(lines) if ANNEX_PATTERN.match(l.strip())]
        for j,start in enumerate(starts):
            end=starts[j+1] if j+1<len(starts) else len(lines)
            if lines[start].strip().startswith(('QUY CHẾ','Quy chế')):
                continue
            title=lines[start].strip()
            number=title.split()[2] if len(title.split())>2 else ''
            unit='PL'+('-'+number if number else '')
            rec=dict(record_id=meta['id']+'::SUPPLEMENT::'+str(start+1),law_id=meta['document_number'],
                law_name=meta['title'],domain=meta['domain'],record_type='annex',article_number=unit,
                unit_number=unit,article_title=None,annex_title=title,is_annex=True,
                source_file=path.name,source_span={'start_line':start+1,'end_line':end},
                cleaned_source_file=str(path.relative_to(ROOT)),part=None,chapter=None,section=None,
                full_content='\n'.join(l.strip(' ') for l in lines[start:end] if l.strip()),clauses=[],
                context_path=[meta['title'],title],status=meta['status'])
            out.append(attach_provenance(rec,meta))
            extraction=json.loads((BASE/'source_extraction_manifest.json').read_text())
            evidence=next(e for e in extraction if e['law_id']==meta['document_number'])
            rec['source_tables']=evidence['tables']
            rec['table_serialization']='TSV; blank cells retained; original cell spans in source_tables'
    target=DATA/'02_cleaned/parsed_legal_supplements.jsonl'
    target.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
    return out


def main():
    from data_pipeline.utils.clean_and_preprocess import preprocess_corpus
    from data_pipeline.utils.clean_legal_noise import process_all_documents,generate_audit_report
    from data_pipeline.utils.clean_and_parse_laws import run_statutory_parsing_pipeline
    from data_pipeline.utils.export_jsonl import export_all_articles_to_jsonl
    metas=update_catalog()
    preprocess_corpus()
    noise_audit=process_all_documents()
    write_json(BASE/'noise_removals.json',noise_audit)
    generate_audit_report(noise_audit)
    run_statutory_parsing_pipeline();export_all_articles_to_jsonl()
    supplements=export_supplements(metas)
    print('Supplement annex blocks:',len(supplements))


if __name__=='__main__':
    import sys
    sys.path.insert(0,str(ROOT))
    main()
