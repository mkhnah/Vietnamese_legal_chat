"""Research-only serialization of the existing70; never approved training data."""
import collections,hashlib
from .common import *
from data_pipeline.experimental.task634.audit import payloads,question,evidence_ids,quote_bindings,normalized,similarity
from llm_finetuning_serving.finetune.data_preprocessing import parse_sample,encode_sample,AssistantCollator
OBJECTIVES=['JSON_SCHEMA','VALID_ENUM','EVIDENCE_GROUNDING','CITATION_SELECTION','CONDITIONAL_CLARIFICATION','ABSTENTION','ACTOR_EXCEPTION_SCOPE','CONCISE_PRACTICAL_REASONING']
SYSTEM='Trả lời tiếng Việt trong phạm vi snapshot được cung cấp; không chứng nhận hiệu lực hiện hành. Chỉ xuất JSON gồm answer (string), citations (danh sách nhãn S#), answerability_response (ANSWER, CLARIFY hoặc INSUFFICIENT_EVIDENCE), missing_information (danh sách string). Không suy diễn dữ kiện riêng còn thiếu.'

def serialize(b,p,c):
    ids=evidence_ids(p);units=[c['evidence'][i] for i in ids]
    if not units or not question(p).strip() or not p['proposed_answer'].strip():raise ContractError('empty research example')
    refs=[{'label':'S'+str(i+1),'evidence_id':u['id'],'span':u['span'],'text':c['sources'][u['span']['source_id']]['text'][u['span']['start']:u['span']['end']]} for i,u in enumerate(units)]
    clarification=p.get('clarification_required') is True or 'CLARIF' in p.get('answer_strategy','').upper()
    enum='CLARIFY' if clarification else 'ANSWER'
    # A wrapped existing answer is a serialization proposal, never a new approval.
    response={'answer':p['proposed_answer'],'citations':[r['label'] for r in refs],'answerability_response':enum,
              'missing_information':[str(x) for x in p.get('clarification_questions',[])] if clarification else []}
    messages=[{'role':'system','content':SYSTEM},{'role':'user','content':question(p)+'\n\nNguồn snapshot:\n'+'\n\n'.join('['+r['label']+'] '+r['span']['source_id']+'\n'+r['text'] for r in refs)}, {'role':'assistant','content':canonical(response).decode()}]
    return {'messages':messages,'metadata':{'sample_id':'PREVIEW634B-'+digest(messages)[:24],'original_selected_payload_id':b['selected_payload_id'],'original_payload_digest':b['selected_payload_sha256'],
      'source_record_ids':sorted(set(p['source_record_ids']+p.get('dependency_source_ids',[]))),'evidence_references':refs,'research_serialization_only':True,'is_gold':False,'training_approved':False,'approval_transfer':False,'objectives':[o for o in OBJECTIVES if o not in ['ABSTENTION','CONDITIONAL_CLARIFICATION'] or (o=='CONDITIONAL_CLARIFICATION' and clarification)]}}

def candidate_from_permitted_source(payload,policy,expected_policy_digest,c):
    """Future candidate generator boundary; no benchmark material accepted implicitly."""
    if digest(policy)!=expected_policy_digest or policy.get('closure_status')!='HUMAN_REVIEWED_AND_FROZEN' or policy.get('independent_source_authorization') is not True:raise ContractError('reviewed protection/source authorization required before new SFT')
    source_ids=set(payload['source_record_ids'])|set(payload.get('dependency_source_ids',[]))
    if not source_ids or not source_ids<=set(policy['allowed_source_ids']) or source_ids&set(policy['protected_source_ids']):raise ContractError('protected/unapproved source')
    bindings=quote_bindings(payload,c)
    if not bindings or not all(x['exact_quote_match'] and x['source_hash_match'] for x in bindings):raise ContractError('new SFT quote binding')
    if normalized(question(payload)) in policy['forbidden_normalized_questions']:raise ContractError('benchmark/development question reuse')
    if digest(payload['proposed_answer']) in policy['forbidden_answer_digests']:raise ContractError('benchmark/reference/output reuse')
    return {'status':'AI_DRAFT_NEW_REVIEW_REQUIRED','payload':payload,'payload_digest':digest(payload),'training_approved':False}

def run():
    from data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer
    tok=tokenizer(PACKAGE);c=load_contract();inv,selected=payloads();reservation=read(DATA/'benchmark_protection_manifest.json');blocked=set(reservation['sft_exclusion_ids']);bench=lines(DATA/'benchmark_candidates.jsonl')
    previews=[];audit=[];lengths=[];supervised=[];features=[]
    priorrows={r['selected_payload_id']:r for r in lines(ROOT/'docs/task73_remediation/v2/task634/SFT_V2_CANDIDATE_AUDIT.jsonl')}
    for b,p in selected:
        row=serialize(b,p,c);sample=parse_sample(row);feat=encode_sample(sample,tok,2048);a=feat['audit']
        labels=feat['labels'];ids=feat['input_ids'];span=a['assistant_spans'][0]
        if any(labels[j]!=-100 for j in range(span[0])) or labels[span[1]-1]!=tok.eos_token_id or any(v!=-100 for v in labels[span[1]:]):raise ContractError('response mask/EOS')
        if any(l!=-100 and l!=i for l,i in zip(labels,ids)):raise ContractError('label mutation')
        refs=row['metadata']['evidence_references'];response=__import__('json').loads(row['messages'][-1]['content'])
        if response['answerability_response'] not in ['ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE'] or set(response['citations'])-{r['label'] for r in refs}:raise ContractError('response enum/labels')
        protection_overlap=sorted(set(row['metadata']['source_record_ids'])&blocked)
        near=[{'question_id':q['question_id'],'jaccard':similarity(question(p),q['question'])} for q in bench if similarity(question(p),q['question'])>=.7]
        x={'selected_payload_id':b['selected_payload_id'],'original_payload_sha256':b['selected_payload_sha256'],'serialized_proposal_digest':digest(row['messages']),
          'hash_and_quote_binding_pass':all(t['source_hash_match'] and t['exact_quote_match'] for t in quote_bindings(p,c)),
          'original_audit_sha256':digest(priorrows[b['selected_payload_id']]),'canonical_evidence_units':len(refs),'serialized_schema_pass':True,'actual_qwen_template_mask_eos_pass':True,
          'token_audit':a,'within2048':not a['overlength'],'benchmark_reservation_overlap':protection_overlap,'lexical_benchmark_question_flags':near,
          'objectives':row['metadata']['objectives'],'semantic_grounding_and_citation_sufficiency':'NOT_CERTIFIED_BY_WRAPPING; source selections require training-payload review',
          'research_accepted':True,'training_approved':False,'training_export_eligible':False,'new_sft_candidate':False,
          'technical_eligible_without_authority':not a['overlength'] and not protection_overlap and not near,
          'blockers':['BENCHMARK_REVIEW_CLOSURE_FREEZE','EXACT_SERIALIZED_PAYLOAD_APPROVAL','VERSIONED_CONSUMER_APPROVAL','SEMANTIC_GOLD_RELEASE','CUDA_BACKWARD']+(['OVERLENGTH_REASSEMBLY_AND_REVIEW'] if a['overlength'] else [])+(['RESERVED_SOURCE_CONFLICT'] if protection_overlap else [])}
        previews.append(row);audit.append(x);features.append(feat);lengths.append(a['length']);supervised.append(a['supervised_tokens'])
    duplicates=collections.Counter(digest(r['messages']) for r in previews)
    if any(n>1 for n in duplicates.values()):raise ContractError('duplicate research serialization')
    padded=AssistantCollator(tok.pad_token_id).lists(features[:2])
    if any(l!=-100 for rr,f in zip(padded['labels'],features[:2]) for l in rr[len(f['labels']):]):raise ContractError('padding labels')
    write(DATA/'research_serialization_previews.jsonl',b''.join(canonical(r)+b'\n' for r in previews))
    write(DOCS/'SFT_V2_CANDIDATE_AUDIT.jsonl',b''.join(canonical(r)+b'\n' for r in audit))
    write(DATA/'research_token_masks.jsonl',b''.join(canonical({'sample_id':r['metadata']['sample_id'],**f})+b'\n' for r,f in zip(previews,features)))
    def stats(v):
        v=sorted(v);return {'min':min(v),'p50':v[len(v)//2],'p90':v[int(.9*(len(v)-1))],'max':max(v),'sum':sum(v)}
    report={'version':'task634b-serialization-audit-1','existing_candidates':70,'serialized_research_previews':len(previews),'template_mask_eos_pass':len(audit),'within2048':sum(not f['audit']['overlength'] for f in features),
      'overlength':sum(f['audit']['overlength'] for f in features),'token_lengths':stats(lengths),'supervised_tokens':stats(supervised),
      'reservation_conflicts':sum(bool(r['benchmark_reservation_overlap']) for r in audit),'technical_eligible_without_authority':sum(r['technical_eligible_without_authority'] for r in audit),
      'exact_serialized_duplicates':0,'new_sft_candidates':0,'approved_training_samples':0,'train_val_split_created':False,'truncation_applied':False,
      'tokenizer_identity_digest':digest(read(PACKAGE/'tokenizer_identity.json')),'original70_binding_digest':inv['binding_digest'],'research_preview_sha256':sha(DATA/'research_serialization_previews.jsonl'),
      'objective_coverage':dict(collections.Counter(o for r in previews for o in r['metadata']['objectives'])),
      'missing_objectives':'ABSTENTION needs genuinely source-permitted new examples after reviewed benchmark freeze; do not use these benchmark negatives.',
      'budget':'No approved max_steps or supervised-token training budget. Histogram is measured from research previews; choose released split budget after conflicts/overlength and approval.'}
    publish(DOCS/'serialization_validation.json',report);return report

if __name__=='__main__':print(canonical(run()).decode())
