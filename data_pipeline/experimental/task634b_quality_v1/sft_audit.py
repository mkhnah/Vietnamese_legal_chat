"""Read-only reconstruction of70 previews plus source reservation diagnostics."""
import collections,json,re
from .common import *
def run():
    from data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer
    from llm_finetuning_serving.finetune.data_preprocessing import parse_sample,encode_sample,AssistantCollator
    tok=tokenizer(PACKAGE);c=load_contract();previews=lines(OLD/'research_serialization_previews.jsonl');oldfeatures=lines(OLD/'research_token_masks.jsonl');qs=lines(OLD/'active_benchmark_candidates_v3.jsonl');proposals=lines(DATA/'proposed_revisions.jsonl')
    reservation=read(OLD/'active_benchmark_protection_manifest_v3.json');blocked=set(reservation['sft_exclusion_ids']);permanent=read(FINAL/'protected_exposure_inventory.json')
    direct={sid for q in qs for sid in q['source_ids']};proposed={sid for p in proposals for sid in p['payload']['source_ids']};possible={s for q in qs for s in q['dependency_closure']['same_document_candidate_ids']}
    forever=set(permanent['existing_holdout_source_ids'])|set(permanent['development_model_input_source_ids']);blocked|=proposed
    allfeatures=[];rows=[];conflicts=[];families=collections.defaultdict(list);answers=collections.defaultdict(list)
    for n,(x,old) in enumerate(zip(previews,oldfeatures),1):
        f=encode_sample(parse_sample(x),tok,2048)
        assert {k:v for k,v in old.items() if k!='sample_id'}==f
        allfeatures.append(f);meta=x['metadata'];refs=meta['evidence_references'];response=json.loads(x['messages'][-1]['content']);ids=set(meta['source_record_ids'])
        for r in refs:
            u=c['evidence'][r['evidence_id']];s=c['sources'][u['span']['source_id']]
            assert r['span']==u['span'] and r['text']==s['text'][r['span']['start']:r['span']['end']] and r['span']['source_hash']==s['source_hash']
        a=f['audit'];start,end=a['assistant_spans'][0]
        assert all(l==-100 for l in f['labels'][:start]) and f['labels'][end-1]==tok.eos_token_id and all(l==-100 for l in f['labels'][end:])
        assert all(l==-100 or l==i for l,i in zip(f['labels'],f['input_ids']))
        overlap=sorted(ids&blocked);question=x['messages'][1]['content'].split('\n\nNguồn snapshot:')[0]
        extraction=any(k in question for k in ['trình bày đầy đủ','Nội dung trọn vẹn','Hãy trích','Tôi muốn đọc','Hãy trình bày chung'])
        missing=response['answerability_response']=='CLARIFY' and not response['missing_information']
        issues=[]
        if missing:issues.append('CLARIFY_STRUCTURED_MISSING_INFORMATION_EMPTY')
        if set(response['citations'])=={r['label'] for r in refs}:issues.append('ALL_PROVIDED_LABELS_CITED; selective citation/distractor handling not demonstrated')
        if extraction:issues.append('EXTRACTIVE_CITATION_CUED_TARGET; not practical reasoning evidence')
        if any(k in question for k in ['mầm non','Chiến lược phát triển','hội đồng tư vấn','hợp tác quốc tế']):issues.append('INDIRECT_STUDENT_LIFE_RELEVANCE')
        body=response['answer'].split('\n\nNguồn (snapshot):')[0]
        norm=lambda z:re.sub(r'\s+',' ',z).strip().casefold()
        answers[norm(body)].append(meta['sample_id'])
        for sid in ids:families[sid].append(meta['sample_id'])
        row={'ordinal':n,'sample_id':meta['sample_id'],'selected_payload_id':meta['original_selected_payload_id'],'serialized_messages_digest':digest(x['messages']),'question':question,'answerability_response':response['answerability_response'],'source_ids':sorted(ids),'actual_mask_eos_replay_match':True,'token_length':a['length'],'supervised_tokens':a['supervised_tokens'],'token_feasible_no_reservation_conflict':not overlap and not a['overlength'],'issues':issues,'training_objectives_claimed':meta['objectives'],'training_objectives_observed':{'valid_json_enum':True,'response_only_mask':True,'selective_citation_with_distractors':False,'abstention':response['answerability_response']=='INSUFFICIENT_EVIDENCE','structured_clarification':response['answerability_response']=='CLARIFY' and bool(response['missing_information']),'practical_reasoning_certified':False},'reservation_overlap':overlap,'human_training_payload_approval':False,'semantic_sufficiency':'NOT_CERTIFIED; no approval transferred from source candidate','new_training_samples_created':False}
        rows.append(row)
        if overlap:
            conflicts.append({'sample_id':meta['sample_id'],'selected_payload_id':meta['original_selected_payload_id'],'sources':[{'source_id':sid,'direct_benchmark':sid in direct,'possible_dependency_not_confirmed':sid in possible,'permanent_holdout_or_development':sid in forever,'conservative_prior_reservation':sid in set(reservation['sft_exclusion_ids']),'benchmark_question_ids':[q['question_id'] for q in qs if sid in q['source_ids'] or sid in q['dependency_closure']['same_document_candidate_ids']]} for sid in overlap],'action':'HOLD_OUT_OF_SFT; no deletion from corpus or release by AI','supervised_tokens':a['supervised_tokens']})
    batch=AssistantCollator(tok.pad_token_id).lists(allfeatures)
    for pad,f in zip(batch['labels'],allfeatures):assert all(l==-100 for l in pad[len(f['labels']):])
    eligibility=[]
    for sid,s in sorted(c['sources'].items()):
        why=[]
        for condition,reason in [(sid in direct,'ACTIVE_BENCHMARK_DIRECT'),(sid in possible,'POSSIBLE_DEPENDENCY_UNRESOLVED'),(sid in proposed-direct,'REGISTERED_PROPOSAL_ADDED_SOURCE'),(sid in forever,'PERMANENT_HOLDOUT_OR_DEV_INPUT'),(sid in blocked,'CONSERVATIVE_RESERVATION')]:
            if condition:why.append(reason)
        eligibility.append({'source_id':sid,'source_hash':s['source_hash'],'reasons':why,'preliminary_not_reserved':not why,'full_closure':'UNKNOWN','source_expansion_authorized':False,'training_export_eligible':False})
    jsonl(DATA/'sft_preview_audit.jsonl',rows);jsonl(DATA/'reservation_conflicts.jsonl',conflicts);jsonl(DATA/'source_eligibility.jsonl',eligibility)
    report={'previews_read':len(rows),'actual_token_mask_eos_replay_matches':len(rows),'all70_padding_checked':True,'total_supervised_tokens':sum(r['supervised_tokens'] for r in rows),'technical_no_conflict':sum(r['token_feasible_no_reservation_conflict'] for r in rows),'no_conflict_supervised_tokens':sum(r['supervised_tokens'] for r in rows if r['token_feasible_no_reservation_conflict']),'conflicts':len(conflicts),'clarify_empty_missing_information':sum('CLARIFY_STRUCTURED_MISSING_INFORMATION_EMPTY' in r['issues'] for r in rows),'answerability_distribution':dict(collections.Counter(r['answerability_response'] for r in rows)),'all_labels_cited':sum(any(x.startswith('ALL_PROVIDED') for x in r['issues']) for r in rows),'extraction_questions':sum(any(x.startswith('EXTRACTIVE') for x in r['issues']) for r in rows),'unique_direct_source_groups':len(families),'same_source_groups':{sid:ids for sid,ids in families.items() if len(ids)>1},'identical_answer_bodies_different_questions':[ids for ids in answers.values() if len(ids)>1],'source_preliminary_unreserved':sum(e['preliminary_not_reserved'] for e in eligibility),'source_count':len(eligibility),'approved_training_samples':0,'new_sft_samples':0,'old_previews_sha256':sha(OLD/'research_serialization_previews.jsonl'),'mask_artifact_sha256':sha(OLD/'research_token_masks.jsonl'),'limits':'Token feasibility60 is not semantic/objective eligibility60. All-label citation and weak practical/abstention coverage prevent claiming these previews train those objectives. Same-source examples must be grouped for split/learning curves.'}
    write(DOCS/'sft_audit_summary.json',report);return report
if __name__=='__main__':print(canonical(run()).decode())
