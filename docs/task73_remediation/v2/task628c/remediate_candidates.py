"""Snapshot-scoped 6.28C research proposals; never an approval or training writer.

Default: read-only reproduction hashes. --write: fresh-only publication once.
Semantic alignments below are explicit AI source-reading proposals for this
finite review inventory, not a general legal entailment detector.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT))
import argparse
from collections import Counter
import hashlib
import json
import os
import re
import unicodedata
from data_pipeline.schemas.gold_annotation_v2 import (
    load_context,read_json,read_jsonl,content_sha,fingerprint,file_reference,span_matches,
    baseline_preflight,safe_relative,PROJECTION_NAMES,
)
from data_pipeline.utils.gold_benchmark_v2 import comparison_inventory,check_leakage

BASE='data_pipeline/data/v2/gold/task628c'
DOCS='docs/task73_remediation/v2/task628c'
A='data_pipeline/data/v2/gold/task628a'
B='data_pipeline/data/v2/gold/task628b'
VERSION='task628c-research-candidates-1'
PIN_B='b489e39b89b77bc575e7c7e3605520ae28ae82c4bdfd0fd3f34d8675e675f894'
VERDICTS={'SUPPORTED','PARTIALLY_SUPPORTED','CONTRADICTED','UNSUPPORTED','UNKNOWN'}
FACETS=['answers_question','obligations_complete','exceptions_preserved','subjects_preserved','within_source','no_unverified_current_law_assertion']


def encode(value,jsonl=False):
    if isinstance(value,str):return value.encode()
    if jsonl:return ''.join(json.dumps(r,ensure_ascii=False,sort_keys=True,allow_nan=False)+'\n' for r in value).encode()
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()


def write_fresh(path,data):
    safe_relative(path)
    if not any(path.startswith(p+'/') for p in (BASE,DOCS)):raise ValueError('outside_task628c')
    baseline_preflight(ROOT,[path])
    parent=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        parts=path.split('/')
        for part in parts[:-1]:
            try:os.mkdir(part,dir_fd=parent)
            except FileExistsError:pass
            child=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent);os.close(parent);parent=child
        fd=os.open(parts[-1],os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o644,dir_fd=parent)
        with os.fdopen(fd,'wb') as stream:stream.write(data);stream.flush();os.fsync(stream.fileno())
    finally:os.close(parent)


def flat(text):return ' '.join(unicodedata.normalize('NFC',text).casefold().split())
def span(text,quote,start=0):
    i=text.index(quote,start)
    return {'start':i,'end':i+len(quote),'unit':'unicode_codepoint','end_exclusive':True}
def source_ref(c,rid,quote):
    text=c['sources'][rid]['full_content'];s=span(text,quote)
    containers=[u for u in c['units'].values() if u['source_record_id']==rid and
                u['evidence_type'] in {'ARTICLE','CLAUSE','POINT'} and
                u['evidence_span']['start']<=s['start']<s['end']<=u['evidence_span']['end']]
    u=min(containers,key=lambda u:u['evidence_span']['end']-u['evidence_span']['start'])
    return {'source_record_id':rid,'source_sha256':content_sha(text),'source_span':s,'quote':quote,'evidence_id':u['evidence_id']}


def requirements(c,annotations,props):
    ann={r['question_id']:r for r in annotations};rows=[]
    def add(q,key,text,clause=None,deps=(),aliases=()):
        rid=ann[q]['source_record_ids'][0]
        rows.append({'facet_id':key,'question_id':q,'clause_scope':clause,'source':source_ref(c,rid,text),
            'requires_facets':list(deps),'proposed_paraphrase_alignments':list(aliases),
            'original_proposition_ids':[p['proposition_id'] for p in props if p['annotation_id']==ann[q]['annotation_id'] and
                 (text in p['text'] or p['text'] in text)],
            'review_status':'AI_PROPOSED','independent_rule':False,'gold_denominator_member':False})
    edu=[p for p in props if p['annotation_id']==ann['AUDIT6-01']['annotation_id']]
    for i,p in enumerate(edu):add('AUDIT6-01','E'+str(i+1),p['text'])
    labor=[
      ('L1_ACTOR','Người lao động',1,()),('L1_RIGHT','được tạm ứng tiền lương',1,('L1_ACTOR','L1_AGREEMENT','L1_INTEREST')),
      ('L1_AGREEMENT','theo điều kiện do hai bên thỏa thuận',1,()),('L1_INTEREST','không bị tính lãi',1,()),
      ('L2_ACTOR','Người sử dụng lao động',2,()),('L2_DUTY','phải cho người lao động tạm ứng tiền lương',2,('L2_ACTOR','L2_DAYS','L2_CIVIC','L2_DURATION','L2_CAP','L2_EXCEPTION')),
      ('L2_DAYS','tương ứng với số ngày người lao động tạm thời nghỉ việc',2,()),('L2_CIVIC','để thực hiện nghĩa vụ công dân',2,()),
      ('L2_DURATION','từ 01 tuần trở lên',2,()),('L2_CAP','tối đa không quá 01 tháng tiền lương theo hợp đồng lao động',2,()),
      ('L2_RETURN','người lao động phải hoàn trả số tiền đã tạm ứng',2,('L2_DUTY',)),
      ('L2_EXCEPTION','Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.',2,('L2_DUTY',)),
      ('L3_CONDITION','Khi nghỉ hằng năm',3,()),('L3_RIGHT','người lao động được tạm ứng một khoản tiền',3,('L3_CONDITION','L3_MIN')),
      ('L3_MIN','ít nhất bằng tiền lương của những ngày nghỉ',3,())]
    for key,text,clause,deps in labor:
        aliases={'L1_AGREEMENT':['do hai bên thỏa thuận'],'L1_INTEREST':['không tính lãi']}.get(key,[])
        add('AUDIT6-10',key,text,clause,deps,aliases)
    civil=[
      ('C1_CONDITION','Trường hợp mua bán quyền tài sản',1,()),('C1_PAPERS','bên bán phải chuyển giấy tờ',1,('C1_CONDITION',)),
      ('C1_PROCEDURE','làm thủ tục chuyển quyền sở hữu cho bên mua',1,('C1_CONDITION','C1_PAPERS')),
      ('C1_PAY','bên mua phải trả tiền cho bên bán',1,('C1_CONDITION',)),
      ('C2_DEBT','quyền tài sản là quyền đòi nợ',2,()),('C2_GUARANTEE','bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ',2,()),
      ('C2_JOINT','bên bán phải liên đới chịu trách nhiệm thanh toán',2,('C2_DEBT','C2_GUARANTEE','C2_DUE','C2_NONPAY')),
      ('C2_DUE','khi đến hạn',2,()),('C2_NONPAY','người mắc nợ không trả',2,()),
      ('C3_RECEIPT','thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó',3,()),
      ('C3_OR','hoặc',3,()),('C3_REGISTER','từ thời điểm đăng ký việc chuyển quyền sở hữu',3,('C3_OR','C3_LAW')),
      ('C3_LAW','nếu pháp luật có quy định',3,())]
    for key,text,clause,deps in civil:add('AUDIT6-15',key,text,clause,deps)
    return rows


def answer_parts(answer):
    starts=list(re.finditer(r'(?m)^([123])\.\s',answer));parts={}
    for i,m in enumerate(starts):parts[int(m[1])]=answer[m.start():starts[i+1].start() if i+1<len(starts) else len(answer)]
    return parts


def assess(answer,qid,req):
    """Finite candidate assessment with evidence quotes; UNKNOWN outside this scope.

    No fixture IDs or expected test labels determine verdicts. Missing literal
    alignment is a review gap, not general proof that a free paraphrase is wrong.
    """
    relevant=[r for r in req if r['question_id']==qid];parts=answer_parts(answer);observations=[];covered=[];alignments=[]
    for r in relevant:
        scope=parts.get(r['clause_scope'],'') if r['clause_scope'] is not None and parts else answer
        quote=r['source']['quote'];aliases=r['proposed_paraphrase_alignments']
        match=next((x for x in [quote]+aliases if flat(x) in flat(scope)),None)
        if match:
            covered.append(r['facet_id']);alignments.append({'facet_id':r['facet_id'],'matched_text':match,
                'alignment':'EXACT_NORMALIZED' if match==quote else 'AI_PARAPHRASE_ALIGNMENT_REQUIRES_REVIEW'})
    # These differences are read from answer text and paired with source evidence,
    # not inferred from case names or a single unrelated shared keyword.
    if qid=='AUDIT6-10':
        checks=[('tối đa không quá 02 tháng tiền lương theo hợp đồng lao động','L2_CAP','CONTRADICTED','Thay trần 01 tháng bằng 02 tháng.'),
                ('từ 01 ngày trở lên','L2_DURATION','CONTRADICTED','Thay ngưỡng nghỉ từ 01 tuần bằng 01 ngày; không phải hạn hoàn trả.'),
                ('Người sử dụng lao động được tạm ứng tiền lương','L1_ACTOR','CONTRADICTED','Hoán đổi chủ thể hưởng quyền ở khoản 1.'),
                ('người lao động nhập ngũ luôn được tạm ứng theo Điều 101','L2_EXCEPTION','CONTRADICTED','Kết luận khẳng định luôn được tạm ứng trái câu ngoại lệ trong snapshot.'),
                ('mọi người tự động được nhận thêm một khoản thưởng bất kỳ','L2_DUTY','UNSUPPORTED','Snapshot Điều 101 không cung cấp căn cứ cho khoản thưởng tự động.')]
        for quote,key,verdict,reason in checks:
            if flat(quote) in flat(answer):
                r=next(r for r in relevant if r['facet_id']==key)
                observations.append({'proposed_classification':verdict,'answer_quote':quote,'answer_span':span(answer,quote),
                                     'source_facet_id':key,'source':r['source'],'rationale':reason})
        if 'mua bán quyền tài sản' in flat(answer):
            observations.append({'proposed_classification':'UNSUPPORTED','answer_quote':answer,'answer_span':span(answer,answer),
                'source_facet_id':None,'source':None,'rationale':'Nội dung mua bán quyền tài sản không trả lời phạm vi tạm ứng lương Điều 101; không kết luận quy định BLDS tự nó sai.'})
    missing=[r['facet_id'] for r in relevant if r['facet_id'] not in covered]
    edges=[]
    if qid=='AUDIT6-01':
        for key,quote in [('LEARNING_TO_DEVELOPMENT','nhằm phát huy'),('DEVELOPMENT_TO_EMPLOYMENT','để tìm việc làm'),('SOCIETY_CONTRIBUTION','góp phần')]:
            edges.append({'relation_id':key,'quote':quote,'present_candidate':flat(quote) in flat(answer)})
    contradictions=[o for o in observations if o['proposed_classification']=='CONTRADICTED']
    unsupported=[o for o in observations if o['proposed_classification']=='UNSUPPORTED']
    complete=bool(relevant) and not missing and all(e['present_candidate'] for e in edges)
    local='UNKNOWN' if not answer else 'CONTRADICTED' if contradictions else 'UNSUPPORTED' if unsupported else 'SUPPORTED' if complete else 'PARTIALLY_SUPPORTED' if covered else 'UNKNOWN'
    # Two explicitly compared semantic paraphrase facts are locally supported,
    # independently of missing clauses 2/3 and omitted actor wording.
    paraphrase=flat('Việc ứng lương do hai bên thỏa thuận và không tính lãi') in flat(answer)
    return {'proposed_classification':local,'matched_facet_ids':covered,'unmatched_facet_ids':missing,
        'facet_alignments':alignments,'relation_observations':edges,'source_complete_candidate':complete,
        'comparison_observations':observations,'paraphrase_clause1_facts_locally_supported':paraphrase,
        'scope_complete':complete,'gold_denominator_verified':False,'generic_semantic_coverage_certified':False}


def make_bundles(c,annotations,props,req):
    result=[];aa={r['question_id']:r for r in annotations}
    for qid in ['AUDIT6-01','AUDIT6-10','AUDIT6-15']:
        rid=aa[qid]['source_record_ids'][0];text=c['sources'][rid]['full_content']
        old=[p for p in props if p['annotation_id']==aa[qid]['annotation_id']]
        if qid=='AUDIT6-01':
            groups=[old[:3],old[3:7],old[7:10],old[10:]]
            texts=[text[g[0]['source_span']['start']:max(p['source_span']['end'] for p in g)] for g in groups]
            fgroups=[['E1','E2','E3'],['E4','E5','E6','E7'],['E8','E9','E10'],['E11']]
            connectors=['Giáo dục thường xuyên nhằm','nhằm phát huy','để tìm việc làm','góp phần']
        else:
            units=sorted([u for u in c['units'].values() if u['source_record_id']==rid and u['evidence_type']=='CLAUSE'],key=lambda u:u['evidence_span']['start'])
            texts=[u['evidence_text'] for u in units];fgroups=[[r['facet_id'] for r in req if r['question_id']==qid and r['clause_scope']==i+1] for i in range(3)]
            connectors=[None]*3
        for i,quote in enumerate(texts):
            ref=source_ref(c,rid,quote)
            linked=[p['proposition_id'] for p in old if ref['source_span']['start']<=p['source_span']['start'] and p['source_span']['end']<=ref['source_span']['end']]
            row={'bundle_id':qid+'-SEMANTIC-BUNDLE-'+str(i+1),'question_id':qid,'source':ref,
                 'facet_ids':fgroups[i],'original_proposition_ids':linked,
                 'connective':source_ref(c,rid,connectors[i]) if connectors[i] else None,
                 'logical_constraints':[],'review_status':'AI_PROPOSED','complete_only_if_all_facets_preserved':True,
                 'independent_rule_count':None,'gold_denominator_verified':False}
            if qid=='AUDIT6-10' and i==1:row['logical_constraints']=[{'operator':'AND','facets':['L2_CIVIC','L2_DURATION','L2_CAP']},
                 {'operator':'EXCEPTS','from':'L2_EXCEPTION','to':'L2_DUTY','outside_clause2_scope':'NEEDS_REVIEW'},
                 {'operator':'CONDITIONAL_OBLIGATION','from':'L2_RETURN','to':'L2_DUTY','repayment_deadline_inferred':False}]
            if qid=='AUDIT6-15' and i==1:row['logical_constraints']=[{'operator':'AND','facets':['C2_DEBT','C2_GUARANTEE','C2_DUE','C2_NONPAY'],'governs':'C2_JOINT'}]
            if qid=='AUDIT6-15' and i==2:row['logical_constraints']=[{'operator':'OR','facets':['C3_RECEIPT','C3_REGISTER']},
                 {'operator':'REQUIRES','from':'C3_REGISTER','to':'C3_LAW','scope_approval':'PENDING'}]
            result.append(row)
    return result


def correct_propositions(props,req,bundles):
    result=[]
    for p in props:
        row={'corrected_proposition_id':'C628C-'+p['proposition_id'],'original_proposition':p,
             'source_record_id':p['source_record_id'],'source_sha256':p['source_content_sha256'],
             'source_span':p['source_span'],'text':p['text'],'proposition_type':p['proposition_type'],
             'semantic_role':'SEMANTIC_FACET','independent_rule':False,
             'bundle_ids':[b['bundle_id'] for b in bundles if p['proposition_id'] in b['original_proposition_ids']],
             'facet_ids':[r['facet_id'] for r in req if p['proposition_id'] in r['original_proposition_ids']],
             'counting_policy':'Count unique facet_id in context, never sum proposition fragments or enclosing bundles.',
             'alias_of_corrected_proposition_id':None,'review_status':'AI_PROPOSED','human_decision':None,'approval_receipts':[]}
        if p['proposition_type']=='DEADLINE' and '01 tuần' in p['text']:
            row['proposition_type']='CONDITION';row['correction_rationale']='Ngưỡng thời gian nghỉ nghĩa vụ công dân, không phải deadline hoàn trả.'
        elif p['proposition_type']=='AMOUNT':
            container=next(r for r in props if r['annotation_id']==p['annotation_id'] and r['proposition_id']!=p['proposition_id'] and p['text'] in r['text'])
            row['alias_of_corrected_proposition_id']='C628C-'+container['proposition_id'];row['semantic_role']='SEMANTIC_FACET_ALIAS'
            row['correction_rationale']='Mức ít nhất thuộc facet L3_MIN, đã nằm trong quyền khoản 3; không cộng thành yêu cầu độc lập lần hai.'
        elif p['proposition_type']=='PROCEDURE' and 'thời điểm đăng ký' in p['text']:
            row['proposition_type']='GENERAL_RULE';row['correction_rationale']='Nhánh thời điểm thay thế, gắn OR và điều kiện pháp luật có quy định; không tách thành thủ tục vô điều kiện.'
        else:row['correction_rationale']='Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.'
        result.append(row)
    return result


def correct_annotations(c,annotations,bundles):
    result=[]
    for a in annotations:
        row={'corrected_annotation_id':'C628C-'+a['annotation_id'],'original_annotation':a,
             'question_id':a['question_id'],'question_text':a['question_text'],'source_record_ids':a['source_record_ids'],
             'required_evidence_candidates':list(a['required_evidence_ids']),
             'optional_evidence_candidates':list(a['optional_evidence_ids']),
             'semantic_bundle_ids':[b['bundle_id'] for b in bundles if b['question_id']==a['question_id']],
             'clarification_proposal':None,'abstention_proposal':None,'answer':None,
             'scope_status':'SOURCE_SCOPED_REVIEW_REQUIRED','gold_denominator_verified':False,
             'review_status':'AI_PROPOSED','human_decision':None,'approval_receipts':[]}
        q=a['question_id']
        if q=='SCOPE-CLAUSE':
            u=c['units'][a['optional_evidence_ids'][0]];assert u['evidence_type']=='CLAUSE' and u['clause_id'].endswith('CLAUSE-1')
            row['question_text']='Khoản 1 Điều 101 Bộ luật Lao động số 45/2019/QH14 quy định quyền tạm ứng tiền lương và các điều kiện kèm theo như thế nào, theo snapshot?'
            row['required_evidence_candidates']=[u['evidence_id']];row['optional_evidence_candidates']=[]
            row['scope_rationale']='Chỉ khoản 1: người lao động, thỏa thuận hai bên, không lãi; không yêu cầu khoản 2/3.'
        elif q=='SCOPE-POINT':
            u=c['units'][a['optional_evidence_ids'][0]];parent=c['units'][u['parent_evidence_id']]
            assert u['ast_node_id'].endswith('CLAUSE-4::POINT-a') and u['document_number']=='08/2021/TT-BGDĐT'
            text=c['sources'][u['source_record_id']]['full_content'];lead=text[parent['evidence_span']['start']:u['evidence_span']['start']]
            row['question_text']='Theo điểm a khoản 4 Điều 2 Quy chế đào tạo trình độ đại học ban hành kèm Thông tư 08/2021/TT-BGDĐT, thời gian theo kế hoạch học tập chuẩn toàn khóa của hình thức chính quy phải đáp ứng yêu cầu gì? Đối chiếu snapshot và phần dẫn khoản 4.'
            row['required_evidence_candidates']=[u['evidence_id']];row['optional_evidence_candidates']=[parent['evidence_id']]
            row['parent_lead_in']={'source_record_id':u['source_record_id'],'quote':lead,
                'source_span':{'start':parent['evidence_span']['start'],'end':u['evidence_span']['start'],'unit':'unicode_codepoint','end_exclusive':True},
                'source_sha256':u['source_content_sha256'],'evidence_id':parent['evidence_id']}
            row['scope_rationale']='Identity lấy từ AST/hierarchy thật; parent là context bắt buộc, không bắt điểm b làm nội dung trả lời. Snapshot có correction relationship chưa hợp nhất; cần temporal/source review.'
        elif q.startswith('SCOPE-'):
            messages={'SCOPE-CONDITIONS':'Bạn đang hỏi điều kiện của trường hợp nào: tạm ứng theo thỏa thuận, nghỉ nghĩa vụ công dân hay nghỉ hằng năm?',
              'SCOPE-EXCEPTIONS':'Bạn muốn kiểm tra ngoại lệ của quy tắc tại khoản nào và tình huống nào? Nếu là khoản 2 Điều 101 cần làm rõ trường hợp nghĩa vụ công dân/nhập ngũ.',
              'SCOPE-RIGHTS':'Bạn đang hỏi quyền hoặc nghĩa vụ của người lao động hay người sử dụng lao động, trong trường hợp tạm ứng nào?',
              'SCOPE-PRACTICAL':'Cần làm rõ chủ thể, loại nghỉ việc hoặc thỏa thuận liên quan trước khi áp dụng; hiện chưa có đủ dữ kiện vụ việc.',
              'SCOPE-UNRESOLVED':'Bạn cần cung cấp tình huống, lĩnh vực và văn bản hoặc Điều/Khoản muốn tra cứu để xác định nguồn phù hợp.'}
            row['scope_status']='INSUFFICIENT_INFORMATION';row['clarification_proposal']=messages[q]
            row['abstention_proposal']='Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.'
            row['required_evidence_candidates']=[]
        result.append(row)
    return result


def claim_proposal(c,old,answer,qid,req):
    text=old.get('claim_text',old.get('original_text',''));context=old.get('context_text',text)
    a=assess(answer,qid,req);scope=[r for r in req if r['question_id']==qid]
    offset=old.get('answer_span',{}).get('start',0)
    labels=[m for m in re.finditer(r'(?m)^([123])\.\s',answer) if m.start()<=offset]
    clause=int(labels[-1].group(1)) if labels else None
    matches=[r for r in scope if (clause is None or r['clause_scope'] is None or r['clause_scope']==clause)
             and any(flat(q) in flat(text) for q in [r['source']['quote']]+r['proposed_paraphrase_alignments'])]
    comparisons=[]
    for o in a['comparison_observations']:
        if flat(o['answer_quote']) in flat(text):comparisons.append(o)
    clean=re.sub(r'^(?:[123]\.\s*|[,;]\s*|và\s+)','',text.strip(),flags=re.I).rstrip('.;')
    relevant_sources=[c['sources'][r['source']['source_record_id']]['full_content'] for r in scope]
    literal=bool(clean) and any(flat(clean) in flat(src) for src in relevant_sources)
    heading=bool(re.match(r'^Điều\s+\d+\.',text))
    advice='các trường hợp khác cần đối chiếu đầy đủ Điều 101' in text
    para=flat('Việc ứng lương do hai bên thỏa thuận và không tính lãi') in flat(text)
    bad=next((o for o in comparisons if o['proposed_classification']=='CONTRADICTED'),None)
    unsupported=next((o for o in comparisons if o['proposed_classification']=='UNSUPPORTED'),None)
    if heading:role='HEADING_CITATION_IDENTITY';local='UNKNOWN'
    elif bad:role='COMPOUND_CLAIM' if len(matches)>1 else 'ATOMIC_SEMANTIC_CLAIM';local='CONTRADICTED'
    elif unsupported:role='ATOMIC_SEMANTIC_CLAIM';local='UNSUPPORTED'
    elif advice:role='CONTEXT_DEPENDENT_CLAIM';local='UNKNOWN'
    elif para:role='COMPOUND_CLAIM';local='SUPPORTED'
    elif len(matches)>1:role='COMPOUND_CLAIM';local='SUPPORTED' if literal else 'PARTIALLY_SUPPORTED'
    elif 'hoàn trả' in text or 'nhập ngũ' in text or text.strip().startswith((',', ';','và')):
        role='CONTEXT_DEPENDENT_CLAIM';local='SUPPORTED' if literal else 'UNKNOWN'
    elif qid=='AUDIT6-01':role='SEMANTIC_FACET';local='SUPPORTED' if literal else 'UNKNOWN'
    else:role='ATOMIC_SEMANTIC_CLAIM';local='SUPPORTED' if literal else 'UNKNOWN'
    if any(o['proposed_classification']=='CONTRADICTED' for o in comparisons):local='CONTRADICTED'
    elif any(o['proposed_classification']=='UNSUPPORTED' for o in comparisons):local='UNSUPPORTED'
    parent_bad=[o for o in a['comparison_observations'] if o['proposed_classification']=='CONTRADICTED' and flat(o['answer_quote']) in flat(context)]
    dependent={d for r in matches for d in r['requires_facets']}
    lookup={r['facet_id']:r for r in scope};pending=list(dependent)
    while pending:
        key=pending.pop()
        for d in lookup[key]['requires_facets']:
            if d not in dependent:dependent.add(d);pending.append(d)
    missing_dependencies=sorted(dependent-set(a['matched_facet_ids']))
    context_validity='CONTRADICTED' if parent_bad else 'PARTIALLY_SUPPORTED' if missing_dependencies else 'SUPPORTED' if local=='SUPPORTED' else 'UNKNOWN'
    local_observation=('Heading/citation identity, không tính như substantive claim.' if heading else
        'Diễn đạt ứng lương do hai bên thỏa thuận và không tính lãi giữ hai ý khoản 1; không đồng nghĩa trả lời đủ toàn Điều 101.' if para else
        'Lời đề nghị đối chiếu thêm là procedural suggestion, không tự chứng minh đủ scope.' if advice else
        'Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context.')
    components=[]
    for r in matches:
        quote=next((q for q in [r['source']['quote']]+r['proposed_paraphrase_alignments'] if q in text),None)
        if quote:components.append({'facet_id':r['facet_id'],'answer_quote':quote,
            'relative_span':span(text,quote),'source':r['source'],'semantic_role':'SEMANTIC_FACET',
            'local_assessment_proposal':'SUPPORTED','independent_gold_claim':False})
    return {'semantic_role':role,'independently_atomic_proposal':role=='ATOMIC_SEMANTIC_CLAIM',
        'semantic_components':components,'assessment_proposals':{
        'local_claim_correctness':{'proposed_classification':local,'rationale':local_observation},
        'contextual_validity':{'proposed_classification':context_validity,'parent_contradiction_observations':parent_bad},
        'dependency_satisfaction':{'proposed_classification':'PARTIALLY_SUPPORTED' if missing_dependencies else 'SUPPORTED' if dependent else 'UNKNOWN',
                                   'unresolved_or_missing_facet_ids':missing_dependencies},
        'source_relevance':{'proposed_classification':'UNSUPPORTED' if qid=='AUDIT6-10' and 'mua bán quyền tài sản' in flat(answer) else 'SUPPORTED' if literal or para or matches else 'UNKNOWN'},
        'completeness':{'proposed_classification':'SUPPORTED' if a['source_complete_candidate'] else 'PARTIALLY_SUPPORTED' if answer else 'UNKNOWN',
                        'scope':'whole question, not local atom','unmatched_facet_ids':a['unmatched_facet_ids']},
        'unsupported_additions':{'proposed_classification':'UNSUPPORTED' if unsupported else 'UNKNOWN','observations':[unsupported] if unsupported else []},
        'contradiction':{'proposed_classification':'CONTRADICTED' if bad else 'UNKNOWN','observations':[bad] if bad else []}},
        'source_comparison_references':[r['source'] for r in matches],
        'comparison_observations':comparisons,'classification':'UNKNOWN','review_status':'AI_PROPOSED',
        'human_decision':None,'approval_receipts':[], 'atomicity_approved':False}


def conclusions(c,old,req):
    result=[];cases={r['case_id']:r for r in c['cases']}
    for prev in old:
        case=cases[prev['case_id']];answer=case['answer'];q=case['question_id'];a=assess(answer,q,req)
        facets={f:{'proposed_classification':'UNKNOWN','rationale':'Chưa có answer/scope đã duyệt.'} for f in FACETS}
        if answer:
            for f in FACETS:facets[f]={'proposed_classification':'SUPPORTED','rationale':'AI snapshot comparison candidate; independent approval vẫn pending.'}
            facets['answers_question']['proposed_classification']=a['proposed_classification']
            facets['obligations_complete']['proposed_classification']='SUPPORTED' if a['source_complete_candidate'] else 'PARTIALLY_SUPPORTED'
            if not a['source_complete_candidate']:facets['obligations_complete']['rationale']='Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do.'
            if q=='AUDIT6-10':
                if 'L2_EXCEPTION' in a['unmatched_facet_ids']:facets['exceptions_preserved']={'proposed_classification':'PARTIALLY_SUPPORTED','rationale':'Không biểu diễn câu ngoại lệ nhập ngũ trong answer; cần gắn với khoản 2.'}
                obs=a['comparison_observations']
                for o in obs:
                    v=o['proposed_classification'];facets['within_source']={'proposed_classification':v,'rationale':o['rationale']}
                    if o['source_facet_id']=='L1_ACTOR':facets['subjects_preserved']={'proposed_classification':'CONTRADICTED','rationale':o['rationale']}
                    if o['source_facet_id']=='L2_EXCEPTION':facets['exceptions_preserved']={'proposed_classification':'CONTRADICTED','rationale':o['rationale']}
                if a['paraphrase_clause1_facts_locally_supported']:
                    facets['subjects_preserved']={'proposed_classification':'UNKNOWN','rationale':'Chủ thể người lao động chỉ ngầm theo phạm vi; cần reviewer xác nhận, không đổi nhãn supported facts thành câu trả lời đủ Điều.'}
                if any(o['source'] is None for o in obs):
                    for f in ['answers_question','subjects_preserved','obligations_complete','exceptions_preserved']:
                        facets[f]={'proposed_classification':'UNSUPPORTED','rationale':'Answer thuộc mua bán quyền tài sản, không đáp ứng scope Điều 101.'}
            if not a['comparison_observations'] and not a['source_complete_candidate']:
                facets['within_source']={'proposed_classification':'PARTIALLY_SUPPORTED' if q=='AUDIT6-10' and 'L1_AGREEMENT' in a['unmatched_facet_ids'] else 'SUPPORTED',
                                         'rationale':'Trích đúng cục bộ có thể thiếu phạm vi; bỏ điều kiện có nguy cơ mở rộng quyền vô điều kiện.'}
        result.append({'conclusion_proposal_id':'C628C-'+prev['conclusion_id'],'original_conclusion':prev,
            'case_id':case['case_id'],'question_id':q,'answer_sha256':content_sha(answer),'answer':answer,
            'semantic_assessment_proposal':a,'six_facets':facets,
            'source_complete_candidate':a['source_complete_candidate'],
            'classification':'UNKNOWN','semantic_coverage':None,'training_eligible':False,
            'semantic_alias':'WRONG_DURATION_THRESHOLD' if any(o['source_facet_id']=='L2_DURATION' for o in a['comparison_observations']) else None,
            'case_id_preserved':True,'review_status':'AI_PROPOSED','human_decision':None,'approval_receipts':[]})
    return result


PILOT_QUESTIONS={
 'ARTICLE_FULL':'Theo Điều 2 Nghị định 97/2023/NĐ-CP trong snapshot, quy định nào bị bãi bỏ?',
 'CLAUSE_SPECIFIC':'Theo khoản 1 Điều 57 Nghị định 12/2022/NĐ-CP, những người có thẩm quyền nào có thể giao quyền xử phạt vi phạm hành chính cho cấp phó?',
 'POINT_SPECIFIC':'Theo điểm a khoản 1 Điều 107 Bộ luật Dân sự 2015, đất đai được xếp vào nhóm tài sản nào?',
 'MULTI_CLAUSE':'Theo Điều 5 Nghị định 81/2021/NĐ-CP, việc xác định và điều chỉnh giá dịch vụ giáo dục, đào tạo phải tuân theo những nguyên tắc và giới hạn nào?',
 'CONDITIONS':'Theo Điều 86 Luật Giáo dục 2019, học sinh, sinh viên được hưởng chế độ miễn, giảm giá vé khi sử dụng những dịch vụ nào, và việc hưởng chế độ này theo quy định của ai?',
 'EXCEPTIONS':'Theo khoản 3 Điều 5 Nghị định 74/2024/NĐ-CP, các nội dung trả lương đã thỏa thuận có lợi hơn cho người lao động được xử lý thế nào? Trường hợp nào có thể xử lý khác và những chế độ nào người sử dụng lao động không được xóa bỏ hoặc cắt giảm?',
 'RIGHTS_AND_OBLIGATIONS':'Theo Điều 132 Bộ luật Lao động 2019, những chủ thể nào có nghĩa vụ tuân thủ pháp luật về an toàn, vệ sinh lao động?',
 'PRACTICAL_APPLICATION':'Khi xem xét một hành vi vi phạm pháp luật về nhà ở, cần làm rõ những dữ kiện nào trước khi xác định hình thức xử lý và nghĩa vụ bồi thường theo Điều 195 Luật Nhà ở 2023?'}


def pilots(c,old,blocklist):
    rows=[];answers=[];deps=[]
    for r in old:
        row=dict(r);kind=r['primary_question_type'];rid=r['source_record_ids'][0];source=c['sources'][rid]
        row['benchmark_id']='PILOT628C-'+kind;row['original_pilot']=r
        row['question_text']=PILOT_QUESTIONS[kind];row['answer']=None;row['review_status']='DRAFT'
        row['source_exposure_status']='RESERVED_BY_EXISTING_BLOCKLIST_SEMANTIC_DEPENDENCIES_PENDING'
        row['leakage_status']='RECHECK_PENDING';row['current_law_certification']=False
        row['required_context_candidates']=[]
        for eid in row['required_evidence_candidates']:
            u=c['units'][eid]
            if u['evidence_type']=='POINT':
                par=c['units'][u['parent_evidence_id']];lead=source['full_content'][par['evidence_span']['start']:u['evidence_span']['start']]
                row['required_context_candidates'].append({'evidence_id':par['evidence_id'],'quote':lead,
                    'source_span':{'start':par['evidence_span']['start'],'end':u['evidence_span']['start'],'unit':'unicode_codepoint','end_exclusive':True},
                    'source_record_id':rid,'source_sha256':content_sha(source['full_content'])})
        relationships=source.get('version_relationships',[])
        refs=[m.group() for m in re.finditer(r'(?i)(?:khoản\s+\d+\s+)?Điều\s+\d+[a-zđ]?',source['full_content']) if m.start()>len(source['full_content'].split('\n')[0])]
        note={
          'ARTICLE_FULL':'Điều 2 chỉ ghi bãi bỏ khoản 3 Điều 31; không tự diễn giải nội dung khoản bị bãi bỏ hay suy tình trạng hiện hành. Việc gắn Điều 31 với văn bản đích cần review từ toàn văn/quan hệ sửa đổi.',
          'CLAUSE_SPECIFIC':'Dẫn chiếu Điều 48; khoản 2,3 Điều 49; Điều 50–56 là phạm vi chủ thể. Câu hỏi chỉ yêu cầu danh sách dẫn chiếu literal, chưa yêu cầu suy tên chức danh từ nguồn khác. Muốn liệt kê chức danh phải bổ sung nguồn và reservation.',
          'POINT_SPECIFIC':'Giữ parent lead-in: bất động sản bao gồm. Điểm a là đất đai; không đưa nhóm phân loại vào câu hỏi.',
          'MULTI_CLAUSE':'Giữ cả căn cứ pháp luật về giá/cơ chế tự chủ và lộ trình tương xứng chất lượng, trần 15%/năm. Không tự dẫn thêm luật/điều khoản chưa có.',
          'CONDITIONS':'Snapshot dẫn quy định của Chính phủ, chưa cung cấp mức giảm/thủ tục/đối tượng chi tiết ngoài câu này; không suy thêm.',
          'EXCEPTIONS':'Ngoại lệ thỏa thuận khác gắn nội dung trả lương có lợi hơn; không tự áp ngoại lệ để cho phép cắt giảm chế độ bị cấm trong câu kế tiếp. Snapshot quan hệ NĐ38/NĐ74 và hiệu lực phải được review trước current-law use.',
          'RIGHTS_AND_OBLIGATIONS':'Chỉ xác định các chủ thể nêu tại Điều 132; nội dung chi tiết pháp luật an toàn vệ sinh lao động là external dependency chưa giải quyết.',
          'PRACTICAL_APPLICATION':'Nhận diện tính chất/mức độ vi phạm và có thiệt hại; chưa đủ facts/chế tài chi tiết để kết luận ngay loại trách nhiệm hay mức bồi thường.'}[kind]
        deps.append({'benchmark_id':row['benchmark_id'],'source_record_ids':[rid],'additional_source_ids':[],
             'cross_reference_literals':refs,'temporal_relationships':relationships,'review_note':note,
             'dependency_closure_complete':False,'independent_unseen_certified':False,'release_blocked_pending_review':True})
        row['dependency_review']=note;rows.append(row)
        quotes=[c['units'][eid]['evidence_text'] for eid in r['required_evidence_candidates']]
        answers.append({'answer_proposal_id':'ANSWER-PROPOSAL-'+row['benchmark_id'],'benchmark_id':row['benchmark_id'],
             'source_record_ids':[rid],'answer_proposal':None,
             'supporting_source_excerpts':[source_ref(c,rid,q) for q in quotes],
             'required_answer_facets_proposal':note,'review_status':'AI_PROPOSED','human_decision':None,
             'purpose':'REVIEWER_EVIDENCE_GUIDE_ONLY_NOT_SFT_OR_GOLD','approval_receipts':[]})
    inv,missing=comparison_inventory(c)
    # Own pre-rewrite question is lineage, not a new independent question; log it separately.
    history=[{'split':'task628b_pre_rewrite','id':p['benchmark_id'],'question':p['question_text'],'source_record_ids':p['source_record_ids']} for p in old]
    olda=read_jsonl(ROOT,A+'/benchmark_candidates.jsonl')
    inv += [{'split':'task628a_drafts','id':p['benchmark_id'],'question':p['question_text'],'source_record_ids':p['source_record_ids']} for p in olda]
    leakage=check_leakage(rows,inv,missing)
    ancestry=check_leakage(rows,history)
    for row in rows:
        assert set(row['source_record_ids'])<=set(blocklist['future_sft_blocked_source_ids'])
        row['leakage_status']='ID_AND_LEXICAL_CLEAR_DEPENDENCY_REVIEW_PENDING' if leakage['leakage_clear'] else 'BLOCKED'
    leakage.update({'rewrite_ancestry_matches_not_independent_duplicates':ancestry['findings'],
        'blocklist_source_count':len(blocklist['future_sft_blocked_source_ids']),'additional_source_ids':[],
        'reservation_changed':False,'dependency_reviews':deps,'independent_unseen_certified':False,
        'release_allowed':False,'official_answers_all_null':all(r['answer'] is None for r in rows)})
    return rows,answers,leakage


def build():
    assert file_reference(ROOT,B+'/task628b_release_manifest.json')['sha256']==PIN_B
    manifest_b=read_json(ROOT,B+'/task628b_release_manifest.json')
    for path,ref in manifest_b['artifact_references'].items():assert file_reference(ROOT,path)['sha256']==ref['sha256'],path
    c=load_context();annotations=read_jsonl(ROOT,A+'/annotation_candidates.jsonl');props=read_jsonl(ROOT,A+'/proposition_candidates.jsonl')
    originals=read_jsonl(ROOT,A+'/claim_review_candidates.jsonl');atoms=read_jsonl(ROOT,B+'/atomic_claim_candidates.jsonl')
    oldco=read_jsonl(ROOT,A+'/conclusion_review_candidates.jsonl');oldpilot=read_jsonl(ROOT,B+'/pilot_benchmark_candidates.jsonl')
    block=read_json(ROOT,B+'/future_sft_source_blocklist.json');assert len(block['future_sft_blocked_source_ids'])==414
    req=requirements(c,annotations,props);bundles=make_bundles(c,annotations,props,req)
    cp=correct_propositions(props,req,bundles);ca=correct_annotations(c,annotations,bundles)
    cases={r['case_id']:r for r in c['cases']};corrected=[];original_reviews=[]
    for old in atoms:
        case=cases[old['case_id']]
        corrected.append({'corrected_claim_id':'C628C-'+old['atomic_claim_id'],'original_atomic_candidate':old,
            'original_claim_id':old['parent_claim_id'],'case_id':old['case_id'],'question_id':old['question_id'],
            'answer_sha256':old['answer_sha256'],'answer_span':old['answer_span'],'claim_text':old['claim_text'],
            'parent_context_span':old['context_answer_span'],'parent_context_text':old['context_text'],
            **claim_proposal(c,old,case['answer'],case['question_id'],req)})
    for old in originals:
        case=cases[old['case_id']]
        original_reviews.append({'original_claim':old,'original_claim_id':old['claim_id'],
            'corrected_claim_ids':[x['corrected_claim_id'] for x in corrected if x['original_claim_id']==old['claim_id']],
            **claim_proposal(c,old,case['answer'],case['question_id'],req)})
    conclusions_=conclusions(c,oldco,req);pilot,answerprops,leakage=pilots(c,oldpilot,block)
    lineage={'annotations':{a['original_annotation']['annotation_id']:a['corrected_annotation_id'] for a in ca},
             'propositions':{p['original_proposition']['proposition_id']:p['corrected_proposition_id'] for p in cp},
             'original_claims':{r['original_claim_id']:r['corrected_claim_ids'] for r in original_reviews},
             'atomic_candidates':{r['original_atomic_candidate']['atomic_claim_id']:r['corrected_claim_id'] for r in corrected},
             'conclusions':{r['original_conclusion']['conclusion_id']:r['conclusion_proposal_id'] for r in conclusions_},
             'pilots':{r['original_pilot']['benchmark_id']:r['benchmark_id'] for r in pilot},
             'fixture_semantic_aliases':[{'legacy_case_id':r['case_id'],'semantic_alias':r['semantic_alias'],'original_id_preserved':True}
                                       for r in conclusions_ if r['semantic_alias']],
             'old_artifacts_overwritten':False}
    findings=[
      ('C-EDU-01','P1','AUDIT6-01','11 fragments được tổ chức thành 4 bundles nhưng phải kiểm đủ 11 facets và 3 quan hệ; không dùng bundle count làm gold denominator.'),
      ('C-LAB-01','P1','AUDIT6-10','DEADLINE→CONDITION cho ngưỡng 01 tuần; giữ ID legacy WRONG-DEADLINE, thêm semantic alias WRONG_DURATION_THRESHOLD.'),
      ('C-LAB-02','P1','AUDIT6-10','AMOUNT là alias của facet L3_MIN đã nằm trong quyền khoản 3; không đếm hai lần.'),
      ('C-LAB-03','P1','AUDIT6-10','Ngoại lệ nhập ngũ gắn khoản 2; không suy phạm vi ngoài khoản 2 hoặc thời hạn hoàn trả.'),
      ('C-CIVIL-01','P1','AUDIT6-15','Biểu diễn bốn điều kiện AND trước trách nhiệm liên đới; nghĩa vụ hai bên khoản 1 và OR/if thời điểm khoản 3 được giữ.'),
      ('C-SCOPE-01','P1','SCOPE-CLAUSE','Required chỉ khoản 1 Điều 101; không bắt toàn Điều.'),
      ('C-SCOPE-02','P1','SCOPE-POINT','Identity thật là điểm a khoản 4 Điều 2 Quy chế kèm TT08/2021, có lead-in và correction relationship pending.'),
      ('C-SCOPE-03','P2','SCOPE-CONDITIONS/EXCEPTIONS/RIGHTS/PRACTICAL/UNRESOLVED','Năm scope còn thiếu dữ kiện giữ answer null; tạo clarification/abstention proposals, không gán denominator.'),
      ('C-CLAIM-01','P1','ALL-CLAIMS','55 atomic candidates không đều atomic; giữ semantic components/context và phân biệt local correctness với parent validity.'),
      ('C-CLAIM-02','P1','WRONG-LIMIT','02 tháng trái snapshot; repayment child vẫn locally supported, parent clause context contradicted.'),
      ('C-CLAIM-03','P1','PARAPHRASE-UNREVIEWED','Hai ý thỏa thuận/không lãi được nguồn hỗ trợ về ngữ nghĩa; thiếu toàn Điều, actor implicit chờ review.'),
      ('C-PILOT-01','P1','ALL-PILOTS','Rewrite tự nhiên theo 8 nguồn cũ; official answer null, không chứng nhận unseen khi dependency closure chưa đầy đủ.')]
    report={'version':VERSION,'counts':{'annotations':len(ca),'original_propositions':len(props),'corrected_proposition_facets':len(cp),
       'original_claims':len(original_reviews),'atomic_candidates_reviewed':len(corrected),'conclusions':len(conclusions_),'pilot_drafts':len(pilot),
       'semantic_context_bundles':len(bundles),'facet_candidates':len(req)},
       'claim_role_counts':dict(Counter(r['semantic_role'] for r in corrected)),
       'findings':[{'finding_id':i,'severity':sev,'scope':scope,'proposed_correction':note,'review_status':'AI_PROPOSED'} for i,sev,scope,note in findings],
       'gold_data_ready':False,'training_export_allowed':False,'human_review':'PENDING','expert_review':'PENDING',
       'limits':['Finite explicit AI source-reading proposals, not a general semantic entailment engine.',
                 'Unmatched literal facets do not prove an arbitrary paraphrase wrong; alignment proposals need review.',
                 'No current-law certification or independent reviewer approval.','Pilot temporal/cross-reference closure unresolved; no sources added.'],
       'blocklist_source_ids_unchanged':414,'new_source_ids':[],'sft_generator_executed':False}
    outputs={BASE+'/corrected_annotation_candidates.jsonl':encode(ca,True),BASE+'/corrected_proposition_candidates.jsonl':encode(cp,True),
      BASE+'/semantic_requirement_candidates.json':encode({'facets':req,'bundles':bundles,'gold_denominator_verified':False}),
      BASE+'/corrected_claim_candidates.jsonl':encode(corrected,True),BASE+'/original_claim_review_proposals.jsonl':encode(original_reviews,True),
      BASE+'/conclusion_assessment_proposals.jsonl':encode(conclusions_,True),BASE+'/rewritten_pilot_benchmark_candidates.jsonl':encode(pilot,True),
      BASE+'/pilot_answer_proposals.jsonl':encode(answerprops,True),BASE+'/pilot_dependency_leakage_report.json':encode(leakage),
      BASE+'/candidate_lineage_mapping.json':encode(lineage),BASE+'/semantic_remediation_report.json':encode(report)}
    outputs[DOCS+'/review_packet.md']=encode(packet(c,ca,bundles,req,cp,corrected,original_reviews,conclusions_,pilot,answerprops,report))
    outputs[DOCS+'/unsigned_review_checklist.md']=encode(checklist(ca,cp,original_reviews,corrected,conclusions_,pilot))
    refs={r['path']:r for r in c['input_references']}
    for prefix in [A,B,'docs/task73_remediation/v2/task628b']:
        for p in (ROOT/prefix).rglob('*'):
            if p.is_file():refs[str(p.relative_to(ROOT))]=file_reference(ROOT,str(p.relative_to(ROOT)))
    for p in (ROOT/DOCS).glob('*.py'):refs[str(p.relative_to(ROOT))]=file_reference(ROOT,str(p.relative_to(ROOT)))
    manifest={'version':VERSION,'prior_release_manifest_pin':PIN_B,'inputs':[refs[k] for k in sorted(refs)],
      'artifact_sha256':{p:hashlib.sha256(b).hexdigest() for p,b in sorted(outputs.items())},
      'status':'CORRECTED_RESEARCH_CANDIDATES_ONLY','approval_receipts_created':0,'gold_data_ready':False,'training_export_allowed':False}
    outputs[BASE+'/task628c_manifest.json']=encode(manifest)
    return outputs


def packet(c,ann,bundles,req,props,claims,originals,conclusions_,pilot,answerprops,report):
    lines=['# Task 6.28C — Corrected research review packet',
      '\nChỉ là AI_SOURCE_CHECKED/AI_PROPOSED. Không HUMAN_REVIEWED/EXPERT_APPROVED, không gold denominator, không SFT. Giữ signed workflow 6.28A. Cần người nghiên cứu kiểm tra trước independent/expert review.',
      '\nCác proposed_classification SUPPORTED/CONTRADICTED dưới đây là nhận xét AI trong snapshot, không phải classification gold; field classification vẫn UNKNOWN.',
      '\n## Findings\n\n| ID | Severity | Scope | Proposed correction |\n|---|---|---|---|']
    for f in report['findings']:lines.append('| '+f['finding_id']+' | '+f['severity']+' | '+f['scope']+' | '+f['proposed_correction']+' |')
    for a in ann:
        lines+=['\n## '+a['question_id'],'\n'+a['question_text'],'\nScope: '+a['scope_status']+'; required candidates: '+', '.join(a['required_evidence_candidates'])]
        for rid in a['source_record_ids']:
            r=c['sources'][rid];lines+=['\nSource ID `'+rid+'`, SHA-256 `'+content_sha(r['full_content'])+'`.', '\n```text\n'+r['full_content']+'\n```']
        if a.get('parent_lead_in'):lines+=['\nParent lead-in bắt buộc:\n\n```text\n'+a['parent_lead_in']['quote']+'\n```']
        if a['clarification_proposal']:lines+=['\nClarification proposal: '+a['clarification_proposal'],'\nAbstention proposal: '+a['abstention_proposal']]
        for b in bundles:
            if b['question_id']!=a['question_id']:continue
            lines+=['\n### '+b['bundle_id'],'\n```text\n'+b['source']['quote']+'\n```','\nFacets: '+', '.join(b['facet_ids']),
                    '\nConnective/dependencies:\n\n```json\n'+json.dumps({'connective':b['connective'],'constraints':b['logical_constraints']},ensure_ascii=False,indent=2)+'\n```']
            for r in req:
                if r['facet_id'] in b['facet_ids']:lines+=['\n- `'+r['facet_id']+'`: '+r['source']['quote']+'; source span '+str(r['source']['source_span'])+'; requires '+', '.join(r['requires_facets'])]
        for co in conclusions_:
            if co['question_id']!=a['question_id']:continue
            lines+=['\n### Case '+co['case_id'],'\nAnswer SHA-256 `'+co['answer_sha256']+'`.', '\n```text\n'+(co['answer'] or '[Không có answer input; không tự biến clarification thành approved answer]')+'\n```',
              '\nAssessment proposal:\n\n```json\n'+json.dumps(co['semantic_assessment_proposal'],ensure_ascii=False,indent=2)+'\n```',
              '\nSáu facets:\n\n```json\n'+json.dumps(co['six_facets'],ensure_ascii=False,indent=2)+'\n```']
            for cl in claims:
                if cl['case_id']!=co['case_id']:continue
                lines+=['\n#### '+cl['corrected_claim_id'],'\nRole: '+cl['semantic_role']+'; original span '+str(cl['answer_span']),
                  '\n```text\n'+cl['claim_text']+'\n```', '\n```json\n'+json.dumps(cl['assessment_proposals'],ensure_ascii=False,indent=2)+'\n```']
    lines+=['\n## 54 original claims: identity và segmentation lineage',
      '\nHeading/citation không phải substantive claim. Các original claims có corrected_claim_ids rỗng vẫn được kiểm tra, không bị mất khỏi inventory.']
    for r in originals:lines+=['\n- `'+r['original_claim_id']+'` '+r['semantic_role']+' → '+(', '.join(r['corrected_claim_ids']) or '[heading/citation only]')]
    lines+=['\n## Tám rewritten pilot drafts — official answer=null']
    for p,ap in zip(pilot,answerprops):
        lines+=['\n### '+p['benchmark_id'],'\n'+p['question_text'],'\nNguồn: '+', '.join(p['source_record_ids']),
          '\nDependency review: '+p['dependency_review'],'\nAnswer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:']
        for r in ap['supporting_source_excerpts']:lines+=['\n```text\n'+r['quote']+'\n```']
    lines+=['\nQuyết định cần kiểm: đủ facet và quan hệ, local vs contextual validity, source relevance, negative additions, đủ sáu conclusion facets, dependency/temporal scope và reservation trước release.',
      '\nXem unsigned_review_checklist.md. Mọi reviewer/decision để trống. Không export training, không chuyển 6.29.']
    return '\n'.join(lines)+'\n'


def checklist(ann,props,orig,claims,co,pilot):
    lines=['# Checklist chưa ký — Task 6.28C','\nLựa chọn: ACCEPT / REJECT / NEEDS_CORRECTION / INSUFFICIENT_SOURCE / NEEDS_EXPERT_REVIEW. Không tự gán independent approval từ researcher self-review. Các quyết định phải qua workflow xác thực hiện có.',
      '\n| Loại | ID | Nội dung cần duyệt | Quyết định | Reviewer / Ngày | Lý do |','|---|---|---|---|---|---|']
    for kind,rows,key in [('ANNOTATION',ann,'corrected_annotation_id'),('PROPOSITION',props,'corrected_proposition_id'),
        ('ORIGINAL_CLAIM',orig,'original_claim_id'),('CORRECTED_CLAIM',claims,'corrected_claim_id'),('CONCLUSION',co,'conclusion_proposal_id'),('PILOT',pilot,'benchmark_id')]:
        for r in rows:
            lines.append('| '+kind+' | '+r[key]+' | Source/spans/lineage, semantic facets, dependencies và phạm vi | | | |')
            if kind=='CONCLUSION':
                for f in FACETS:lines.append('| CONCLUSION_FACET | '+r[key]+' / '+f+' | Đối chiếu source và claim proposals, không lấy tên fixture làm chứng cứ | | | |')
    return '\n'.join(lines)+'\n'


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args()
    outputs=build()
    if args.write:
        baseline_preflight(ROOT,list(outputs))
        for p,b in outputs.items():write_fresh(p,b)
    print(json.dumps({'written':args.write,'artifact_sha256':{p:hashlib.sha256(b).hexdigest() for p,b in outputs.items()}},indent=2))


if __name__=='__main__':main()
