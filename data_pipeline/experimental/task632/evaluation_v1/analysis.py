"""Descriptive paired development analysis; no significance or independent-test claims."""
from collections import Counter
from statistics import mean,median
from .runner import OUT,REPORTS
from data_pipeline.experimental.task632.common import *

def avg(rows,key):
    vals=[r[key] for r in rows if r.get('eligible') and r.get(key) is not None]
    return {'mean':mean(vals) if vals else None,'n':len(vals)}

def analyze():
    rows=read(OUT/'metrics.json');plan=read(REPORTS/'execution_plan.json');fm=read(ROOT/plan['freeze_manifest'])
    bindings={x['question_id']:x for x in fm['accepted']};groups={};pair=[];errors=[]
    for eid in ['E'+str(i) for i in range(1,10)]:
        groups[eid]={}
        for regime,limits,keys in [('rank',(1,3,5,10,15),('recall','precision','precision_padded','mrr','ndcg','canonical_coverage','complete_required_evidence','required_facet_coverage','redundancy')),
                                   ('context',(1024,2048,4096),('canonical_coverage','complete_required_evidence','required_facet_coverage','token_efficiency','raw_selected_canonical_coverage','raw_selected_complete_required_evidence','token_count','raw_selected_redundancy'))]:
            for limit in limits:
                subset=[r for r in rows if r['experiment']==eid and r['regime']==regime and r['limit']==limit]
                item={k:avg(subset,k) for k in keys}
                if regime=='context':
                    item['overflow_queries']=sum(r['overflow'] for r in subset);item['overflow_denominator_all_answerabilities']=len(subset)
                    item['assembly_seconds_median_all']=median(r['assembly_seconds'] for r in subset)
                    item['assembly_seconds_mean_all']=mean(r['assembly_seconds'] for r in subset)
                groups[eid][f'{regime}_{limit}']=item
    comparisons=[('E7','E1'),('E7','E4'),('E8','E2'),('E8','E5'),('E9','E3'),('E9','E6'),('E3','E1'),('E3','E2'),('E6','E4'),('E6','E5'),('E9','E7'),('E9','E8')]
    for a,b in comparisons:
        for regime,limits in [('rank',(1,3,5,10,15)),('context',(1024,2048,4096))]:
            for limit in limits:
                left={r['question_id']:r for r in rows if r['experiment']==a and r['regime']==regime and r['limit']==limit and r['eligible']}
                right={r['question_id']:r for r in rows if r['experiment']==b and r['regime']==regime and r['limit']==limit and r['eligible']}
                ids=sorted(set(left)&set(right));d=[left[x]['complete_required_evidence']-right[x]['complete_required_evidence'] for x in ids]
                pair.append({'left':a,'right':b,'regime':regime,'limit':limit,'n':len(ids),'metric':'complete_required_evidence','mean_difference':mean(d) if d else None,
                             'wins':sum(x>0 for x in d),'ties':sum(x==0 for x in d),'losses':sum(x<0 for x in d),'cluster_count':len(fm['source_family_groups']),
                             'cluster_bootstrap_ci':None,'reason':'Only four document-family clusters; descriptive comparison, no statistical inference'})
    # Deterministic flags are annotation coverage proxies, never semantic legal verdicts.
    qlookup={q['question_id']:q for q in lines((ROOT/plan['freeze_manifest']).with_name('approved_development.jsonl'))}
    for eid in groups:
        for p in sorted((OUT/eid).glob('*.json')):
            t=read(p);q=qlookup[t['question_id']]
            if not t['eligible']:continue
            r=t['rank_metrics']['5'];ctx=t['contexts']['2048'];m=ctx['metrics'];flags=[]
            if r['canonical_coverage']==0:flags.append('IRRELEVANT_OR_WRONG_ARTICLE_OR_WRONG_CLAUSE_NEEDS_MANUAL_REVIEW')
            elif r['canonical_coverage']<1:flags.append('FRAGMENTED_OR_MISSING_REQUIRED_EVIDENCE_AT_5')
            if m['required_facet_coverage']<1:
                flags.append('MISSING_ANNOTATED_FACET_AT_2048')
                missing=[f['facet'] for f in q['required_legal_facets'] if not __import__('data_pipeline.experimental.task631.metrics',fromlist=['full']).full(f['evidence_spans'],ctx['spans'])]
            else:missing=[]
            if m['raw_selected_complete_required_evidence']<m['complete_required_evidence']:flags.append('RESTORATION_RECOVERED_REQUIRED_EVIDENCE')
            if m['overflow']:flags.append('BUDGET_OVERFLOW_BUNDLE_SKIPPED')
            if m['raw_selected_redundancy']>0:flags.append('OVERLAPPING_SELECTED_RAW_SPANS')
            errors.append({'experiment':eid,'question_id':q['question_id'],'flags':flags,'missing_facets':missing,
                           'semantic_error_categories':'Wrong actor/condition/exception/numeric/time and cross-reference failures require manual attribution; not inferred as fact from coverage',
                           'unresolved_reference_count':ctx['unresolved_reference_count']})
    # Criterion fixed in the A/B protocol before scores: complete evidence @2048, coverage, efficiency, cost.
    def key(e):
        g=groups[e]['context_2048'];return (g['complete_required_evidence']['mean'],g['canonical_coverage']['mean'],g['token_efficiency']['mean'])
    best=max(key(e) for e in groups);tied=[e for e in groups if key(e)==best]
    # Lower number of branches is the predeclared lower-cost preference; no latency significance claim.
    branches=lambda e:2 if int(e[1:])%3==0 else 1
    candidates=sorted(tied,key=lambda e:(branches(e),0 if int(e[1:])%3==1 else 1,int(e[1:])))
    selection={'primary':'complete_required_evidence at BGE budget2048','tie_breakers':['canonical_coverage','token_efficiency','fewer retrieval branches; BM25 before dense if remaining complete tie'],
               'best_primary_coverage_efficiency':best,'tied_before_cost':tied,'proposed_configuration':candidates[0],
               'context_budget':2048,'scope':'development pipeline/configuration selection only; not scientific superiority','needs_independent_test':True}
    result={'groups':groups,'paired_comparisons':pair,'selection':selection,'family_counts':{k:len(v) for k,v in fm['source_family_groups'].items()},
            'eligible_answerable_count':sum(x['metric_eligibility']['retrieval_metrics'] for x in fm['accepted']),
            'excluded_from_retrieval_denominators':fm['answerability_distribution'],'statistical_inference':'NOT_PERFORMED_FOUR_CLUSTERS',
            'metrics_policy':'Nulls excluded, no zero imputation; nDCG variant-specific diagnostic; facet coverage is approved span proxy',
            'scientific_novelty':'NOT_ESTABLISHED','independent_test_gold':False,'training_export_eligible':False}
    publish(REPORTS/'analysis.json',result);publish(REPORTS/'error_analysis.json',errors)
    return result

if __name__=='__main__':print(canonical(analyze()['selection']).decode())
