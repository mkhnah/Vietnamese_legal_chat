"""Read-only70-candidate binding/exposure audit; never author training messages or export."""
from collections import Counter
import subprocess,sys
from .common import *

def family(sid):return sid.split('::')[1] if sid.startswith('DOC::') else sid

def audit():
    inv=read(ROOT/'docs/task73_remediation/v2/task630b_finalization/accepted_inventory.json')
    if digest(inv['bindings'])!=inv['binding_digest']:raise ContractError('SFT binding digest drift')
    qs=lines(FREEZE/'approved_development.jsonl');requests=lines(OLD_DATA/'requests.jsonl')
    targets={s['source_id'] for q in qs for s in q['canonical_evidence']};exposed={s['source_id'] for r in requests for s in r['context']['spans']}
    targetfamilies={family(s) for s in targets};exposedfamilies={family(s) for s in exposed}
    byartifact={p:lines(ROOT/p) for p in {b['payload_artifact'] for b in inv['bindings']}}
    rows=[]
    for b in inv['bindings']:
        candidates=[r for r in byartifact[b['payload_artifact']] if r['review_record'].get('selected_payload_id',r['review_record'].get('selected_candidate_id'))==b['selected_payload_id']]
        if len(candidates)!=1:raise ContractError('ambiguous SFT selected payload')
        row=candidates[0];p=row['selected_payload'] if 'selected_payload' in row else row['frozen_selected_candidate']['candidate_payload']
        if digest(p)!=b['selected_payload_sha256']:raise ContractError('SFT selected payload hash drift')
        if b['training_export_eligible'] is not False or b['authenticated_approval']!='NOT_PROVIDED' or p['training_export_eligible'] is not False:raise ContractError('unexpected SFT authority')
        sources=set(p['source_record_ids']);deps=set(p.get('dependency_source_ids',[]))
        rows.append({'selected_payload_id':b['selected_payload_id'],'cohort':b['cohort'],'sha256_verified':True,
          'direct_sources':sorted(sources),'declared_dependency_sources':sorted(deps),'known_dev_target_overlap':sorted((sources|deps)&targets),
          'known_generated_context_exposure_overlap':sorted((sources|deps)&exposed),'dev_target_family_overlap':sorted({family(s) for s in sources|deps}&targetfamilies),
          'generated_context_family_overlap':sorted({family(s) for s in sources|deps}&exposedfamilies),
          'review_status':p.get('review_status'),'payload_training_export_eligible':p['training_export_eligible'],
          'authentication':'NOT_PROVIDED','semantic_train_release':'NOT_ESTABLISHED','dependency_closure':'UNKNOWN_NOT_CERTIFIED'})
    holdout=read(ROOT/'data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json');sets=[set(holdout[k]) for k in ('original_414_ids','minimum_accepted_423_ids','protected_source_ids')]
    if list(map(len,sets))!=[414,423,437] or not sets[0]<=sets[1]<=sets[2]:raise ContractError('holdout drift')
    for r in rows:r['known_holdout_overlap']=sorted((set(r['direct_sources'])|set(r['declared_dependency_sources']))&sets[2])
    command=[sys.executable,'-B','-m','data_pipeline.utils.validate_gold_annotations_v2','--require-gold-ready']
    run=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    write(DOCS/'logs/training_gate.log',(run.stdout+run.stderr).encode())
    semantic_error=None
    try:
        from data_pipeline.utils.validate_gold_annotations_v2 import load_context
        load_context()
    except ValueError as e:semantic_error=str(e)
    # Any unexpected gate opening aborts rather than silently promoting candidates.
    if run.returncode==0 or semantic_error is None:raise ContractError('unexpected gate behavior; investigate without training')
    protected={'development_target_source_ids':sorted(targets),'development_model_input_source_ids':sorted(exposed),
       'development_target_document_families':sorted(targetfamilies),'development_model_input_document_families':sorted(exposedfamilies),
       'existing_holdout_source_ids':sorted(sets[2]),'development_question_ids':[q['question_id'] for q in qs],
       'generation_output_request_ids':[r['request_id'] for r in requests],
       'policy':'Known exposure inventory only, not a complete dependency graph or an independent final-test split. Do not put these24 questions/references,144 outputs or derived corrections into training. Protect exact/near/semantic descendants and complete reviewed components before release. Evidence remains in retrieval corpus.'}
    publish(DATA/'protected_exposure_inventory.json',protected)
    result={'status':'70_RESEARCH_CANDIDATES_RECHECKED_NOT_TRAIN_READY','binding_digest':inv['binding_digest'],'selected_payload_hashes_verified':len(rows),
      'cohorts':dict(Counter(r['cohort'] for r in rows)),'known_dev_target_overlapping_candidates':sum(bool(r['known_dev_target_overlap']) for r in rows),
      'known_generated_context_overlapping_candidates':sum(bool(r['known_generated_context_exposure_overlap']) for r in rows),
      'dev_target_family_overlapping_candidates':sum(bool(r['dev_target_family_overlap']) for r in rows),
      'generated_context_family_overlapping_candidates':sum(bool(r['generated_context_family_overlap']) for r in rows),
      'holdout_overlapping_candidates':sum(bool(r['known_holdout_overlap']) for r in rows),
      'development_target_sources':len(targets),'generation_input_exposed_sources':len(exposed),'target_families':len(targetfamilies),'generation_input_families':len(exposedfamilies),
      'holdout_counts':[414,423,437],'holdout_nested':True,'pilot19':'NEEDS_EXPERT_REVIEW outside70; expert PENDING; preserved through parent seals',
      'strict_training_gate':{'command':command,'exit_code':run.returncode,'semantic_loader_error':semantic_error,'semantic_validation':'NOT_REACHED_BECAUSE_OWN_STRICT_PREFLIGHT_BLOCKED'},
      'current_law_verification':'UNKNOWN','external_groups':'3 EXTERNAL_UNVERIFIED','human_generation_reviews':0,'training_export_eligible':False,
      'future_training_steps':None,'future_training_token_budget':None,'rows':rows}
    publish(DATA/'sft70_readiness_audit.json',result)
    return {k:v for k,v in result.items() if k!='rows'}

if __name__=='__main__':print(canonical(audit()).decode())
