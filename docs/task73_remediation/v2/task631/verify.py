"""Read-only final checks. Run from repository root with PYTHONPATH=. python3 -B ..."""
import json
from data_pipeline.experimental.task631.core import *
from data_pipeline.experimental.task631.chunking import STRATEGIES,validate_chunks
from data_pipeline.experimental.task631.guard import verify_extension
from data_pipeline.experimental.task631.runner import code_hash,validate_candidate

def verify():
    before=read(DOCS/'pre_task_snapshot.json')['files']
    changed=[p for p,h in before.items() if not (ROOT/p).is_file() or file_hash(ROOT/p)!=h]
    contract=load_contract();variants={}
    for strategy in STRATEGIES:
        base=DATA/'diagnostic'/strategy;m=read(base/'manifest.json')
        assert m['code_hash']==code_hash()
        assert m['source_bindings']=={k:v['source_hash'] for k,v in contract['sources'].items()}
        assert m['chunks_sha256']==file_hash(base/'chunks.jsonl')
        variants[strategy]=validate_chunks(lines(base/'chunks.jsonl'),contract,DiagnosticTokenizer(),600)
    questions=lines(DATA/'development/candidates.jsonl')
    for q in questions:validate_candidate(q,contract)
    assert len(questions)==len({q['question_id'] for q in questions})==24
    assert all(q['reviewer_provenance'] is None for q in questions)
    guard=verify_extension(ROOT,read(DOCS/'extension_registration.json'),(DOCS/'extension_registration.sha256').read_text().strip())
    files=read(DOCS/'artifact_manifest.json')['files']
    altered=[p for p,h in files.items() if not (ROOT/p).is_file() or file_hash(ROOT/p)!=h]
    assert not changed and not altered and guard['registered_extension_valid']
    return {'task631_implementation':'PARTIAL','historical_files_checked':len(before),'historical_changes':changed,'artifacts_checked':len(files),'artifact_changes':altered,'source_count':len(contract['sources']),'evidence_count':len(contract['evidence']),'variants':variants,'development_candidates':len(questions),'human_review':'PENDING','guard':guard,'training_export':'BLOCKED','scientific_evaluation_readiness':'BLOCKED','note':'Byte/mapping checks do not authenticate reviews or certify current law; strict guard remains incompatible.'}
if __name__=='__main__':print(json.dumps(verify(),ensure_ascii=False,indent=2))
