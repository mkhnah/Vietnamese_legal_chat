#!/usr/bin/env python3
"""Rebind reviewed snapshot questions to the rebuilt official-source corpus.

No answer is synthesized. The five electricity references are corrected from
fabricated Article 1 prices to the actual appendix section 4.1 plus Article 1 VAT.
Changed evidence is logged; source_status stays needs_review, never verified.
"""
import copy
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from data_pipeline.utils.benchmark_legal_audit import (
    load_corpus,normalize,reference_texts,article_matches,fingerprint,corpus_fingerprints,
    check_question_sources,check_review)


def main():
    benchmark=ROOT/'tests/benchmarks/benchmark_150_questions.json'
    questions=json.loads(benchmark.read_text())
    chunks,records,catalog=load_corpus()
    review_path=benchmark.with_name('legal_review.json')
    review=json.loads(review_path.read_text())
    changes=[]
    for q in questions:
        before=copy.deepcopy(q)
        refs=[]
        qd_processed=False
        for ref in q['ground_truth_articles']:
            if ref['law_id']=='2699/QĐ-BCT':
                if qd_processed:
                    continue
                qd_processed=True
                annex=next(r for r in records if r['law_id']==ref['law_id'] and r.get('record_type')=='annex')
                quote=annex['full_content'].split('4.1\t',1)[1].split('\n4.2\t',1)[0]
                quote='4.1\t'+quote
                ref.update(article_number='PL',clause=None,point=None,annex=annex['annex_title'],supporting_quote=quote)
                vat=next(r for r in records if r['law_id']==ref['law_id'] and r['article_number']==1)
                refs.append(dict(law_id=ref['law_id'],article_number=1,clause=None,point=None,annex=None,
                    supporting_quote=vat['full_content'].split('Giá bán điện quy định',1)[1]))
                refs[-1]['supporting_quote']='Giá bán điện quy định'+refs[-1]['supporting_quote']
            refs.append(ref)
        q['ground_truth_articles']=refs
        selected=[]
        for ref in refs:
            # Source IDs may change when an upstream heading boundary is fixed;
            # resolve by declared scope first and require a unique source unit.
            ref.pop('source_record_id',None)
            candidates=[r for r in records if article_matches(r,ref)]
            if len(candidates)!=1:raise ValueError(f"Ambiguous/missing source: {q['id']} {ref}")
            rec=candidates[0]
            ref['source_record_id']=rec['record_id']
            ref['record_type']=rec['record_type']
            ref['annex']=rec['annex_title'] if rec['is_annex'] else None
            texts=reference_texts(ref,records)
            if not texts:raise ValueError('Missing source unit '+q['id'])
            quote=ref.get('supporting_quote')
            if quote and not any(normalize(quote) in normalize(t) for t in texts):
                if q['id'] not in ('GD_017','GD_025'):
                    raise ValueError('Quote changed; explicit review required: '+q['id'])
                # Official Gazette spells “thoả”, whereas the old cached HTML
                # used “thỏa”. Copy the entire actual source article verbatim.
                ref['supporting_quote']=texts[0]
            cc=[c for c in chunks.values() if c['source_record_id']==rec['record_id']
                and (ref.get('clause') is None or ref['clause'] in c['clause_ids'])]
            selected.extend(c['chunk_id'] for c in cc)
        q['relevant_chunk_ids']=list(dict.fromkeys(selected))
        q['evaluation_metadata']['source_status']='needs_review'
        if q!=before:
            changes.append({'id':q['id'],'before_references':before['ground_truth_articles'],
                'after_references':refs,'before_chunks':before['relevant_chunk_ids'],
                'after_chunks':q['relevant_chunk_ids']})
        entry=review['questions'][q['id']]
        entry.update(question_sha256=fingerprint(q),evidence_sha256={cid:fingerprint(chunks[cid]) for cid in q['relevant_chunk_ids']},
            reviewed_at='2026-10-26',source_refresh='Official-source lineage rebind; no independent expert certification')
        entry['citation_support_status']='official_original_source_compared; temporal_applicability_not_certified'
        entry['completeness_review']['answer_points_reviewed']=q['expected_answer_points']
        issues=check_question_sources(q,chunks,records,catalog)+check_review(q,entry,chunks)
        if issues:raise ValueError(q['id']+': '+str(issues))
    review['corpus_sha256']=corpus_fingerprints();review['review_date']='2026-10-26'
    review['source_validation_report']='data_pipeline/data/audit/remediation_20261026/validation.json'
    review['external_sources']=[{'law_id':m['document_number'],'url':m['source_url'],'checked_on':'2026-10-26',
        'access':'Archived original artifact, SHA-256 and exact extraction manifest; technical source comparison, not expert certification.'} for m in catalog.values()]
    for filename,var,domain in [('data_labor.py','LABOR_QUESTIONS','lao_dong'),
        ('data_education.py','EDUCATION_QUESTIONS','giao_duc'),('data_housing.py','HOUSING_QUESTIONS','thue_tro')]:
        import pprint
        text='"""Snapshot questions rebound to official original sources on 2026-10-26."""\n\n'+var+' = '+pprint.pformat([q for q in questions if q['domain']==domain],width=110,sort_dicts=False)+'\n'
        (benchmark.parent/filename).write_text(text)
    schema_path=benchmark.with_name('benchmark_question.schema.json')
    schema=json.loads(schema_path.read_text())
    schema['properties']['ground_truth_articles']['items']['properties'].update(
        source_record_id={'type':'string','minLength':1},record_type={'enum':['article','annex','table_row']})
    schema_path.write_text(json.dumps(schema,ensure_ascii=False,indent=2)+'\n')
    review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    benchmark.write_text(json.dumps(questions,ensure_ascii=False,indent=2)+'\n')
    change_path=ROOT/'data_pipeline/data/audit/remediation_20261026/benchmark_source_changes.json'
    if changes or not change_path.exists():
        change_path.write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
    print('Rebound',len(questions),'questions;',len(changes),'evidence changes; expert status remains needs_review.')


if __name__=='__main__':main()
