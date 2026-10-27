#!/usr/bin/env python3
"""Fail-closed artifact → raw → source span → JSONL → chunk validation.

Technical conservation is distinct from independent legal expert certification.
"""
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
DATA=ROOT/'data_pipeline/data'
BASE=DATA/'audit/remediation_20261026'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_jsonl(path):
    return [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]


def validate_source_records(records):
    catalog={m['document_number']:m for m in json.loads((DATA/'law_metadata.json').read_text())}
    extraction={e['law_id']:e for e in json.loads((BASE/'source_extraction_manifest.json').read_text())}
    checked={};texts={};errors=[];ids=set()
    for r in records:
        try:
            m=catalog[r['law_id']];e=extraction[r['law_id']]
            if r['record_id'] in ids:raise ValueError('duplicate_record_id')
            ids.add(r['record_id'])
            if r['law_name']!=m['title'] or r['domain']!=m['domain'] or r['source_file']!=Path(m['file_raw_path']).name:
                raise ValueError('document_identity')
            expected_file=m['file_raw_path'] if r.get('record_type')=='annex' else f"data_pipeline/data/02_cleaned/{m['domain']}/{Path(m['file_raw_path']).name}"
            if r['cleaned_source_file']!=expected_file:raise ValueError('source_document_identity')
            for artifact in e['source_files']:
                p=ROOT/artifact['file']
                if p not in checked: checked[p]=sha(p)
                if checked[p]!=artifact['sha256']:raise ValueError('official_artifact_hash')
            p=ROOT/m['file_raw_path']
            if p not in checked:checked[p]=sha(p)
            if checked[p]!=e['canonical_sha256'] or r['source_hash']!=checked[p]:raise ValueError('raw_hash')
            p=ROOT/r['cleaned_source_file']
            if p not in texts:texts[p]=p.read_text().splitlines()
            lines=texts[p];s=r['source_span']
            if not 1<=s['start_line']<=s['end_line']<=len(lines):raise ValueError('invalid_source_span')
            literal='\n'.join(l.strip(' ') if r.get('record_type')=='annex' else l.strip()
                              for l in lines[s['start_line']-1:s['end_line']] if l.strip())
            if r['full_content']!=literal:raise ValueError('ordered_source_slice')
            if r.get('record_type')=='article':
                header=re.match(r'^(?:Điều|ĐIỀU)\s+(\d+)\s*[.:]',literal)
                if not header or header[1]!=str(r['article_number']):raise ValueError('article_identity')
            if hashlib.sha256(r['full_content'].encode()).hexdigest()!=r['source_content_sha256']:raise ValueError('content_hash')
            if r.get('current_law_eligible') is not False or r.get('temporal_scope')!='document_snapshot':raise ValueError('unsafe_temporal_scope')
            if r.get('source_url')!=m['source_url'] or r.get('source_artifacts')!=e['source_files']:raise ValueError('source_lineage')
            if r.get('source_verification',{}).get('independent_legal_review') is not False:raise ValueError('unsupported_expert_claim')
            if r.get('source_verification',{}).get('status')!='source_compared':raise ValueError('unverified_source')
        except (KeyError,OSError,ValueError) as exc:
            errors.append({'record_id':r.get('record_id'),'error':str(exc)})
    return errors


def validate_chunks(records,chunks):
    errors=[];grouped=defaultdict(list);ids=set()
    for c in chunks:
        grouped[c.get('source_record_id')].append(c)
        if c['chunk_id'] in ids:errors.append({'error':'duplicate_chunk_id','chunk_id':c['chunk_id']})
        ids.add(c['chunk_id'])
    sources={r['record_id']:r for r in records}
    for rid,record in sources.items():
        cursor=0
        for c in sorted(grouped.get(rid,[]),key=lambda c:c['chunk_index']):
            s=c.get('source_char_span',{})
            if s.get('start')!=cursor or not isinstance(s.get('end'),int) or not cursor<s['end']<=len(record['full_content']):
                errors.append({'record_id':rid,'error':'noncontiguous_chunk_span'});continue
            body=c['chunk_text'][len(c['chunk_header']):].strip()
            if body!=record['full_content'][cursor:s['end']].strip():errors.append({'record_id':rid,'error':'modified_chunk_text'})
            for key in ('source_hash','source_url','source_artifacts','source_content_sha256','record_type','temporal_scope','current_law_eligible'):
                if c.get(key)!=record.get(key):errors.append({'record_id':rid,'error':'chunk_lineage:'+key})
            cursor=s['end']
        if cursor!=len(record['full_content']):errors.append({'record_id':rid,'error':'missing_chunk_tail'})
    if set(grouped)-set(sources):errors.append({'error':'orphan_chunks'})
    return errors


def critical_checks(articles,supplements):
    def art(lid,n,annex=False):return next(r for r in articles if r['law_id']==lid and r['article_number']==n and r['is_annex']==annex)
    evidence=json.loads((BASE/'source_extraction_manifest.json').read_text())
    tt10=next(e for e in evidence if e['law_id']=='10/2016/TT-BGDĐT')
    rows=[row for t in tt10['tables'] if t.get('source_page',0)>=17 for row in t['rows'][3:] if row[0]]
    tests={
        'housing_article2_all24': [c['clause_number'] for c in art('27/2023/QH15',2)['clauses']]==list(range(1,25)),
        'nd81_article20_all11': [c['clause_number'] for c in art('81/2021/NĐ-CP',20)['clauses']]==list(range(1,12)),
        'tt08_credit_fractions':all(s in re.sub(r'\s+',' ',art('08/2021/TT-BGDĐT',7,True)['full_content']) for s in ['2/3','3/2']),
        'tt08_main3_reg22':Counter(r['is_annex'] for r in articles if r['law_id']=='08/2021/TT-BGDĐT')=={False:3,True:22},
        'qd2699_four_original_articles': [r['article_number'] for r in articles if r['law_id']=='2699/QĐ-BCT']==[1,2,3,4],
        'qd2699_no_invented_tenancy_rule': 'thuê' not in art('2699/QĐ-BCT',1)['full_content'],
        'nd74_final_responsibility_not_duplicated':art('74/2024/NĐ-CP',5)['full_content'].count('Các Bộ trưởng, Thủ trưởng cơ quan ngang bộ')==1,
        'qd2699_tariff_in_annex': any(r['law_id']=='2699/QĐ-BCT' and all(v in r['full_content'] for v in ['1.893','1.956','2.271','2.860','3.197','3.302']) for r in supplements),
        'tt10_sanctions_all27_rows':[r[0] for r in rows]==list(map(str,range(1,28))) and all(len(r)==7 for r in rows),
    }
    for lid,n in [('27/2023/QH15',2),('81/2021/NĐ-CP',20)]:
        r=art(lid,n)
        tests[lid+'_clause_texts_in_order']=all(re.search(r'(?m)^'+str(c['clause_number'])+r'\.\s*'+re.escape(c['content']),r['full_content']) for c in r['clauses'])
    return tests


def run_validation(write=True):
    articles=read_jsonl(DATA/'02_cleaned/parsed_legal_articles.jsonl')
    supplements=read_jsonl(DATA/'02_cleaned/parsed_legal_supplements.jsonl')
    chunks=read_jsonl(DATA/'03_chunks/legal_chunks.jsonl')
    records=articles+supplements
    errors=validate_source_records(records)+validate_chunks(records,chunks)
    from data_pipeline.utils.remediate_corpus import COUNTS
    for lid,count in COUNTS.items():
        numbers=[r['article_number'] for r in articles if r['law_id']==lid and not r['is_annex']]
        if numbers!=list(range(1,count+1)):errors.append({'law_id':lid,'error':'official_main_article_coverage'})
    for lid,count in [('08/2021/TT-BGDĐT',22),('10/2016/TT-BGDĐT',23)]:
        numbers=[r['article_number'] for r in articles if r['law_id']==lid and r['is_annex']]
        if numbers!=list(range(1,count+1)):errors.append({'law_id':lid,'error':'official_regulation_coverage'})
    critical=critical_checks(articles,supplements)
    result={'success':not errors and all(critical.values()),'article_records':len(articles),'supplements':len(supplements),
        'chunks':len(chunks),'critical_checks':critical,'errors':errors,
        'scope':'Archived originals, extraction, exact ordered source slices and contiguous chunk conservation',
        'limitations':['No independent legal expert certification or consolidated current-law corpus.',
            'QD2699 uses agent visual transcription of the official scanned PDF; expert double entry remains recommended.',
            'Native PDF glyphs and original source publications may contain typographic issues; they are not silently rewritten.',
            'Form annexes retain original placeholders and tables; they are excluded from SFT legal-rule examples.']}
    if write:
        (BASE/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    return result


if __name__=='__main__':
    result=run_validation();print(json.dumps(result,ensure_ascii=False));raise SystemExit(0 if result['success'] else 1)
