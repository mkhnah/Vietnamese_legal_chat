"""Read-only component audit while experiment execution remains gated.

Reads Qdrant's persisted SQLite records directly in mode=ro; no encoder, index rebuild,
query execution, or writable cache connections. Reuses historical identity/trace validation.
"""
import hashlib
import pickle
import sqlite3
from .common import *


def audit_indexes():
    import numpy as np
    from data_pipeline.experimental.task631b.runtime import versions, MODEL, REVISION
    from data_pipeline.experimental.task631b.retrieval import identity, point_id
    from data_pipeline.experimental.task631b.runner import validate_saved_trace
    base=ROOT/'data_pipeline/data/v2/experiments/task631b'
    from .guard import PRIOR, PRIOR_PIN
    from data_pipeline.experimental.task631b.guard import safe
    prior=strict_load(safe(ROOT,PRIOR))
    if digest(prior)!=PRIOR_PIN:raise ContractError('untrusted prior index seal')
    bound={**prior['historical_files'],**prior['new_files']}
    c=load_contract(); expected={sid:s['source_hash'] for sid,s in c['sources'].items()}
    dependency_versions=versions()
    cache=sqlite3.connect((base/'cache/embeddings_mps.sqlite').as_uri()+'?mode=ro',uri=True)
    variants={}
    try:
        for strategy,count in [('fixed',1840),('recursive',1863),('structure',1867)]:
            cp=base/'chunks'/strategy/'chunks.jsonl';m=read(cp.with_name('manifest.json'));chunks=lines(cp)
            if m['source_bindings']!=expected or sha(cp)!=m['chunks_sha256'] or len(chunks)!=count:
                raise ContractError('source/chunk manifest mismatch')
            docs={x['chunk_id']:x for x in chunks}
            bm=base/'indexes'/strategy/'bm25';bm_manifest=read(bm/'manifest.json')
            if bm_manifest['identity']!=identity(m,'bm25') or sha(bm/'index.json.gz')!=bm_manifest['artifact_sha256']:
                raise ContractError('BM25 artifact/identity mismatch')
            dense=base/'indexes'/strategy/'dense';dm=read(dense/'manifest.json');seal=read(dense/'roundtrip_manifest_v2.json')
            wanted=identity(m,'dense');wanted['embedding']['backend']='mps'
            if dm['identity']!=wanted or seal['identity']!=wanted or seal['original_manifest_sha256']!=sha(dense/'manifest.json'):
                raise ContractError('dense seal identity mismatch')
            # Qdrant1.11.3 uses sqlite table points(id TEXT PRIMARY KEY, point BLOB).
            dbpath=dense/'qdrant/collection'/dm['collection']/'storage.sqlite'
            relative=str(dbpath.relative_to(ROOT))
            if sha(safe(ROOT,relative))!=bound.get(relative):raise ContractError('unsealed SQLite bytes')
            db=sqlite3.connect(dbpath.as_uri()+'?mode=ro',uri=True)
            found={}
            try:
                rows=db.execute('SELECT id, point FROM points').fetchall()
                for key,blob in rows:
                    # Pickled Qdrant PointStruct is trusted ONLY after byte binding to the prior seal.
                    # Verify this file's historical hash before deserializing any record.
                    point=pickle.loads(blob)
                    cid=point.payload['chunk_id']
                    if cid in found or cid not in docs or point.payload!=docs[cid] or str(point.id)!=point_id(cid):
                        raise ContractError('persisted payload/id contamination')
                    cache_key=digest({'text':docs[cid]['chunk_text'],'model':MODEL,'revision':REVISION,'dtype':'float32','pooling':'CLS','normalize':True,'dependencies':dependency_versions,'backend':'mps'})
                    reference=cache.execute('SELECT vector,sha FROM vectors WHERE key=?',(cache_key,)).fetchone()
                    if not reference or hashlib.sha256(reference[0]).hexdigest()!=reference[1]:
                        raise ContractError('cache reference corruption')
                    raw=np.asarray(point.vector,dtype='<f4').tobytes()
                    if raw!=reference[0]:raise ContractError('persisted vector differs from exact cached float32 bytes')
                    found[cid]=hashlib.sha256(raw).hexdigest()
            finally:db.close()
            if set(found)!=set(docs) or digest(found)!=seal['reopened_vector_digest']:
                raise ContractError('persisted vector universe/seal mismatch')
            variants[strategy]={'chunks':len(chunks),'vectors':len(found),'bm25_artifact_verified':True,'dense_exact_cache_match':True,'source_bindings':len(expected),'active_seal_sha256':sha(dense/'roundtrip_manifest_v2.json')}
    finally:cache.close()
    questions={q['question_id']:q for q in lines(CANDIDATES)};run=base/'runs/diagnostic_v2';rm=read(run/'run_manifest.json')
    traces={}
    for eid in ['E'+str(i) for i in range(1,10)]:
        paths=sorted((run/eid).glob('*.json'))
        if len(paths)!=24:raise ContractError('historical trace inventory')
        for p in paths:
            trace=read(p);validate_saved_trace(trace,rm,questions[trace['question_id']])
        traces[eid]=len(paths)
    return {'status':'PASS_COMPONENT_BYTE_AND_LOGICAL_AUDIT; overall historical gate remains blocked',
            'method':'SQLite read-only persisted PointStruct audit; no Qdrant reopen/model/retrieval/index writes',
            'sources':len(c['sources']),'evidence_units':len(c['evidence']),'variants':variants,
            'persisted_vectors_exact_match':sum(x['vectors'] for x in variants.values()),
            'historical_traces_checked':traces,'new_traces':0,'embeddings_rebuilt':0,
            'query_texts_changed':False,'annotation_changes_require_rescoring':'YES, only after reviewed freeze; old null diagnostic metrics are not results',
            'training_export_eligible':False}


def run():
    # No historical mismatch is waived. This audit is evidence gathering, not experiment authorization.
    snapshot=read(DOCS/'pre_task_snapshot.json')['files']
    before={p:sha(ROOT/p) for p in snapshot}
    prior=read(ROOT/'docs/task73_remediation/v2/task631b/extension_manifest.json')
    protected={**prior['historical_files'],**prior['new_files']}
    index_paths=[p for p in protected if p.startswith('data_pipeline/data/v2/experiments/task631b/')]
    for p in index_paths:
        if sha(ROOT/p)!=protected[p]:raise ContractError('refusing to load unsealed experimental artifact: '+p)
    result=audit_indexes()
    changed=[p for p,h in before.items() if sha(ROOT/p)!=h]
    if changed:raise ContractError('read-only audit changed files: '+str(changed))
    result['pre_task_files_unchanged_by_audit']=len(before)
    publish(DOCS/'index_reuse_verification.json',result)
    return result

if __name__=='__main__':print(canonical(run()).decode())
