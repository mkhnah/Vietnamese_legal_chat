"""Score verified historical retrieval, recompute and time identical BGE context assembly."""
import argparse
import csv
import io
import math
import time
from data_pipeline.experimental.task632.common import *
from data_pipeline.experimental.task631.context import assemble,render
from data_pipeline.experimental.task631.metrics import evaluate,efficiency,full,length,gain
from data_pipeline.experimental.task631.runner import EXPERIMENTS
from data_pipeline.experimental.task631b.runner import validate_saved_trace,CONFIG
from data_pipeline.experimental.task631b.runtime import Tokenizer,versions,DATA as OLD_DATA
from .guard import verify,PLAN

OUT=DATA/'evaluation_v2'
REPORTS=DOCS/'evaluation_v2'
KS=(1,3,5,10,15)
BUDGETS=(1024,2048,4096)


def contexts_equal(live,saved):
    # JSON persists tuple restoration events as arrays; compare exact canonical bytes.
    return canonical(live)==canonical(saved)


def facet_coverage(q,spans,eligible):
    if not eligible:return None
    facets=q['required_legal_facets']
    return sum(full(f['evidence_spans'],spans) for f in facets)/len(facets) if facets else None


def metrics(q,ranked,k,universe,eligible):
    return evaluate(ranked,q['canonical_evidence'],k,universe,status='KNOWN' if eligible else 'UNKNOWN')


def raw_redundancy(chunks):
    spans=[s for x in chunks for s in x['spans']]
    total=sum(s['end']-s['start'] for s in spans)
    return 1-length(spans)/total if total else 0.0


def run(expected):
    plan=strict_load(PLAN);preflight=verify(plan,expected,fresh=True)
    freeze_path=ROOT/plan['freeze_manifest'];fm=read(freeze_path);frozen=lines(freeze_path.with_name('approved_development.jsonl'))
    bindings={x['question_id']:x for x in fm['accepted']}
    if len(frozen)!=fm['accepted_count'] or len(bindings)!=len(frozen):raise ContractError('freeze inventory')
    if sha(freeze_path)!=plan['freeze_manifest_sha256']:raise ContractError('freeze manifest changed')
    for q in frozen:
        if q['payload_digest']!=bindings[q['question_id']]['payload_digest'] or q['payload_digest']!=digest({k:v for k,v in q.items() if k!='payload_digest'}):raise ContractError('frozen payload changed')
    original={q['question_id']:q for q in lines(CANDIDATES)}
    c=load_contract();tok=Tokenizer();historical=OLD_DATA/'runs/diagnostic_v2';rm=read(historical/'run_manifest.json')
    if rm['config']!=CONFIG or rm['dependencies']!=versions() or rm['candidate_hash']!=sha(CANDIDATES):raise ContractError('historical config/dependency/query inventory changed')
    for p,h in rm['implementation_hashes'].items():
        if sha(ROOT/p)!=h:raise ContractError('retrieval implementation changed')
    # Metric eligibility changes; retrieval depth/filter/restore/model/index identities do not.
    rid={'version':'task632-development-scoring-1','freeze_sha256':sha(freeze_path),'historical_run_manifest_sha256':sha(historical/'run_manifest.json'),
         'execution_plan_digest':expected,'mode':'verified_trace_reuse_new_annotation_scoring','top_k':list(KS),'budgets':list(BUDGETS),
         'tokenizer':tok.identity,'metric_scope':'reviewed development snapshot, not independent final test','training_export_eligible':False}
    publish(OUT/'run_manifest.json',rid)
    rows=[];timings=[];total=time.perf_counter();summaries={}
    for eid,(strategy,mode) in EXPERIMENTS.items():
        cp=OLD_DATA/'chunks'/strategy/'chunks.jsonl';cm=read(cp.with_name('manifest.json'));chunks=lines(cp);docs={x['chunk_id']:x for x in chunks}
        if sha(cp)!=cm['chunks_sha256'] or digest(cm)!=rm['manifest_hashes'][strategy] or cm['tokenizer']!=tok.identity:
            raise ContractError('historical index/chunk/tokenizer mismatch')
        if cm['source_bindings']!={sid:s['source_hash'] for sid,s in c['sources'].items()}:raise ContractError('source projection changed')
        done=0
        for q in frozen:
            parent=original[q.get('parent_question_id',q['question_id'])]
            if parent['question']!=q['question']:raise ContractError('query changed; live retrieval required')
            oldpath=historical/eid/(parent['question_id']+'.json');old=read(oldpath);validate_saved_trace(old,rm,parent)
            if old['status']!='OK' or old['experiment']!=eid:raise ContractError('failed/wrong historical trace')
            ids=[x['chunk_id'] for x in old['retrieved']]
            if len(ids)!=len(set(ids)) or any(x not in docs for x in ids) or len(ids)>CONFIG['depth']:
                raise ContractError('historical rank mapping')
            ranked=[docs[x] for x in ids];eligible=bindings[q['question_id']]['metric_eligibility']['retrieval_metrics']
            trace={'question_id':q['question_id'],'payload_digest':q['payload_digest'],'answerability':q['answerability'],'experiment':eid,
                   'run_identity':digest(rid),'review_binding_digest':digest(bindings[q['question_id']]),'query_hash':text_hash(q['question']),
                   'retrieval_reuse':{'path':str(oldpath.relative_to(ROOT)),'sha256':sha(oldpath),'original_question_id':parent['question_id'],
                                      'original_payload_digest':parent['payload_digest'],'retrieval_seconds_historical':old['retrieval_seconds']},
                   'eligible':eligible,'retrieved':old['retrieved'],'rank_metrics':{},'contexts':{},'status':'OK','scientific_superiority_claim':False}
            for k in KS:
                met=metrics(q,ranked,k,chunks,eligible);got=[s for x in ranked[:k] for s in x['spans']]
                met['required_facet_coverage']=facet_coverage(q,got,eligible);met['redundancy']=raw_redundancy(ranked[:k])
                trace['rank_metrics'][str(k)]=met
                rows.append({'experiment':eid,'question_id':q['question_id'],'answerability':q['answerability'],'eligible':eligible,'regime':'rank','limit':k,**met})
            for budget in BUDGETS:
                t=time.perf_counter();context=assemble(ranked,c,tok,budget,CONFIG['restore']);elapsed=time.perf_counter()-t
                if not contexts_equal(context,old['contexts'][str(budget)]['assembly']):raise ContractError('reassembled context differs from verified trace')
                if context['token_count']>budget:raise ContractError('BGE budget overflow')
                selected=[docs[x] for x in context['selected_chunk_ids']];raw=[s for x in selected for s in x['spans']]
                pseudo=[{'chunk_id':'context','spans':context['spans']}] if context['spans'] else []
                met=metrics(q,pseudo,1,None,eligible)
                rawmet=metrics(q,[{'chunk_id':'raw_selected','spans':raw}] if raw else [],1,None,eligible)
                met.update(required_facet_coverage=facet_coverage(q,context['spans'],eligible),token_efficiency=efficiency(context,q['canonical_evidence'],tok,'KNOWN' if eligible else 'UNKNOWN'),
                           token_count=context['token_count'],overflow=context['overflow'],assembly_seconds=elapsed,
                           raw_selected_canonical_coverage=rawmet['canonical_coverage'],raw_selected_complete_required_evidence=rawmet['complete_required_evidence'],
                           raw_selected_redundancy=raw_redundancy(selected),restored_context_redundancy=0.0,
                           skipped_over_budget=sum(e['status']=='SKIPPED_OVER_BUDGET' for e in context['events']))
                trace['contexts'][str(budget)]={'metrics':met,'assembly_digest':digest(context),'selected_chunk_ids':context['selected_chunk_ids'],
                    'spans':context['spans'],'unresolved_reference_count':len(context['unresolved_references']),'legal_completeness':'UNKNOWN'}
                rows.append({'experiment':eid,'question_id':q['question_id'],'answerability':q['answerability'],'eligible':eligible,'regime':'context','limit':budget,**met})
            trace['trace_integrity']=digest(trace);publish(OUT/eid/(q['question_id']+'.json'),trace);done+=1
            print(eid,done,'/',len(frozen),flush=True)
        summaries[eid]=done
    publish(OUT/'metrics.json',rows)
    fields=['experiment','question_id','answerability','eligible','regime','limit']+sorted({k for r in rows for k in r}-{'experiment','question_id','answerability','eligible','regime','limit'})
    csvout=io.StringIO(newline='');writer=csv.DictWriter(csvout,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    write_bytes(OUT/'metrics.csv',csvout.getvalue().encode())
    execution={'preflight':preflight,'traces':summaries,'metric_rows':len(rows),'elapsed_seconds':time.perf_counter()-total,
               'live_retrieval_calls':0,'historical_retrieval_traces_reused':sum(summaries.values()),'context_assemblies_recomputed':sum(summaries.values())*3,
               'execution_order':'E1-E9; frozen question inventory order; 1024/2048/4096 budgets; no counterbalancing',
               'latency_scope':'historical warm-model query retrieval seconds reused; current CPU BGE context assembly includes repeated tokenization; exploratory only',
               'failures':0,'null_metrics_for_nonanswerable':True,'training_export_eligible':False}
    publish(REPORTS/'execution.json',execution)
    return execution

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--expected-plan-sha256',required=True);a=p.parse_args()
    print(canonical(run(a.expected_plan_sha256)).decode())
