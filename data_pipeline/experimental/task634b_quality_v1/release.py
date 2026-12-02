"""Versioned future consumer; independent migration plus unchanged semantic Gold gate."""
from .common import *

def approved_data(manifest_path,expected_digest,tokenizer,migration_approval=None):
    """Future explicit independently pinned release, plus unchanged historical Gold gate.

    A same-directory sidecar or self-declared approval is not an authentication source.
    This function cannot pass with the current candidate review bundle.
    """
    from .migration import require_release
    from data_pipeline.experimental.task633.common import FREEZE,strict_load
    from data_pipeline.experimental.task633.finetuning import audit_rows
    require_release(migration_approval)
    m=strict_load(manifest_path)
    if digest(m)!=expected_digest or m.get('release_scope')!='APPROVED_TRAINING_RELEASE':raise ContractError('no pinned training release')
    relative=m.get('benchmark_protection_manifest_path')
    if not isinstance(relative,str):raise ContractError('pinned reviewed benchmark protection path required')
    protection=read(safe(ROOT,relative))
    if digest(protection)!=m.get('benchmark_protection_manifest_digest') or protection.get('semantic_closure')!='HUMAN_REVIEWED_AND_FROZEN' or protection.get('allows_training') is not True:
        raise ContractError('BENCHMARK_PROTECTION_NOT_REVIEWED_FROZEN; no training payload release')
    permanent=read(FINAL/'protected_exposure_inventory.json')
    protected_sources=set(protection['sft_exclusion_ids'])|set(permanent['existing_holdout_source_ids'])|set(permanent['development_model_input_source_ids'])
    if not m.get('independent_reviewer_authority') or not m.get('leakage_audit_digest'):raise ContractError('missing reviewer/leakage provenance')
    features={};summary={};components={};seen=set();all_rows=[]
    from .release_validation import validate_serialized_rows
    contract=load_contract()
    protected=set(m['protected_components'])
    # Protect every known development evidence source as well, irrespective of manifest declarations.
    dev={s['source_id'] for q in lines(FREEZE/'approved_development.jsonl') for s in q['canonical_evidence']}
    for split in ('train','val'):
        spec=m['splits'][split];path=Path(manifest_path).parent/spec['file']
        if Path(spec['file']).is_absolute() or '..' in Path(spec['file']).parts or path.is_symlink():raise ContractError('unsafe dataset path')
        if sha(path)!=spec['sha256']:raise ContractError('dataset bytes changed')
        rows=lines(path);components[split]=set();all_rows.extend(rows)
        validate_serialized_rows(rows,m,protection,contract)
        for row in rows:
            meta=row['metadata'];payload=digest(row['messages'])
            if payload in seen:raise ContractError('duplicate/cross-split payload')
            seen.add(payload)
            if m['approved_payload_digests'].get(meta['sample_id'])!=payload:raise ContractError('unapproved payload')
            cc=set(meta['dependency_component_ids']);components[split]|=cc
            if not cc or cc&protected or set(meta['source_record_ids'])&(dev|protected_sources):raise ContractError('protected or development exposure')
        features[split],summary[split]=audit_rows(rows,tokenizer)
    validate_serialized_rows(all_rows,m,protection,contract)
    if components['train']&components['val']:raise ContractError('source/dependency-component split leakage')
    if any(type(m.get(k)) is not int or m[k]<=0 for k in ('max_steps','supervised_token_budget')):raise ContractError('predeclare positive training-token/step budget')
    return features,summary,m
