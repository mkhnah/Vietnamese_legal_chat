"""Import actual reviews and materialize five pending revision payloads. No evaluation."""
import argparse
import copy
import difflib
from .common import *

TARGETS = (2,8,20,22,23)


def facet(label, spans):
    return {'facet':label,'evidence_spans':copy.deepcopy(spans),'status':'AI_PROPOSED_NEEDS_REVIEW'}


def make_revisions(questions, report, contract):
    reviews = {r['question_id']:r for r in report['records']}
    out=[]
    for number in TARGETS:
        parent=questions[number-1]; review=reviews[parent['question_id']]
        if review['decision']!='NEEDS_CORRECTION' or not review['saved']:
            raise ContractError('target correction decision differs')
        q=copy.deepcopy(parent)
        q.pop('payload_digest')
        q['reference_answer_proposal']=review['correction_proposal']
        spans=q['canonical_evidence']
        if number==2:
            q['required_legal_facets']=[facet('Cuối mỗi học kỳ chính; sinh viên học theo tín chỉ',spans[:1]),
                facet('Tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký HOẶC tổng tín chỉ nợ đọng từ đầu khóa vượt quá 24; câu hỏi xét nhánh nợ đọng',spans[:1]),
                facet('Trường lựa chọn một số điều kiện cảnh báo; không suy ra áp dụng đồng nhất',spans[1:]),
                facet('Trường quy định giới hạn số lần hoặc mức cảnh báo, không vượt quá hai lần cảnh báo liên tiếp',spans[1:])]
        elif number==8:
            q['required_legal_facets']=[facet('Người lao động thỏa thuận với người sử dụng lao động khi giao kết hợp đồng lao động',spans[:1]),
                facet('Hưởng lương; bình đẳng thực hiện quyền và nghĩa vụ với người làm việc trọn thời gian',spans[1:]),
                facet('Bình đẳng cơ hội, không phân biệt đối xử, bảo đảm an toàn và vệ sinh lao động',spans[1:])]
        elif number==20:
            q['required_legal_facets']=[facet('Các bên thỏa thuận trả tiền thuê theo kỳ',spans),
                facet('Bên thuê không trả tiền trong ba kỳ liên tiếp; bên cho thuê có quyền đơn phương chấm dứt',spans),
                facet('Trừ trường hợp có thỏa thuận khác hoặc pháp luật có quy định khác',spans)]
        elif number==22:
            source=next(s for s in contract['sources'].values() if s['document_id']=='BLLD_45_2019_QH14' and str(s['article_number'])=='24')
            unit=next(u for u in contract['by_source'][source['source_id']] if u['type']=='CLAUSE' and u['clause_id'].endswith('::CLAUSE-3'))
            spans.append(copy.deepcopy(unit['span']));q['evidence_unit_ids'].append(unit['id'])
            q['required_legal_facets']=[facet('Hỏi công việc, chức danh và yêu cầu trình độ; không tự chọn ngưỡng thử việc',spans[:1]),
                facet('Hỏi loại và thời hạn hợp đồng: khoản 3 Điều 24 loại trừ thử việc đối với hợp đồng lao động dưới một tháng',spans[1:]),
                facet('Đặt câu hỏi làm rõ trực tiếp; chưa kết luận thời gian tối đa khi thiếu dữ kiện',spans)]
            q['dependency_closure']='SCOPED_ART24_3_RESOLVED_FOR_CONTRACT_DURATION; OTHER_DEPENDENCIES_UNKNOWN'
        elif number==23:
            q['required_legal_facets']=[facet('Hỏi lý do nghỉ; phân biệt điều động lực lượng vũ trang, điều động đại diện quốc gia, điều trị dài ngày và lý do cá nhân khác',spans[:1]),
                facet('Chỉ lý do cá nhân khác tại điểm d gắn tối thiểu một học kỳ và không thuộc xem xét buộc thôi học/kỷ luật',spans[:1]),
                facet('Ốm, thai sản hoặc tai nạn điều trị dài ngày cần chứng nhận của cơ sở khám chữa bệnh có thẩm quyền',spans[:1]),
                facet('Quy chế trường quy định điều kiện, thẩm quyền, thủ tục; chưa kết luận đủ điều kiện từ câu hỏi thiếu dữ kiện',spans)]
        q.update(parent_question_id=parent['question_id'],parent_payload_digest=parent['payload_digest'],
                 original_number=number,review_status='PENDING_HUMAN_REVIEW',reviewer_provenance=None,
                 human_correction_rationale=review['rationale'],original_review_record_digest=digest(review),
                 correction_proposal_verbatim=review['correction_proposal'],
                 sources=[{'source_id':sid,'source_hash':contract['sources'][sid]['source_hash'],'text':contract['sources'][sid]['text']}
                          for sid in dict.fromkeys(s['source_id'] for s in spans)],
                 source_families=sorted({contract['sources'][s['source_id']]['document_id'] for s in spans}),
                 original_question=parent['question'],original_answer=parent['reference_answer_proposal'],
                 before_after_diff='\n'.join(difflib.unified_diff(parent['reference_answer_proposal'].splitlines(),q['reference_answer_proposal'].splitlines(),fromfile='original answer',tofile='revision answer',lineterm='')))
        q['citation']='\n'.join(s['source_id'] for s in q['sources'])
        q['limitations']=parent['limitations']+['Revision is a new payload; no approval inherited from original review.','Facet annotations and dependency support require actual review.']
        # Stable identity depends on immutable parent and proposed content; payload digest binds display and metadata too.
        q['question_id']='DEV632-REV-'+digest([q['parent_question_id'],q['parent_payload_digest'],q['reference_answer_proposal'],spans,q['required_legal_facets']])[:24]
        q['revision_id']=q['question_id'];q['payload_digest']=digest(q)
        validate_revision(q,contract);out.append(q)
    return out


def isolation(revisions, contract):
    protected=read(ROOT/'data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')['protected_source_ids']
    inventory=read(ROOT/'docs/task73_remediation/v2/task630b_finalization/accepted_inventory.json')
    accepted={s for b in inventory['bindings'] for s in b['source_record_ids']}
    sources={s['source_id'] for q in revisions for s in q['canonical_evidence']}
    if sources & (set(protected)|accepted):raise ContractError('revision exposes protected/accepted SFT source')
    original={s['source_id'] for q in lines(CANDIDATES) for s in q['canonical_evidence']}
    return {'admitted_only':sources<=set(contract['sources']), 'protected_source_overlap':sorted(sources&set(protected)),
            'accepted_sft_source_overlap':sorted(sources&accepted),'new_to_original_development_sources':sorted(sources-original),
            'question22_dependency_source_already_in_original_question6':True,
            'families':sorted({contract['sources'][s]['document_id'] for s in sources}),
            'independence':'NOT_ESTABLISHED; document-family exposure remains; Q22 now shares Article24 with Q6',
            'dependency_closure':'Only explicit Article24(3) dependency resolved; full semantic closure UNKNOWN',
            'holdout_files_sha256':{str(p.relative_to(ROOT)):sha(p) for p in (ROOT/'data_pipeline/data/v2').rglob('*holdout*') if p.is_file()}}


def prepare(path):
    raw=Path(path).read_bytes(); value=strict_load(path);c=load_contract();questions=lines(CANDIDATES)
    report=import_value(value,questions,c)
    destination=DATA/'review_import'/sha(path)
    write_bytes(destination/'original_review.json',raw)
    if sha(path)!=sha(destination/'original_review.json'):raise ContractError('original copy changed')
    publish(destination/'validated_review.json',report)
    for proposal in report['revision_proposals']:
        publish(destination/(proposal['revision_id']+'.json'),proposal)
    revisions=make_revisions(questions,report,c)
    for q in revisions:publish(DATA/'revisions'/(q['revision_id']+'.json'),q)
    publish(DATA/'revisions/candidates.jsonl',revisions,jsonl=True)
    publish(DOCS/'revision_isolation.json',isolation(revisions,c))
    manifest={'version':'task632-review-import-1','original_path':str(path),'original_sha256':sha(path),
              'canonical_input_digest':digest(value),'dataset_digest':digest(questions),'counts':report['counts'],
              'raw_copy':str((destination/'original_review.json').relative_to(ROOT)),
              'validated_review':str((destination/'validated_review.json').relative_to(ROOT)),
              'reviewer_identity_values':sorted({r['reviewer'] for r in report['records']}),
              'reviewer_identity_note':'One trailing space preserved verbatim; identities not authenticated.',
              'timestamp_range':[min(r['review_timestamp'] for r in report['records']),max(r['review_timestamp'] for r in report['records'])],
              'provenance':'NOT_AUTHENTICATED_SELF_DECLARED; no fields filled by importer',
              'accepted_original_bindings':[{ 'question_id':q['question_id'],'payload_digest':q['payload_digest'],'review_record_digest':digest(r)} for q in questions for r in report['records'] if r['question_id']==q['question_id'] and r['decision']=='ACCEPT_AS_DEVELOPMENT'],
              'revisions':[{k:q[k] for k in ('revision_id','parent_question_id','parent_payload_digest','payload_digest','original_number')} for q in revisions],
              'artifact_preparation_only':True,'integrity_status':'BLOCKED_PREEXISTING_TODO_DRIFT; no freeze/evaluation',
              'is_gold':False,'training_export_eligible':False}
    publish(DOCS/'review_import_report.json',manifest)
    from .workspace import build
    build(revisions)
    return manifest

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('review_json',type=Path)
    a=p.parse_args();print(canonical(prepare(a.review_json)).decode())
