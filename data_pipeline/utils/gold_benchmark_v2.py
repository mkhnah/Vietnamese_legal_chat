"""Draft benchmark isolation, source-record leakage and exact/near-question checks."""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from collections import Counter
import re
import unicodedata
from data_pipeline.schemas.gold_annotation_v2 import PROJECTION_NAMES,fingerprint,content_sha,TRAIN,VAL,OLD_BENCH

JACCARD_THRESHOLD=0.80


def tokens(text):return re.findall(r'\w+',unicodedata.normalize('NFC',text).casefold())
def normalized_question(text):return ' '.join(tokens(text))
def shingles(text):
    words=tokens(text)
    return {tuple(words[i:i+3]) for i in range(len(words)-2)} if len(words)>=3 else {(w,) for w in words}
def similarity(left,right):
    union=left|right
    return len(left&right)/len(union) if union else 0.0


def comparison_inventory(context):
    rows=[];missing=[]
    for split,key,path in [('train','train',TRAIN),('validation','val',VAL)]:
        for i,row in enumerate(context[key]):
            rid=row.get('metadata',{}).get('source_record_id')
            if not rid:missing.append({'split':split,'row':i+1,'reason':'missing_source_record_id'})
            elif rid not in context['sources']:missing.append({'split':split,'row':i+1,'reason':'unresolvable_source_record_id'})
            rows.append({'split':split,'id':row.get('metadata',{}).get('sample_id',str(i+1)),
                         'question':row['instruction'],'source_record_ids':[rid] if rid else [],'path':path})
    for row in context['old_benchmark']:
        ids=sorted({r.get('source_record_id') for r in row['ground_truth_articles'] if r.get('source_record_id')})
        if not ids and row.get('answerable') is not False:missing.append({'split':'legacy_benchmark','id':row['id'],'reason':'missing_source_record_ids'})
        if any(rid not in context['sources'] for rid in ids):missing.append({'split':'legacy_benchmark','id':row['id'],'reason':'unresolvable_source_record_id'})
        rows.append({'split':'legacy_benchmark','id':row['id'],'question':row['question'],'source_record_ids':ids,'path':OLD_BENCH})
    for q in context['gold']['questions']:
        rows.append({'split':'task628_regression','id':q['question_id'],'question':q['question'],
                     'source_record_ids':sorted({r['source_record_id'] for r in q['references']}),
                     'path':'data_pipeline/data/v2/evidence/task628/snapshot_gold_annotations.json'})
    return rows,missing


def check_leakage(candidates,inventory,missing_inventory=()):
    comparisons=[(r,normalized_question(r['question']),shingles(r['question'])) for r in inventory]
    findings=[]
    seen=[]
    for c in candidates:
        q=normalized_question(c['question_text']);qset=shingles(c['question_text']);rids=set(c['source_record_ids'])
        for r,other,osh in comparisons+seen:
            overlap=sorted(rids&set(r['source_record_ids']))
            score=similarity(qset,osh)
            exact=q==other
            if overlap or exact or score>=JACCARD_THRESHOLD:
                findings.append({'candidate_id':c['benchmark_id'],'against_split':r['split'],'against_id':r['id'],
                                 'source_record_overlap':overlap,'exact_question_duplicate':exact,
                                 'near_duplicate_jaccard':score if score>=JACCARD_THRESHOLD and not exact else None,
                                 'disposition':'BLOCK_UNTIL_REVIEW' if not overlap and not exact else 'BLOCK'})
        seen.append(({'split':'new_benchmark_candidates','id':c['benchmark_id'],'source_record_ids':c['source_record_ids']},q,qset))
    return {'method':'source_record_id + NFC/casefold word tokens + word 3-shingle Jaccard',
            'jaccard_threshold':JACCARD_THRESHOLD,'findings':findings,'inventory_unresolved':list(missing_inventory),
            'leakage_clear':not findings and not missing_inventory,'near_duplicate_is_candidate_not_semantic_verdict':True}


def draft_benchmark(context):
    inventory,missing=comparison_inventory(context)
    occupied={rid for row in inventory for rid in row['source_record_ids']}
    candidates=[];strata=[]
    records=context['projections']['approved-only'][PROJECTION_NAMES['approved-only']]
    for doc in context['metadata']['documents']:
        if doc['review_status']!='APPROVED':
            strata.append({'catalog_id':doc['catalog_id'],'status':'EXCLUDED_NEEDS_REVIEW','candidates':0});continue
        pool=[r for r in records if r['catalog_id']==doc['catalog_id'] and r['source_record_snapshot']['record_type']=='article'
              and r['source_record_id'] not in occupied]
        chosen=None
        for r in pool:
            text=(f"Theo snapshot {r['document_number']}, hãy xác định toàn bộ các nội dung bắt buộc của Điều {r['article_number']} "
                  f"({r['source_record_snapshot']['article_title']}); cần bảo toàn những điều kiện và ngoại lệ nào nếu có?")
            candidate={'benchmark_id':'BENCH-DRAFT-'+fingerprint([r['source_record_id'],text])[:24],
                       'question_text':text,'question_hash':content_sha(text),'question_types':['ARTICLE_FULL'],
                       'source_record_ids':[r['source_record_id']],'source_fingerprints':{r['source_record_id']:r['content_fingerprint']},
                       'catalog_id':r['catalog_id'],'collection_domain':r['collection_domain'],
                       'structural_stratum':{'clause_count':len(r['source_record_snapshot']['clauses']),
                                             'is_annex':r['source_record_snapshot']['is_annex'],'content_kind':r['hierarchy']['source_fields'].get('content_kind')},
                       'review_status':'DRAFT','gold_annotation_id':None,'answer':None,
                       'provenance':{'origin':'AI_PROPOSAL','method':'one_available_source_per_document_initial_review_survey',
                                     'independent_benchmark_verified':False,'approval_receipts':[]}}
            if check_leakage(candidates+[candidate],inventory,missing)['leakage_clear']:
                chosen=candidate;break
        if chosen:candidates.append(chosen)
        strata.append({'catalog_id':doc['catalog_id'],'status':'DRAFT_SELECTED' if chosen else 'NO_ISOLATED_CANDIDATE',
                       'candidates':1 if chosen else 0,'unoccupied_article_records':len(pool)})
    report=check_leakage(candidates,inventory,missing)
    train={rid for row in inventory if row['split']=='train' for rid in row['source_record_ids']}
    val={rid for row in inventory if row['split']=='validation' for rid in row['source_record_ids']}
    legacy={rid for row in inventory if row['split']=='legacy_benchmark' for rid in row['source_record_ids']}
    report['existing_inventory']={'rows_by_split':dict(Counter(r['split'] for r in inventory)),
                                  'train_validation_source_overlap':sorted(train&val),
                                  'legacy_benchmark_sft_source_overlap':sorted(legacy&(train|val)),
                                  'legacy_overlap_not_silently_repaired':True}
    manifest={'purpose':'DRAFT_BENCHMARK_CANDIDATES_NOT_APPROVED_GOLD','benchmark_ready':False,
              'candidate_count':len(candidates),'stratification':strata,'question_type_counts':dict(Counter(t for c in candidates for t in c['question_types'])),
              'candidate_hashes':{c['benchmark_id']:fingerprint(c) for c in candidates},
              'excludes_regression_fixture_promotion':True,'approval_policy':'human_scope_and_gold_review_required',
              'selection_policy':'initial per-document source availability survey; no target benchmark proportions inferred'}
    return candidates,report,manifest
