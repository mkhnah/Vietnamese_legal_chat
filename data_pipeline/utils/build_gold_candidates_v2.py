#!/usr/bin/env python3
"""Task 6.28A opt-in candidate/review packet builder. Never exports SFT or approved gold."""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
import argparse
from copy import deepcopy
import json
from data_pipeline.schemas.gold_annotation_v2 import (
    VERSION,BASE,DOCS,NAMES,paths,load_context,fingerprint,content_sha,approval_digest,SPAN,
    schema_document,artifact_bytes,digest_artifacts,fresh_write,baseline_preflight,file_reference,
)
from data_pipeline.utils.gold_review_workflow_v2 import disagreements
from data_pipeline.utils.gold_benchmark_v2 import draft_benchmark
from data_pipeline.utils.review_legal_claims_v2 import review_claim,review_conclusion,CONCLUSION_FACETS

# Literal fragments inspected in the three Task6.28 source snapshots. All
# semantic segmentation, types, subjects and dependency proposals stay AI_PROPOSED.
FRAGMENTS={
 'AUDIT6-01':[(None,'GENERAL_RULE',text) for text in (
  'tạo điều kiện cho mọi người vừa làm vừa học','học liên tục','học tập suốt đời',
  'phát huy năng lực cá nhân','hoàn thiện nhân cách','mở rộng hiểu biết',
  'nâng cao trình độ học vấn, chuyên môn, nghiệp vụ','tìm việc làm','tự tạo việc làm',
  'thích nghi với đời sống xã hội','góp phần xây dựng xã hội học tập.')],
 'AUDIT6-10':[
  (1,'RIGHT','Người lao động được tạm ứng tiền lương'),
  (1,'CONDITION','theo điều kiện do hai bên thỏa thuận'),(1,'LIMITATION','không bị tính lãi.'),
  (2,'OBLIGATION','Người sử dụng lao động phải cho người lao động tạm ứng tiền lương'),
  (2,'CONDITION','tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân'),
  (2,'DEADLINE','từ 01 tuần trở lên'),(2,'LIMITATION','tối đa không quá 01 tháng tiền lương theo hợp đồng lao động'),
  (2,'OBLIGATION','người lao động phải hoàn trả số tiền đã tạm ứng.'),
  (2,'EXCEPTION','Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.'),
  (3,'CONDITION','Khi nghỉ hằng năm'),
  (3,'RIGHT','người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.'),
  (3,'AMOUNT','ít nhất bằng tiền lương của những ngày nghỉ.')],
 'AUDIT6-15':[
  (1,'CONDITION','Trường hợp mua bán quyền tài sản'),
  (1,'OBLIGATION','bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua'),
  (1,'OBLIGATION','bên mua phải trả tiền cho bên bán.'),
  (2,'CONDITION','Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ'),
  (2,'OBLIGATION','bên bán phải liên đới chịu trách nhiệm thanh toán'),
  (2,'CONDITION','nếu khi đến hạn mà người mắc nợ không trả.'),
  (3,'GENERAL_RULE','Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó'),
  (3,'PROCEDURE','hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu'),(3,'CONDITION','nếu pháp luật có quy định.')],
}
DEPENDENCIES={'AUDIT6-10':[(1,0,'REQUIRES'),(2,0,'LIMITS'),(4,3,'REQUIRES'),(5,3,'LIMITS'),(6,3,'LIMITS'),(7,3,'CONTEXT'),(8,3,'EXCEPTS'),(9,10,'REQUIRES'),(11,10,'LIMITS')],
              'AUDIT6-15':[(0,1,'REQUIRES'),(0,2,'REQUIRES'),(3,4,'REQUIRES'),(5,4,'REQUIRES'),(8,7,'REQUIRES'),(7,6,'CONTEXT')]}


def make_candidates(context):
    old_maps={m['question_id']:m for m in context['evidence_bundles']['approved-only']['question_evidence_mapping.jsonl']}
    annotations=[];propositions=[]
    for q in context['gold']['questions']:
        qid=q['question_id'];old=old_maps[qid];aid='ANNO-CANDIDATE-'+qid
        source_ids=sorted({r['source_record_id'] for r in q['references']})
        required=list(old['required_evidence']) if qid in FRAGMENTS else []
        a={'annotation_id':aid,'question_id':qid,'question_text':q['question'],'question_hash':content_sha(q['question']),
           'question_types':q['question_types'],'source_record_ids':source_ids,
           'source_fingerprints':{rid:context['sources'][rid]['source_content_sha256'] for rid in source_ids},
           'required_evidence_ids':required,'required_propositions':[],'proposition_fingerprints':{},
           'optional_evidence_ids':list(old['candidate_evidence']) if not required else [],'excluded_evidence_ids':[],
           'dependency_relations':[],'scope_definition':{'description':q['question'],'denominator_complete':False,
             'required_set_verified_by_human':False,'unresolved_dependencies':['Human review of completeness, references and cross-clause dependencies is pending.']},
           'answer_claims':[],'claim_fingerprints':{},'conclusion_requirements':[],
           'review_status':'SOURCE_CHECKED' if qid in FRAGMENTS else 'AI_PROPOSED',
           'reviewer_provenance':{'origin':'AI_PROPOSAL','actor':'Codex','source_verification':'SOURCE_CHECKED' if qid in FRAGMENTS else 'PENDING','approval_receipts':[]},
           'annotation_version':'0.1-candidate','projection_mode':'approved-only','current_law_certified':False,
           'purpose':'REGRESSION_REVIEW_CANDIDATE' if qid in FRAGMENTS else 'SCOPE_REVIEW_CANDIDATE'}
        local=[]
        for number,kind,quote in FRAGMENTS.get(qid,[]):
            pool=[context['units'][eid] for eid in required]
            u=next(u for u in pool if (number is None or u['ast_node_id'].endswith('::CLAUSE-'+str(number))) and quote in u['evidence_text'])
            if u['evidence_text'].count(quote)!=1:raise ValueError('ambiguous_curated_literal')
            start=u['evidence_span']['start']+u['evidence_text'].index(quote);end=start+len(quote)
            pid='PROP-CANDIDATE-'+fingerprint([aid,u['source_record_id'],start,end,kind])[:24]
            p={'proposition_id':pid,'annotation_id':aid,'source_record_id':u['source_record_id'],'evidence_id':u['evidence_id'],
               'source_content_sha256':u['source_content_sha256'],'source_span':{'start':start,'end':end,'unit':'unicode_codepoint','end_exclusive':True},
               'text':quote,'proposition_type':kind,'subject':None,'action':None,'condition':None,'exception':None,'limitation':None,
               'dependency':[],'review_status':'AI_PROPOSED','source_binding_status':'SOURCE_CHECKED',
               'provenance':{'origin':'AI_PROPOSAL','evidence_source_location':deepcopy(u['provenance']['source_location']),
                 'source_record_fingerprint':u['provenance']['source_record_fingerprint'],'approval_receipts':[]},'unavailable_fields':[]}
            field={'CONDITION':'condition','EXCEPTION':'exception','LIMITATION':'limitation','AMOUNT':'limitation','DEADLINE':'limitation',
                   'RIGHT':'action','OBLIGATION':'action','PROCEDURE':'action'}.get(kind)
            if field:p[field]={'text':quote,'source_span':deepcopy(p['source_span']),'review_status':'AI_PROPOSED'}
            # A subject is only copied when literally present in this fragment; no inferred actor.
            subjects=('Người sử dụng lao động','Người lao động','người lao động','bên bán','bên mua')
            subject=next((s for s in subjects if quote.startswith(s)),None)
            if subject:p['subject']={'text':subject,'source_span':{'start':start,'end':start+len(subject),'unit':'unicode_codepoint','end_exclusive':True},'review_status':'AI_PROPOSED'}
            local.append(p)
        for i,j,relation in DEPENDENCIES.get(qid,[]):
            local[i]['dependency'].append(local[j]['proposition_id'])
            a['dependency_relations'].append({'from':local[i]['proposition_id'],'to':local[j]['proposition_id'],'relation':relation,'review_status':'AI_PROPOSED'})
        for p in local:
            p['unavailable_fields']=[key for key in ('subject','action','condition','exception','limitation') if p[key] is None]
        a['required_propositions']=[p['proposition_id'] for p in local]
        a['proposition_fingerprints']={p['proposition_id']:approval_digest(p) for p in local}
        a['conclusion_requirements']=[{'requirement_id':aid+'-CONCLUSION','description':'Answer the scope without omitting proposed required propositions, conditions, exceptions or actor constraints; human adjudication required.',
                                      'proposition_ids':a['required_propositions'],'review_status':'AI_PROPOSED'}]
        annotations.append(a);propositions.extend(local)
    by_question={a['question_id']:a for a in annotations};claims=[];conclusions=[]
    for case in context['cases']:
        a=by_question[case['question_id']];answer=case['answer'];cursor=0
        for line in answer.splitlines(keepends=True):
            text=line.rstrip('\r\n');start=cursor;cursor+=len(line)
            if not text.strip():continue
            props=[p for p in propositions if p['annotation_id']==a['annotation_id'] and p['text'] in text]
            claim={'claim_id':'CLAIM-CANDIDATE-'+fingerprint([case['case_id'],start,text])[:24],
                   'annotation_id':a['annotation_id'],'case_id':case['case_id'],'question_id':case['question_id'],
                   'answer_sha256':content_sha(answer),'answer_span':{'start':start,'end':start+len(text),'unit':'unicode_codepoint','end_exclusive':True},
                   'claim_text':text,'proposition_ids':[p['proposition_id'] for p in props],
                   'evidence_ids':list(dict.fromkeys(p['evidence_id'] for p in props)),
                   'classification':'UNKNOWN','proposed_classification':'UNKNOWN','review_status':'NEEDS_REVIEW',
                   'provenance':{'origin':'AI_PROPOSAL','case_input_path':'data_pipeline/data/v2/evidence/task628/regression_cases.jsonl','approval_receipts':[]},
                   'reason':'No authenticated human approval for scope and this claim.'}
            claim.update(review_claim(claim,a,True));claims.append(claim);a['answer_claims'].append(claim['claim_id'])
        conclusion={'conclusion_id':'CONCLUSION-CANDIDATE-'+case['case_id'],'annotation_id':a['annotation_id'],'case_id':case['case_id'],
                    'claim_ids':[c['claim_id'] for c in claims if c['case_id']==case['case_id']],
                    'answer_sha256':content_sha(answer),'approval_receipts':[],'classification':'UNKNOWN',
                    'facets':{f:'UNKNOWN' for f in CONCLUSION_FACETS},'semantic_coverage':None,'review_status':'NEEDS_REVIEW','training_eligible':False}
        conclusions.append(conclusion)
    for a in annotations:
        a['claim_fingerprints']={c['claim_id']:approval_digest(c) for c in claims if c['annotation_id']==a['annotation_id']}
    # No semantic review or receipt is created by this builder.
    return annotations,propositions,claims,conclusions


def build_bundle(context):
    annotations,props,claims,conclusions=make_candidates(context)
    benchmark,leakage,bmanifest=draft_benchmark(context)
    conflicts=disagreements(annotations)
    registry={'reviewers':[],'status':'NO_REVIEWER_ENROLLED','trust_policy':'Human operator must authenticate identity and pin registry SHA out of band; candidate registry grants no authority.'}
    queue={'independent_review':'PENDING','conflicts':conflicts,'annotation_ids':[a['annotation_id'] for a in annotations],
           'proposition_ids':[p['proposition_id'] for p in props],'claim_ids':[c['claim_id'] for c in claims],
           'conclusion_ids':[c['conclusion_id'] for c in conclusions],'benchmark_ids':[b['benchmark_id'] for b in benchmark],
           'actions':['Authenticate reviewer identity and scope','Review required evidence/propositions and dependencies',
                      'Review every claim and conclusion against source spans','Adjudicate disagreements','Approve an independent benchmark version'],
           'approval_by_tests_forbidden':True}
    bundle={'gold_annotation_schema.json':schema_document(),'annotation_candidates.jsonl':annotations,'proposition_candidates.jsonl':props,
            'claim_review_candidates.jsonl':claims,'conclusion_review_candidates.jsonl':conclusions,'reviewer_queue.json':queue,
            'reviewer_registry.json':registry,'benchmark_candidates.jsonl':benchmark,'benchmark_manifest.json':bmanifest,'leakage_report.json':leakage}
    from data_pipeline.utils.validate_gold_annotations_v2 import assess_bundle
    assessment=assess_bundle(context,bundle)
    if not assessment['integrity_pass']:raise ValueError('candidate_validation_failed:'+str(assessment['errors']))
    bundle['quality_gate_report.json']=assessment['quality_gate']
    bundle['annotation_manifest.json']={'version':VERSION,'purpose':'AI_PROPOSED_OR_SOURCE_CHECKED_CANDIDATES_NOT_APPROVED_GOLD',
      'input_references':context['input_references'],'counts':{'annotations':len(annotations),'propositions':len(props),'claims':len(claims),'conclusions':len(conclusions),'benchmark_candidates':len(benchmark)},
      'artifact_sha256':digest_artifacts(bundle),'no_training_export':True,'current_law_certified':False}
    from data_pipeline.utils.validate_gold_annotations_v2 import validate_bundle
    report=validate_bundle(context,bundle,require_report=False)
    if not report['success']:raise ValueError('independent_validation_failed:'+str(report['errors']))
    bundle['independent_validation_report.json']=report
    bundle['annotation_manifest.json']['artifact_sha256'].update(digest_artifacts({'independent_validation_report.json':report}))
    if validate_bundle(context,bundle)!=report:raise ValueError('unstable_independent_validation')
    return bundle


def run(check_only=False):
    baseline_preflight(ROOT,() if check_only else list(paths().values()))
    context=load_context();bundle=build_bundle(context)
    if not check_only:baseline_preflight(ROOT,list(paths().values()))
    for name,p in paths().items():
        if not check_only:fresh_write(ROOT,p,artifact_bytes(name,bundle[name]))
    for ref in context['input_references']:
        if file_reference(ROOT,ref['path'])!=ref:raise ValueError('input_changed_during_build:'+ref['path'])
    baseline_preflight(ROOT)
    return {'success':True,'check_only':check_only,'quality_gate':bundle['quality_gate_report.json'],
            'counts':bundle['annotation_manifest.json']['counts'],'artifact_sha256':{paths()[n]:h for n,h in digest_artifacts(bundle).items()}}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check-only',action='store_true');args=p.parse_args(argv)
    try:print(json.dumps(run(args.check_only),ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,KeyError,TypeError,StopIteration) as e:print(json.dumps({'success':False,'error':str(e)},ensure_ascii=False));return 1


if __name__=='__main__':raise SystemExit(main())
