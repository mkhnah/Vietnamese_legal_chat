"""Exact, normalized, lexical, and actual local BGE semantic triage."""
import re,collections,hashlib,io,time,resource,os
from .common import *
from data_pipeline.experimental.task634.audit import historical_texts,payloads,question,normalized,similarity

def inputs():
    history,catalog,requests=historical_texts();inv,selected=payloads()
    history += [{'kind':'SFT70','id':b['selected_payload_id'],'question':question(p),'answer':p['proposed_answer']} for b,p in selected]
    history += [{'kind':'DEV_REQUEST_QUESTION','id':r['request_id'],'question':r.get('question',''),'answer':''} for r in requests]
    for b in inv['bindings']:
        if not any(x['path']==b['payload_artifact'] for x in catalog):catalog.append({'path':b['payload_artifact'],'sha256':sha(ROOT/b['payload_artifact'])})
    p=ROOT/'data_pipeline/data/v2/experiments/task633/requests.jsonl';catalog.append({'path':str(p.relative_to(ROOT)),'sha256':sha(p),'count':144})
    return history,catalog

def run(device='mps'):
    import numpy as np
    from data_pipeline.experimental.task631b.runtime import ModelPool,CACHE,versions,MODEL as BGE,REVISION as BGE_REV
    history,catalog=inputs();qs=lines(DATA/'benchmark_candidates.jsonl')
    # Exact text dedup only for compute; all occurrence IDs/splits remain in the audit.
    unique=sorted({r[k] for r in history for k in ['question','answer'] if r[k].strip()}|{q[k] for q in qs for k in ['question','answer_summary']})
    identity={'version':'task634b-semantic-input-1','bge_model':BGE,'revision':BGE_REV,'device':device,'pooling':'CLS','dtype':'float32','normalized':True,'text_hashes':[hashlib.sha256(t.encode()).hexdigest() for t in unique],'history_catalog':catalog,'candidate_sha256':sha(DATA/'benchmark_candidates.jsonl'),'thresholds':{'semantic_question':.90,'semantic_answer':.92,'internal_question':.92,'lexical_5word_jaccard':.7},'threshold_policy':'Conservative triage thresholds fixed before observing similarities; no automatic legal or independence verdict.'}
    publish(DATA/'semantic_input_manifest.json',identity)
    start=time.perf_counter();pool=ModelPool(device,batch_size=2)
    weights=sha(CACHE/'pytorch_model.bin');vecs=[]
    for a in range(0,len(unique),64):
        path=DATA/'semantic_cache'/f'batch_{a:06d}.npy'
        if path.exists():
            v=np.load(path,allow_pickle=False)
            if v.shape!=(min(64,len(unique)-a),1024) or v.dtype!=np.float32 or not np.isfinite(v).all():raise ContractError('semantic cached batch shape')
        else:
            v=pool.encode(unique[a:a+64]);buf=io.BytesIO();np.save(buf,v,allow_pickle=False);write(path,buf.getvalue())
        vecs.append(v);print(f'encoded/reused {min(a+64,len(unique))}/{len(unique)}',flush=True)
    v=np.concatenate(vecs);pos={t:i for i,t in enumerate(unique)}
    if sha(CACHE/'pytorch_model.bin')!=weights:raise ContractError('BGE weights changed')
    rows=[]
    for q in qs:
        row={'question_id':q['question_id'],'payload_digest':q['payload_digest'],'exact_question_matches':[],'normalized_question_matches':[],'lexical_question_flags':[],'semantic_question_flags':[],'semantic_answer_flags':[],'exact_reference_matches':[],'normalized_reference_matches':[],'lexical_reference_flags':[],'peer_semantic_flags':[],'nearest_history_by_kind':{}}
        for r in history:
            if r['question']:
                if q['question']==r['question']:row['exact_question_matches'].append({'kind':r['kind'],'id':r['id']})
                if normalized(q['question'])==normalized(r['question']):row['normalized_question_matches'].append({'kind':r['kind'],'id':r['id']})
                lex=similarity(q['question'],r['question']);score=float(v[pos[q['question']]]@v[pos[r['question']]])
                key=r['kind'];old=row['nearest_history_by_kind'].get(key)
                if old is None or score>old['cosine']:row['nearest_history_by_kind'][key]={'id':r['id'],'question':r['question'],'cosine':score}
                if lex>=.7:row['lexical_question_flags'].append({'kind':key,'id':r['id'],'jaccard':lex})
                if score>=.9:row['semantic_question_flags'].append({'kind':key,'id':r['id'],'question':r['question'],'cosine':score})
            if r['answer']:
                if q['answer_summary']==r['answer']:row['exact_reference_matches'].append({'kind':r['kind'],'id':r['id']})
                if normalized(q['answer_summary'])==normalized(r['answer']):row['normalized_reference_matches'].append({'kind':r['kind'],'id':r['id']})
                lex=similarity(q['answer_summary'],r['answer'])
                if lex>=.7:row['lexical_reference_flags'].append({'kind':r['kind'],'id':r['id'],'jaccard':lex})
                score=float(v[pos[q['answer_summary']]]@v[pos[r['answer']]])
                if score>=.92:row['semantic_answer_flags'].append({'kind':r['kind'],'id':r['id'],'cosine':score})
        for p in qs:
            if p['question_id']==q['question_id']:continue
            score=float(v[pos[q['question']]]@v[pos[p['question']]])
            if score>=.92:row['peer_semantic_flags'].append({'id':p['question_id'],'question':p['question'],'cosine':score})
        row['risk']='HIGH' if any(row[k] for k in ['exact_question_matches','normalized_question_matches','lexical_question_flags','semantic_question_flags','peer_semantic_flags']) else 'REVIEW'
        row['question_independence']='NOT_ESTABLISHED; flags are review candidates, not semantic adjudication'
        rows.append(row)
    write(DATA/'benchmark_leakage_rows.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    ex=collections.Counter(q['source_exposure']['provisional_stratum'] for q in qs)
    report={'version':'task634b-leakage-audit-1','candidate_count':len(qs),'historical_observations':dict(collections.Counter(r['kind'] for r in history)),
      'exact_question_flagged':sum(bool(r['exact_question_matches']) for r in rows),'normalized_question_flagged':sum(bool(r['normalized_question_matches']) for r in rows),
      'lexical_question_flagged':sum(bool(r['lexical_question_flags']) for r in rows),'semantic_question_flagged':sum(bool(r['semantic_question_flags']) for r in rows),
      'semantic_reference_flagged':sum(bool(r['semantic_answer_flags']) for r in rows),'exact_reference_flagged':sum(bool(r['exact_reference_matches']) for r in rows),'normalized_reference_flagged':sum(bool(r['normalized_reference_matches']) for r in rows),'lexical_reference_flagged':sum(bool(r['lexical_reference_flags']) for r in rows),'peer_semantic_flagged':sum(bool(r['peer_semantic_flags']) for r in rows),
      'risk_counts':dict(collections.Counter(r['risk'] for r in rows)),'exposure_strata':dict(ex),'source_unseen_challenge_proposals':[q['question_id'] for q in qs if q['source_exposure']['provisional_source_unseen_challenge']],
      'sft70_source_overlap_candidates':sum(bool(q['source_exposure']['sft70_source_exposure']) for q in qs),'holdout437_overlap_candidates':sum(bool(q['source_exposure']['holdout437_overlap']) for q in qs),
      'source_family_counts':dict(collections.Counter(s['document_id'] for q in qs for s in q['source_snapshots'])),'closure_status':'UNKNOWN_REQUIRES_HUMAN_LEGAL_REVIEW','independent_benchmark_release':False,
      'semantic_actual_runtime':{'device':device,'unique_texts':len(unique),'dimensions':1024,'embedding_sha256':hashlib.sha256(v.tobytes()).hexdigest(),'bge_weights_sha256_before_after':weights,'packages':versions(),'seconds':time.perf_counter()-start,'peak_cpu_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'not_full_gpu_or_unified_peak':True},
      'input_manifest_digest':digest(identity),'history_catalog':catalog,'audit_method':'all-pairs exact/normalized/5-word lexical plus actual BGE CLS cosine for all nonempty historical questions/references and actual144 raw outputs; reference summaries compared, attached source quotations are shared legal text, not question independence evidence',
      'limitations':['BGE scores are triage, not human semantic verdicts.','No globally unseen or base pretraining claim.','No tuning of retrieval/chunkers based on these drafts.','Every candidate remains AI_DRAFT; flagged drafts cannot enter independent freeze without resolution.']}
    publish(DOCS/'BENCHMARK_LEAKAGE_AUDIT.json',report);return report

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--device',default='mps');a=p.parse_args();print(canonical(run(a.device)).decode())
