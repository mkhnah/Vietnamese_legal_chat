#!/usr/bin/env python3
"""Three manually inspected snapshot scopes; source excerpts and adversarial tests only.

This is not an SFT generator or an independent expert annotation service. Scope
and mutation decisions below were reviewed against the literal Task 6.27 sources.
No generated legal answer or adapter output is used as ground truth.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
from copy import deepcopy
import argparse
import json
from data_pipeline.schemas.legal_evidence_v2 import (
    VERSION, GOLD, CASES, PROJECTION_NAMES, load_context, artifact_bytes, content_sha,
    fingerprint, fresh_write, baseline_preflight, digest_artifacts,
)
from data_pipeline.utils.extract_legal_evidence_v2 import extract_all


def fixtures(context):
    units,_,_=extract_all(context,'approved-only')
    rows=context['projections']['approved-only'][PROJECTION_NAMES['approved-only']]
    targets=[('AUDIT6-01','43/2019/QH14',41),('AUDIT6-10','45/2019/QH14',101),('AUDIT6-15','91/2015/QH13',450)]
    records={key:next(r for r in rows if r['document_number']==law and r['article_number']==n and not r['hierarchy']['source_fields']['is_annex']) for key,law,n in targets}
    review={'method':'MANUAL_SNAPSHOT_REVIEW','reviewer':'Codex Task 6.28 literal source-reading audit',
            'independent_legal_expert_review':False,
            'rationale':'Reviewed snapshot/AST for these regression requirements only; no current-law or independent legal expert certification.'}
    def ref(r,kind,node=None):return {'source_record_id':r['source_record_id'],'evidence_type':kind,'ast_node_id':node or r['source_record_id']}
    texts={'AUDIT6-01':'Điều 41 Luật Giáo dục số 43/2019/QH14 quy định đầy đủ những mục tiêu nào của giáo dục thường xuyên theo snapshot?',
           'AUDIT6-10':'Trình bày toàn bộ Điều 101 Bộ luật Lao động số 45/2019/QH14 về tạm ứng tiền lương, gồm điều kiện, giới hạn, hoàn trả và ngoại lệ theo snapshot.',
           'AUDIT6-15':'Trình bày toàn bộ nội dung Điều 450 Bộ luật Dân sự số 91/2015/QH13 về mua bán quyền tài sản theo snapshot.'}
    questions,annotations=[],[]
    for key,r in records.items():
        types=['ARTICLE_FULL'] if key!='AUDIT6-10' else ['ARTICLE_FULL','MULTI_CLAUSE','CONDITIONS','EXCEPTIONS','RIGHTS_AND_OBLIGATIONS']
        references=[ref(r,'ARTICLE')]
        required=references if key=='AUDIT6-01' else [ref(r,'CLAUSE',r['source_record_id']+'::CLAUSE-'+str(n)) for n in (1,2,3)]
        q={'question_id':key,'question':texts[key],'question_types':types,'references':references};questions.append(q)
        labels={'AUDIT6-01':[['GENERAL_RULE']],
                'AUDIT6-10':[['RIGHT','CONDITION','LIMITATION'],['OBLIGATION','CONDITION','LIMITATION','EXCEPTION','DEADLINE','AMOUNT','PROHIBITION'],['RIGHT','CONDITION','AMOUNT']],
                'AUDIT6-15':[['OBLIGATION','PROCEDURE'],['CONDITION','OBLIGATION','DEADLINE'],['GENERAL_RULE','CONDITION']]}[key]
        tags=[{'reference':rr,'tags':tt} for rr,tt in zip(required,labels)]
        annotations.append({'annotation_id':'SNAPSHOT-GOLD-'+key,'question_id':key,'question_sha256':content_sha(q['question']),
                            'question_types':types,'source_record_id':r['source_record_id'],'source_content_sha256':r['content_fingerprint'],
                            'required_set_complete':True,'required_references':required,'tags':tags,'review':deepcopy(review),
                            'verification_scope':'SNAPSHOT_REQUIREMENT_SET_ONLY_NOT_ANSWER_SEMANTICS'})
    r=records['AUDIT6-10'];point=next(u for u in units if u['evidence_type']=='POINT' and u['confidence_status']=='VERIFIED')
    pr={k:point[k] for k in ('source_record_id','evidence_type','ast_node_id')}
    extra=[('SCOPE-CLAUSE',['CLAUSE_SPECIFIC'],[ref(r,'CLAUSE',r['source_record_id']+'::CLAUSE-1')],'Khoản 1 Điều 101 quy định gì theo snapshot?'),
           ('SCOPE-POINT',['POINT_SPECIFIC'],[pr],'Điểm được chỉ định trong source reference quy định gì?'),
           ('SCOPE-CONDITIONS',['CONDITIONS'],[ref(r,'ARTICLE')],'Điều kiện áp dụng nào liên quan đến tình huống chưa được cung cấp?'),
           ('SCOPE-EXCEPTIONS',['EXCEPTIONS'],[ref(r,'ARTICLE')],'Những ngoại lệ nào liên quan đến trường hợp chưa rõ phạm vi?'),
           ('SCOPE-RIGHTS',['RIGHTS_AND_OBLIGATIONS'],[ref(r,'ARTICLE')],'Quyền và nghĩa vụ của chủ thể chưa xác định là gì?'),
           ('SCOPE-PRACTICAL',['PRACTICAL_APPLICATION','MULTI_CLAUSE','CONDITIONS','EXCEPTIONS'],[ref(r,'ARTICLE')],'Áp dụng vào tình huống thực tế chưa đủ dữ kiện như thế nào?'),
           ('SCOPE-UNRESOLVED',['PRACTICAL_APPLICATION'],[],'Tôi cần làm gì trong trường hợp này?')]
    for key,types,refs,text in extra:questions.append({'question_id':key,'question':text,'question_types':types,'references':refs})
    gold={'version':VERSION,'purpose':'Task 6.28 regression annotations, not SFT or independent benchmark',
          'independent_legal_expert_review':False,'questions':questions,'annotations':annotations}
    cases=[];byid={u['evidence_id']:u for u in units}
    def ids(key):
        a=next(a for a in annotations if a['question_id']==key)
        result=[]
        for rr in a['required_references']:
            u=next(u for u in units if all(u.get(k)==rr[k] for k in rr))
            if u['confidence_status']!='VERIFIED':raise ValueError('gold_source_not_resolved')
            result.append(u['evidence_id'])
        return result
    def add(key,suffix,answer,covered=None,claim=None,rationale=None):
        a=next(a for a in annotations if a['question_id']==key)
        row={'case_id':key+'-'+suffix,'question_id':key,'answer':answer,'fixture_only':True,
             'purpose':'Regression only, never a training answer','answer_review':None}
        if covered is not None:
            row['answer_review']={'question_id':key,'answer_sha256':content_sha(answer),'annotation_fingerprint':fingerprint(a),
                                  'covered_evidence':covered,'missing_evidence':[x for x in ids(key) if x not in covered],
                                  'unresolved_evidence':[],'claim_inventory_complete':False,'conclusion_checked':False,
                                  'claims':[claim] if claim else [],'provenance':{**review,'rationale':rationale or 'Manual literal source-excerpt comparison only; conclusion and full claim inventory remain unverified.'}}
        cases.append(row)
    for key,r in records.items():add(key,'FULL-SOURCE',r['full_content'],ids(key))
    kk=ids('AUDIT6-15');add('AUDIT6-15','CLAUSE3-ONLY',byid[kk[2]]['evidence_text'],[kk[2]])
    add('AUDIT6-01','PARTIAL-QUOTE','Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học',[])
    key='AUDIT6-10';r=records[key];kk=ids(key)
    exception='Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.'
    condition='theo điều kiện do hai bên thỏa thuận '
    assert exception in r['full_content'] and condition in r['full_content']
    add(key,'MISSING-EXCEPTION',r['full_content'].replace(exception,''),[kk[0],kk[2]],rationale='Manual comparison: missing clause 2 paragraph on military service; clause 2 is not fully covered.')
    add(key,'MISSING-CONDITION',r['full_content'].replace(condition,''),kk[1:])
    for suffix,old,new,target in [('WRONG-LIMIT','01 tháng','02 tháng',1),('WRONG-DEADLINE','01 tuần','01 ngày',1),('WRONG-SUBJECT','1. Người lao động','1. Người sử dụng lao động',0)]:
        answer=r['full_content'].replace(old,new);assert answer!=r['full_content']
        claim={'verdict':'CONFLICTING','evidence_ids':[kk[target]],'reason':'Adversarial fixture changes '+repr(old)+' to '+repr(new)+' against literal source; not a legal rule.'}
        add(key,suffix,answer,[eid for i,eid in enumerate(kk) if i!=target],claim)
    for suffix,verdict,tail in [('WRONG-CONCLUSION','CONFLICTING','\nKết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.'),
                                ('UNSUPPORTED-CLAIM','UNSUPPORTED','\nClaim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.')]:
        add(key,suffix,r['full_content']+tail,kk,{'verdict':verdict,'evidence_ids':[kk[1]],'reason':'Adversarial added claim manually reviewed against clause 2; correct quotations do not validate this extra claim.'})
    add(key,'FOREIGN-SOURCE',records['AUDIT6-15']['full_content'],[],{'verdict':'UNSUPPORTED','evidence_ids':kk,'reason':'BLDS article 450 cannot supply the BLLD article 101 requested.'})
    add(key,'PARAPHRASE-UNREVIEWED','Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101.')
    for q in questions[3:]:cases.append({'case_id':q['question_id']+'-NO-GOLD','question_id':q['question_id'],'answer':'','answer_review':None,'fixture_only':True})
    return gold,cases


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check-only',action='store_true');args=parser.parse_args(argv)
    try:
        baseline_preflight(ROOT,() if args.check_only else [GOLD,CASES])
        c=load_context();gold,cases=fixtures(c)
        outputs={GOLD:gold,CASES:cases}
        if not args.check_only:
            baseline_preflight(ROOT,list(outputs))
            for path,value in outputs.items():fresh_write(ROOT,path,artifact_bytes(path,value))
        for ref in c['input_references']:
            from data_pipeline.schemas.legal_evidence_v2 import file_reference
            if file_reference(ROOT,ref['path'])!=ref:raise ValueError('source_changed')
        baseline_preflight(ROOT)
        print(json.dumps({'success':True,'questions':len(gold['questions']),'annotations':len(gold['annotations']),
                          'cases':len(cases),'artifact_sha256':digest_artifacts(outputs)}));return 0
    except (OSError,ValueError,KeyError,TypeError) as e:print(json.dumps({'success':False,'error':str(e)}));return 1


if __name__=='__main__':raise SystemExit(main())
