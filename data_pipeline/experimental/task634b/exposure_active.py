"""Separate verified direct membership from unresolved dependency over-approximation."""
import copy,collections
from .common import *
def current_unsealed(path,raw,expected):
    if (DOCS/'extension_manifest.json').exists() or sha(path)!=expected or path not in [DOCS/'benchmark_candidates.jsonl',DOCS/'benchmark_candidate_manifest.json',DOCS/'BENCHMARK_REVIEW.html']:raise ContractError('only own unpublished current view may be refreshed')
    path.write_bytes(raw)
def run():
    qs=lines(DATA/'active_benchmark_candidates.jsonl');ex={r['source_id']:r for r in lines(ROOT/'data_pipeline/data/v2/experiments/task634/source_legacy_exposure.jsonl')};p=read(FINAL/'protected_exposure_inventory.json');dev=set(p['development_model_input_source_ids']);hold=set(p['existing_holdout_source_ids']);targets=set(p['development_target_source_ids']);sf70={sid for r in lines(ROOT/'docs/task73_remediation/v2/task634/SFT_V2_CANDIDATE_AUDIT.jsonl') for sid in r['declared_sources']+r['declared_dependencies']};rows=[];revised=[]
    for old in qs:
        q=copy.deepcopy(old);ss=set(q['source_ids']);prev=q['source_exposure'];e={'status':'VERIFIED_DIRECT_MEMBERSHIP_ONLY; no semantic closure inferred',
          'known_training_source_exposure':sorted(s for s in ss if ex[s]['legacy_training_source_exposed']),
          'known_validation_source_exposure':sorted(s for s in ss if ex[s]['legacy_validation_source_exposed']),
          'development_model_input_exposure':sorted(ss&dev),'development_target_exposure':sorted(ss&targets),'holdout437_overlap':sorted(ss&hold),'sft70_source_exposure':sorted(ss&sf70),
          'source_family_training_exposure':prev['training_family_exposure'],
          'possible_dependency_exposure_overapproximation':prev,
          'unresolved_alias_dependency_exposure':'UNKNOWN; same-document literal targets are candidates, not verified links',
          'question_reference_exposure':'No threshold/exact match in actual audited history; independence still requires review',
          'external_pretraining_exposure':'UNKNOWN','scope':'Observed local SFTv1 raw/clean/train/val, SFT70, development input IDs, benchmark150 and actual144 outputs; not universal or family-unseen.'}
        no_any=all(not ex[s]['historical_sft_data_present'] and s not in dev for s in ss)
        e['scoped_source_unseen_challenge_proposal']=no_any;e['challenge_limit']='Direct-source membership only; families exposed and dependency closure UNKNOWN; no independent unseen certification.'
        e['provisional_stratum']='KNOWN_TRAIN_DIRECT_SOURCE' if e['known_training_source_exposure'] else ('KNOWN_DEV_INPUT_DIRECT_SOURCE' if e['development_model_input_exposure'] else ('KNOWN_VAL_OR_RAW_DIRECT_SOURCE' if any(ex[s]['historical_sft_data_present'] for s in ss) else 'NO_OBSERVED_SFT_OR_DEV_DIRECT_SOURCE'))
        q['source_exposure']=e;q['provenance']['construction_parent_payload_digest']=old['payload_digest'];q.pop('payload_digest');q['payload_digest']=digest(q);revised.append(q);rows.append({'question_id':q['question_id'],'payload_digest':q['payload_digest'],'direct_facts':e})
    raw=b''.join(canonical(q)+b'\n' for q in revised);write(DATA/'active_benchmark_candidates_v3.jsonl',raw)
    old_sha=sha(DOCS/'benchmark_candidates.jsonl');current_unsealed(DOCS/'benchmark_candidates.jsonl',raw,old_sha)
    manifest=read(DOCS/'benchmark_candidate_manifest.json');publish(DATA/'construction_v2_manifest.json',manifest);manifest.update(version='task634b-active-candidate-manifest-3',dataset_sha256=sha(DATA/'active_benchmark_candidates_v3.jsonl'),ordered_payloads_digest=digest([q['payload_digest'] for q in revised]),source_exposure_method='Verified direct membership separated from possible unresolved dependency membership. Original v1/v2 drafts preserved.',source_unseen_challenge_proposals=sum(r['source_exposure']['scoped_source_unseen_challenge_proposal'] for r in revised))
    current_unsealed(DOCS/'benchmark_candidate_manifest.json',canonical(manifest)+b'\n',sha(DOCS/'benchmark_candidate_manifest.json'))
    rr=lines(DATA/'active_leakage_rows.jsonl')
    for r,q in zip(rr,revised):
        if r['question_id']!=q['question_id']:raise ContractError('active order mismatch')
        r['construction_v2_payload_digest']=r['payload_digest'];r['payload_digest']=q['payload_digest'];r['verified_direct_exposure']=q['source_exposure']
    write(DATA/'active_leakage_rows_v3.jsonl',b''.join(canonical(r)+b'\n' for r in rr));write(DATA/'active_source_exposure.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    report={'active_candidates':180,'construction_drafts_total':182,'quarantined':2,'exact_question_matches':0,'normalized_question_matches':0,'semantic_threshold_flags':sum(bool(r['semantic_question_flags']) for r in rr),
      'known_direct_train':sum(bool(q['source_exposure']['known_training_source_exposure']) for q in revised),'known_direct_val':sum(bool(q['source_exposure']['known_validation_source_exposure']) for q in revised),
      'known_direct_dev_input':sum(bool(q['source_exposure']['development_model_input_exposure']) for q in revised),'known_direct_dev_target':sum(bool(q['source_exposure']['development_target_exposure']) for q in revised),'known_direct_holdout437':sum(bool(q['source_exposure']['holdout437_overlap']) for q in revised),
      'conservative_direct_or_possible_dependency_train':sum(bool(q['source_exposure']['possible_dependency_exposure_overapproximation']['known_training_source_exposure']) for q in revised),
      'conservative_direct_or_possible_dependency_holdout437':sum(bool(q['source_exposure']['possible_dependency_exposure_overapproximation']['holdout437_overlap']) for q in revised),
      'source_unseen_challenge_proposals':[q['question_id'] for q in revised if q['source_exposure']['scoped_source_unseen_challenge_proposal']],
      'source_family_unseen_candidates':0,'unknown_full_closure':180,'human_reviewed':0,'independent_release':False,'strata':dict(collections.Counter(q['source_exposure']['provisional_stratum'] for q in revised)),'risk_counts':dict(collections.Counter(r['risk'] for r in rr)),
      'v1_audit_sha256':sha(DOCS/'BENCHMARK_LEAKAGE_AUDIT.json'),'replacement_audit_sha256':sha(DOCS/'replacement_audit.json'),'active_dataset_sha256':manifest['dataset_sha256'],'semantic_vectors_reused':'Questions/summaries/evidence unchanged by exposure-only revisions; exact parent digests retained. Actual5800+4 embeddings, no fresh inference claimed.',
      'limitations':'Four source-level challenge proposals are negative membership checks within named project files, not globally/family unseen; full closure and semantics remain UNKNOWN.'}
    publish(DOCS/'BENCHMARK_LEAKAGE_AUDIT_ACTIVE.json',report);return report
if __name__=='__main__':print(canonical(run()).decode())
