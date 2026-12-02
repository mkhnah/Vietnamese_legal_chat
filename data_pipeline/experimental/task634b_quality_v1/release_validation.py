"""Additional content binding. This validator cannot grant semantic release authority."""
import json,unicodedata,re
from .common import ContractError,digest

def normalized(x):return re.sub(r'\s+',' ',unicodedata.normalize('NFC',x)).strip().casefold()
def validate_serialized_rows(rows,manifest,protection,contract):
    mapping=protection.get('reviewed_source_to_component')
    if not isinstance(mapping,dict) or not mapping:raise ContractError('reviewed dependency component map absent')
    forbidden=protection.get('forbidden_normalized_questions');forbidden_answers=protection.get('forbidden_answer_digests')
    if not isinstance(forbidden,list) or not forbidden or not isinstance(forbidden_answers,list) or not forbidden_answers:raise ContractError('frozen question/answer denylist absent')
    seen=set()
    for row in rows:
        meta=row['metadata'];messages=row['messages'];refs=meta.get('evidence_references');question=meta.get('question')
        if not isinstance(question,str) or not question.strip() or normalized(question) in forbidden or normalized(question) in seen:raise ContractError('missing/duplicate/protected question')
        seen.add(normalized(question))
        if len(messages)!=3 or [m.get('role') for m in messages]!=['system','user','assistant'] or any(set(m)!={'role','content'} or not isinstance(m['content'],str) for m in messages):raise ContractError('strict messages layout')
        if digest(messages[0]['content'])!=manifest.get('system_prompt_digest'):raise ContractError('system prompt changed')
        if not isinstance(refs,list) or not refs:raise ContractError('no bound context')
        labels=[];observed=set()
        for r in refs:
            u=contract['evidence'].get(r.get('evidence_id'));span=r.get('span',{})
            if not u or span!=u['span']:raise ContractError('evidence identity/span changed')
            source=contract['sources'][span['source_id']]
            if span['source_hash']!=source['source_hash'] or r.get('text')!=source['text'][span['start']:span['end']]:raise ContractError('evidence bytes mismatch')
            if not re.fullmatch(r'S[1-9]\d*',r.get('label','')):raise ContractError('invalid label')
            labels.append(r['label']);observed.add(span['source_id'])
        if len(set(labels))!=len(labels):raise ContractError('duplicate context label')
        expected=question+'\n\nNguồn snapshot:\n'+'\n\n'.join('['+r['label']+'] '+r['span']['source_id']+'\n'+r['text'] for r in refs)
        if messages[1]['content']!=expected:raise ContractError('user context not exact serialized evidence')
        declared=set(meta.get('source_record_ids',[]))
        if not observed<=declared or not declared or not declared<=set(mapping):raise ContractError('hidden/unknown sources')
        if set(meta.get('dependency_component_ids',[]))!={mapping[s] for s in declared}:raise ContractError('forged dependency components')
        response=json.loads(messages[2]['content'])
        if set(response)!={'answer','citations','answerability_response','missing_information'} or not isinstance(response['answer'],str) or not response['answer'].strip():raise ContractError('response schema')
        if not isinstance(response['citations'],list) or any(not isinstance(v,str) for v in response['citations']) or len(set(response['citations']))!=len(response['citations']) or set(response['citations'])-set(labels):raise ContractError('citation labels')
        missing=response['missing_information'];enum=response['answerability_response']
        if enum not in ['ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE'] or not isinstance(missing,list) or any(not isinstance(x,str) or not x.strip() for x in missing):raise ContractError('enum/missing-information schema')
        if enum=='CLARIFY' and not missing:raise ContractError('CLARIFY needs actual structured questions')
        if enum=='ANSWER' and not response['citations']:raise ContractError('ANSWER requires bound citations')
        if digest(response['answer']) in forbidden_answers:raise ContractError('protected answer reused')
        if manifest.get('approved_payload_digests',{}).get(meta['sample_id'])!=digest(messages):raise ContractError('exact serialized approval missing')
    return {'content_bound':len(rows),'semantic_correctness_certified':False}
