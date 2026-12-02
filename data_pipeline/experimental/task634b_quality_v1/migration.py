"""Candidate consumer migration. Independent key authorization is mandatory."""
import base64,subprocess,tempfile
from datetime import datetime
from .common import *
PLAN=DOCS/'consumer_migration_plan.json'
SCOPE='AUTHORIZE_TASK634B_QUALITY_VERSIONED_READ_ONLY_GOLD_CONSUMER'

def load_authorization(path,key_sha256,seal_digest,semantic_registry_path=None,semantic_registry_sha256=None):
    obj=read(Path(path))
    if set(obj)!={'researcher_public_key_hex','receipt'}:raise ContractError('migration authorization envelope')
    try:key=bytes.fromhex(obj['researcher_public_key_hex'])
    except Exception as e:raise ContractError('researcher key encoding') from e
    a={'receipt':obj['receipt'],'public_key':key,'expected_key_sha256':key_sha256,'expected_seal':seal_digest,'semantic_registry_path':semantic_registry_path,'semantic_registry_sha256':semantic_registry_sha256}
    verify_authorization(read(PLAN),a['receipt'],key,key_sha256,seal_digest)
    return a

def verify_authorization(plan,receipt,public_key,expected_key_sha256,expected_seal):
    import hashlib
    if not isinstance(public_key,bytes) or len(public_key)!=32 or hashlib.sha256(public_key).hexdigest()!=expected_key_sha256:raise ContractError('independently pinned researcher key required')
    if not receipt or set(receipt)!={'body','signature_base64'}:raise ContractError('independent signed migration approval absent')
    b=receipt['body']
    if set(b)!={'scope','plan_digest','extension_seal_digest','reviewer','review_timestamp','grants_training_authority'} or b['scope']!=SCOPE or b['plan_digest']!=digest(plan) or b['extension_seal_digest']!=expected_seal or b['grants_training_authority'] is not False or not isinstance(b['reviewer'],str) or not b['reviewer'].strip():raise ContractError('migration approval scope/pins/authority mismatch')
    try:
        t=datetime.fromisoformat(b['review_timestamp'].replace('Z','+00:00'))
        if t.tzinfo is None:raise ValueError('timezone')
        sig=base64.b64decode(receipt['signature_base64'],validate=True)
        if len(sig)!=64:raise ValueError('Ed25519 signature length')
        # RFC8410 SubjectPublicKeyInfo Ed25519 OID + raw32 key; no optional dependency.
        with tempfile.TemporaryDirectory(prefix='task634b-verify-') as tmp:
            d=Path(tmp);(d/'public.der').write_bytes(bytes.fromhex('302a300506032b6570032100')+public_key);(d/'event.json').write_bytes(canonical(b));(d/'signature.bin').write_bytes(sig)
            result=subprocess.run(['openssl','pkeyutl','-verify','-pubin','-inkey',str(d/'public.der'),'-rawin','-in',str(d/'event.json'),'-sigfile',str(d/'signature.bin')],capture_output=True,timeout=10,check=False)
            if result.returncode:raise ValueError('OpenSSL Ed25519 verification failed: '+result.stderr.decode(errors='replace'))
    except Exception as e:raise ContractError('invalid independent migration signature/timestamp') from e
    return {'authorized_read_only_consumer':True,'training_authority_granted':False,'key_sha256':expected_key_sha256}

def approved_preflight(root,approval):
    if Path(root).resolve()!=ROOT:raise ContractError('only pinned repository root')
    if not approval:raise ContractError('MIGRATION_BLOCKED: independent signed researcher approval and external key pin required')
    plan=read(PLAN)
    verify_authorization(plan,approval.get('receipt'),approval.get('public_key'),approval.get('expected_key_sha256'),approval.get('expected_seal'))
    from .guard import verify
    verified=verify(approval['expected_seal'])
    for p,h in plan['alignment_exact_paths'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('alignment bytes differ')
    for p,h in plan['versioned_consumer_files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('consumer bytes differ')
    from data_pipeline.schemas.legal_metadata_v2 import BASELINE
    return read(ROOT/BASELINE),{'exit_code':0,'status':'PASS_AUTHORIZED_VERSIONED_CONSUMER_EXACT_INVENTORY','strict_legacy_status':'UNCHANGED_FAIL_NAMESPACE','verification':verified,'training_authority':False}

def require_release(approval):
    from .consumer_v1 import load_context
    from data_pipeline.utils.validate_gold_annotations_v2 import read_bundle,require_training_export
    # Same semantic validator and ReviewAuthority; no caller readiness booleans.
    bundle,_=read_bundle();context=load_context(ROOT,approval)
    from data_pipeline.utils.gold_review_workflow_v2 import ReviewAuthority
    authority=None
    if approval.get('semantic_registry_path') or approval.get('semantic_registry_sha256'):
        authority=ReviewAuthority.from_pinned_registry(ROOT,approval['semantic_registry_path'],approval['semantic_registry_sha256'])
    require_training_export(context,bundle,authority=authority)
    approved_preflight(ROOT,approval)
    return context

def plan():
    before=read(DOCS/'pre_task_snapshot.json')['files'];paths={p:h for p,h in before.items() if p.startswith('docs/research_alignment/')}
    if len(paths)!=16:raise ContractError('exact alignment count')
    files={str((CODE/n).relative_to(ROOT)):sha(CODE/n) for n in ['consumer_v1.py','migration.py','guard.py','common.py','release.py','release_validation.py','training_v1.py']}
    obj={'version':'task634b-quality-consumer-migration-candidate-1','parent_task634b_seal':PARENT_PIN,'baseline_manifest_sha256':sha(ROOT/'docs/task73_remediation/v1_baseline/baseline_manifest.json'),
      'historical_intake_digest':digest(read(DOCS/'pre_task_snapshot.json')),'alignment_exact_paths':paths,'versioned_consumer_files':files,
      'scope':SCOPE,'activation':'Independent Ed25519 signed receipt binds this plan and final Task634B quality extension seal; caller pins researcher public-key SHA256 outside package.',
      'unchanged_semantic_validators':['validate_overlay','validate_corpus_projection_v2.validate_bundle','validate_legal_evidence_v2.validate_evidence','validate_gold_annotations_v2.require_training_export','ReviewAuthority'],
      'old_callers_modified':False,'old_manifests_modified':False,'unknown_paths_policy':'FAIL_CLOSED_EXACT_EXTENSION_SEAL','external_groups':'PRESERVED_EXTERNAL_UNVERIFIED; fresh base does not consume historical adapter/checkpoints','grants_training_authority':False}
    publish(PLAN,obj);return obj

if __name__=='__main__':print(canonical(plan()).decode())
