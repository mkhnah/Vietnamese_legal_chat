"""6.28B read-only analysis; opt-in fresh-only candidate packet, never gold approval.

Run from repository root: python3 -B docs/task73_remediation/v2/task628b/prepare_review.py
Use --write only for the first publication. Existing destinations are refused.
No dependencies, services, models, training, registry or legacy writes.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from data_pipeline.schemas.gold_annotation_v2 import (
    load_context, read_jsonl, read_json, content_sha, fingerprint, file_reference,
    span_matches, BASE as PREVIOUS, PROJECTION_NAMES, baseline_preflight, safe_relative,
)
from data_pipeline.utils.gold_benchmark_v2 import (
    comparison_inventory, check_leakage, shingles, similarity, normalized_question,
)

BASE = 'data_pipeline/data/v2/gold/task628b'
DOCS = 'docs/task73_remediation/v2/task628b'
VERSION = 'task628b-review-preparation-1'
DECISIONS = ['ACCEPT', 'REJECT', 'NEEDS_CORRECTION', 'INSUFFICIENT_SOURCE', 'NEEDS_EXPERT_REVIEW']
TARGETS = dict(zip(['ARTICLE_FULL','CLAUSE_SPECIFIC','POINT_SPECIFIC','MULTI_CLAUSE',
                    'CONDITIONS','EXCEPTIONS','RIGHTS_AND_OBLIGATIONS','PRACTICAL_APPLICATION'],
                   [20,20,15,20,20,15,20,20]))
PIN_A = '8d20572eb8a91f2d49fbe9c19653824e2d1e1e553f6260569e6cc77e0812baa6'


def body(value, jsonl=False):
    if isinstance(value, str): return value.encode('utf-8')
    if jsonl:
        return ''.join(json.dumps(r, ensure_ascii=False, sort_keys=True, allow_nan=False)+'\n' for r in value).encode()
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def fresh_write(relative, data):
    """Descriptor traversal prevents symlink ancestors; O_EXCL refuses overwrites."""
    safe_relative(relative)
    if not any(relative.startswith(p+'/') for p in (BASE,DOCS)): raise ValueError('outside_task628b')
    baseline_preflight(ROOT, [relative])
    parent = os.open(ROOT, os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        parts = relative.split('/')
        for part in parts[:-1]:
            try: os.mkdir(part, dir_fd=parent)
            except FileExistsError: pass
            child = os.open(part, os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW, dir_fd=parent)
            os.close(parent); parent = child
        fd = os.open(parts[-1], os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW, 0o644, dir_fd=parent)
        with os.fdopen(fd,'wb') as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
    finally: os.close(parent)


def source_span(text, quote):
    start = text.index(quote)
    return {'start':start,'end':start+len(quote),'unit':'unicode_codepoint','end_exclusive':True}


def group_propositions(c, annotations, props):
    """Explicit source-reading findings, not generic keyword semantic judgments."""
    grouped = defaultdict(list)
    for p in props: grouped[p['annotation_id']].append(p)
    reviews = []; bundles = []
    notes = {
      'AUDIT6-01': [
        'Giữ chủ thể giáo dục thường xuyên và mục đích tạo điều kiện cho mọi người; gộp ba hình thức học trong cùng context.',
        'Mảnh học liên tục thiếu chủ thể và quan hệ tạo điều kiện; liên kết với vừa làm vừa học và học suốt đời.',
        'Mảnh học tập suốt đời phải gắn với nhằm phát huy/phát triển phía sau; không chấm như quy tắc độc lập.',
        'Phát huy năng lực cá nhân thuộc nhóm mục đích phát triển; giữ từ nối nhằm.',
        'Hoàn thiện nhân cách là mục tiêu trong cùng nhóm phát triển; không bỏ sót khi gộp.',
        'Mở rộng hiểu biết thuộc nhóm phát triển, giữ cùng chủ thể và ngữ cảnh.',
        'Giữ đủ học vấn, chuyên môn, nghiệp vụ; không tách ba đối tượng thành ba quy tắc độc lập.',
        'Tìm việc làm phải gắn quan hệ để với nâng cao trình độ; gộp nhóm việc làm/thích nghi.',
        'Tự tạo việc làm khác tìm việc làm; giữ cả hai khi gộp.',
        'Thích nghi với đời sống xã hội không được bỏ khỏi nhóm mục đích để.',
        'Góp phần xây dựng xã hội học tập là mục tiêu chung cuối Điều; giữ quan hệ góp phần, không nâng thành nghĩa vụ.'],
      'AUDIT6-10': [
        'Quyền người lao động ở khoản 1 phải gắn thỏa thuận hai bên và không tính lãi; không phải quyền vô điều kiện.',
        'Điều kiện thỏa thuận đã có edge REQUIRES; cần duyệt hướng/ý nghĩa edge, không tách khỏi quyền khoản 1.',
        'Không bị tính lãi là đặc tính quyền khoản 1; tên LIMITATION có thể gây hiểu sai là hạn chế người lao động.',
        'Nghĩa vụ người sử dụng lao động khoản 2 phải gắn căn cứ nghỉ nghĩa vụ công dân, ngưỡng, trần và ngoại lệ.',
        'Tương ứng số ngày nghỉ thực hiện nghĩa vụ công dân là căn cứ tính và điều kiện; không đồng nhất với ngày nghỉ hằng năm.',
        'Sai nhãn đề xuất DEADLINE: từ 01 tuần trở lên là ngưỡng thời gian nghỉ, không phải hạn hoàn trả; đề xuất CONDITION.',
        'Trần tối đa 01 tháng tiền lương theo hợp đồng chỉ gắn khoản 2, không áp sang khoản 1/3.',
        'Hoàn trả là nghĩa vụ riêng của người lao động khoản 2; edge CONTEXT cần bổ sung liên kết nghĩa vụ phụ thuộc khoản 2, không tự thêm hạn hoàn trả.',
        'Ngoại lệ nhập ngũ phải giữ nguyên câu, gắn quy tắc khoản 2 (edge EXCEPTS hiện có); phạm vi ảnh hưởng khoản khác cần người duyệt, không suy rộng.',
        'Khi nghỉ hằng năm là điều kiện khoản 3; giữ edge REQUIRES đến quyền khoản 3.',
        'Quyền khoản 3 đã chứa mức ít nhất; giữ đủ điều kiện nghỉ hằng năm và hợp nhất mảnh AMOUNT chồng lấp.',
        'Mảnh AMOUNT nằm hoàn toàn trong quyền khoản 3; không đếm hai lần, hợp nhất hoặc đánh dấu facet không độc lập.'],
      'AUDIT6-15': [
        'Điều kiện mua bán quyền tài sản chi phối cả hai nghĩa vụ khoản 1; giữ hai edge REQUIRES.',
        'Nghĩa vụ bên bán gồm chuyển giấy tờ VÀ làm thủ tục; giữ điều kiện khoản 1, có thể tách hai hành động nhưng không bỏ một.',
        'Nghĩa vụ trả tiền của bên mua riêng với nghĩa vụ bên bán; giữ chủ thể và điều kiện khoản 1.',
        'Giữ đồng thời quyền đòi nợ VÀ cam kết bảo đảm của bên bán; điều kiện không chỉ là quyền đòi nợ.',
        'Trách nhiệm liên đới của bên bán chỉ khi đủ hai nhóm điều kiện khoản 2, không biến thành bảo đảm vô điều kiện.',
        'Đến hạn VÀ người mắc nợ không trả phải gắn trách nhiệm liên đới; không tự tạo hạn từ nguồn khác.',
        'Mảnh GENERAL_RULE khoản 3 thiếu nhánh hoặc đăng ký và điều kiện nếu pháp luật có quy định; giữ thành quy tắc thời điểm có hai nhánh.',
        'Đề xuất đổi PROCEDURE thành facet thời điểm thay thế (GENERAL_RULE trong enum hiện có); đây không chỉ là thủ tục đăng ký.',
        'Điều kiện nếu pháp luật có quy định cần gắn nhánh đăng ký, giữ hoặc và chuyển reviewer xác nhận phạm vi, không tự quyết luật ngoài snapshot.']}
    changes = {'AUDIT6-01':set(range(11)), 'AUDIT6-10':{5,10,11}, 'AUDIT6-15':{6,7,8}}
    bundle_ranges = {'AUDIT6-01':[(0,2),(3,6),(7,9),(10,10)],
                     'AUDIT6-10':[(0,2),(3,8),(9,11)], 'AUDIT6-15':[(0,2),(3,5),(6,8)]}
    for a in annotations[:3]:
        q = a['question_id']; pp = grouped[a['annotation_id']]
        assert len(pp)==len(notes[q])
        for i,p in enumerate(pp):
            src = c['sources'][p['source_record_id']]['full_content']
            assert span_matches(src,p['source_span'],p['text'])
            u = c['units'][p['evidence_id']]
            assert u['evidence_span']['start']<=p['source_span']['start']<p['source_span']['end']<=u['evidence_span']['end']
            peers = [r['proposition_id'] for r in pp if r!=p and
                     r['source_span']['start']<=p['source_span']['start'] and p['source_span']['end']<=r['source_span']['end']]
            reviews.append({'proposition_id':p['proposition_id'],'annotation_id':a['annotation_id'],
                'question_id':q,'original':p,'exact_source_match':True,
                'assessment':'AI_SOURCE_CHECKED','review_status':'AI_PROPOSED',
                'needs_structural_correction':i in changes[q], 'overlapping_container_propositions':peers,
                'proposed_action':'RESTRUCTURE' if i in changes[q] else 'RETAIN_WITH_CONTEXT_REVIEW',
                'rationale':notes[q][i], 'required_candidate':True,'human_decision':None,'approval_receipts':[]})
        for i,(lo,hi) in enumerate(bundle_ranges[q]):
            src=c['sources'][pp[lo]['source_record_id']]['full_content']
            start=pp[lo]['source_span']['start'];end=max(p['source_span']['end'] for p in pp[lo:hi+1])
            # Amount fragment overlaps its containing right; never cut the context at that fragment.
            quote=src[start:end]
            bundles.append({'bundle_id':q+'-CONTEXT-'+str(i+1),'question_id':q,
                'source_record_id':pp[lo]['source_record_id'],'text':quote,'source_span':source_span(src,quote),
                'proposition_ids':[p['proposition_id'] for p in pp[lo:hi+1]],
                'role':'PROPOSED_CONTEXT_BUNDLE_NOT_INDEPENDENT_RULE_COUNT','review_status':'AI_PROPOSED'})
    return reviews,bundles


def audit_annotations(c, annotations, bundles):
    findings = {
      'AUDIT6-01':'Toàn Điều không đánh số khoản. 11 fragments bao quát các cụm mục tiêu thấy trong snapshot nhưng thiếu quan hệ nhằm/để/góp phần; đề xuất 4 context bundles, không lấy 11 làm mẫu số gold độc lập.',
      'AUDIT6-10':'Cả khoản 1–3 cần thiết. Đã có thỏa thuận, không lãi, nghĩa vụ công dân, ngưỡng 01 tuần, trần 01 tháng, hoàn trả, ngoại lệ nhập ngũ, nghỉ hằng năm và mức ít nhất. Lỗi biểu diễn: nhãn DEADLINE, chồng lấp AMOUNT; cần giữ ngoại lệ với khoản 2 và không tự áp sang khoản khác.',
      'AUDIT6-15':'Cần khoản 1,2,3. Không thấy mất cụm điều kiện literal trong 9 fragments; lỗi biểu diễn: nhánh thời điểm bị tách thành PROCEDURE và CONTEXT chưa thể hiện rõ hoặc/nếu. Hai hành động bên bán và nghĩa vụ bên mua đều phải giữ.',
      'SCOPE-CLAUSE':'Câu hỏi chỉ rõ khoản 1 Điều 101; optional evidence hiện là đúng khoản nhưng required rỗng. Đề xuất đưa khoản 1 vào required sau review; gồm quyền + thỏa thuận + không lãi, không tự bắt toàn Điều.',
      'SCOPE-POINT':'Có point evidence nhưng câu hỏi không nêu rõ văn bản/Điều/khoản/điểm. Cần viết lại identity từ evidence hierarchy, giữ parent lead-in; chưa xác định denominator.',
      'SCOPE-CONDITIONS':'Thiếu tình huống/phạm vi; một optional clause không đủ suy ra tất cả điều kiện cần. Cần hỏi rõ trường hợp, không tự gán required.',
      'SCOPE-EXCEPTIONS':'Thiếu trường hợp áp dụng; không thể chỉ lấy ngoại lệ nhập ngũ làm mọi ngoại lệ. Cần xác nhận phạm vi khoản 2 và quy tắc bị điều chỉnh.',
      'SCOPE-RIGHTS':'Chưa xác định chủ thể; quyền NLĐ và nghĩa vụ NSDLĐ không được hoán đổi. Cần làm rõ chủ thể và khoản.',
      'SCOPE-PRACTICAL':'Không có dữ kiện vụ việc; chưa thể kết luận áp dụng. Cần các facts liên quan nghỉ/thỏa thuận/nghĩa vụ công dân/nhập ngũ/nghỉ năm, không tự điền facts.',
      'SCOPE-UNRESOLVED':'Không có source reference hoặc tình huống; INSUFFICIENT_SOURCE là lựa chọn đề xuất để người duyệt cân nhắc, không phải quyết định đã ký.'}
    result=[]
    for a in annotations:
        evidence=[c['units'][i] for i in a['required_evidence_ids']+a['optional_evidence_ids']]
        result.append({'annotation_id':a['annotation_id'],'question_id':a['question_id'],
            'question_text':a['question_text'],'question_types':a['question_types'],
            'source_records':[{'source_record_id':rid,'source_sha256':content_sha(c['sources'][rid]['full_content']),
                               'full_content':c['sources'][rid]['full_content']} for rid in a['source_record_ids']],
            'required_evidence_ids':a['required_evidence_ids'],'optional_evidence_ids':a['optional_evidence_ids'],
            'evidence_locations':[{'evidence_id':u['evidence_id'],'type':u['evidence_type'],
                                   'clause_id':u['clause_id'],'point_id':u['point_id'],
                                   'span':u['evidence_span'],'hierarchy':u['hierarchy_path']} for u in evidence],
            'required_proposition_candidates':a['required_propositions'],
            'dependency_relations_to_review':a['dependency_relations'],
            'proposed_context_bundles':[b['bundle_id'] for b in bundles if b['question_id']==a['question_id']],
            'findings':findings[a['question_id']], 'all_referenced_sources_read':True,
            'denominator_verified_by_human':False,'assessment':'AI_SOURCE_CHECKED' if evidence else 'AI_PROPOSED',
            'conclusion_proposal':'Chưa phê duyệt; đối chiếu các findings và từng case trong checklist.',
            'human_decision':None,'review_status':'NEEDS_REVIEW'})
    return result


def split_claim(text):
    """Bounded predicates; conditions remain in exact parent context, never standalone gold."""
    if re.match(r'^Điều\s+\d+\.',text): return 'Heading',[]
    if text.startswith('Kết luận sai'): return 'Conclusion',[(0,len(text))]
    if text.startswith('Claim không có nguồn'): return 'Unsupported assertion candidate',[(0,len(text))]
    anchors=[]
    # Split only independent predicates. Do not split 'nếu', 'hoặc', amounts or exceptions off a rule.
    for marker in [', bên mua phải trả tiền', ' và người lao động phải hoàn trả', '; các trường hợp khác']:
        if marker in text: anchors.append(text.index(marker))
    if 'Giáo dục thường xuyên nhằm' in text and '; góp phần' in text:
        anchors.append(text.index('; góp phần'))
    bounds=[0]+sorted(set(anchors))+[len(text)]
    spans=[(l,r) for l,r in zip(bounds,bounds[1:]) if text[l:r].strip()]
    return ('Compound claim' if len(spans)>1 else 'Legal factual claim'),spans


def claim_audit(c, claims, props, annotations):
    cases={r['case_id']:r for r in c['cases']};ann={r['annotation_id']:r for r in annotations}
    rows=[];atoms=[]
    for old in claims:
        case=cases[old['case_id']];answer=case['answer'];text=old['claim_text'];a=ann[old['annotation_id']]
        assert content_sha(answer)==old['answer_sha256'] and span_matches(answer,old['answer_span'],text)
        category,segments=split_claim(text)
        assertion=category not in {'Heading','Citation','Practical suggestion'}
        refs=[p for p in props if p['annotation_id']==old['annotation_id']]
        # A foreign answer has no supporting evidence in the asked scope; comparison refs are explicit.
        comparison=a['required_evidence_ids'] or a['optional_evidence_ids']
        matches=[p['proposition_id'] for p in refs if p['text'] in text]
        literal=any(text in c['sources'][rid]['full_content'] for rid in a['source_record_ids'])
        reason=('Heading/citation identity only; exclude from substantive coverage denominator.' if not assertion else
                'Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending.' if literal else
                'Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict.')
        needs=category in {'Heading','Compound claim','Conclusion','Unsupported assertion candidate'} or not literal
        rows.append({'claim_id':old['claim_id'],'case_id':old['case_id'],'question_id':old['question_id'],
            'original_text':text,'original_answer_span':old['answer_span'],'answer_sha256':old['answer_sha256'],
            'category':category,'needs_segmentation_or_scope_correction':needs,
            'source_literal_match':literal,'rationale':reason,'assessment':'AI_SOURCE_CHECKED',
            'human_decision':None,'classification':'UNKNOWN','review_status':'NEEDS_REVIEW'})
        for i,(left,right) in enumerate(segments):
            start=old['answer_span']['start']+left;end=old['answer_span']['start']+right
            atom_text=answer[start:end]
            linked=[p['proposition_id'] for p in refs if p['text'] in atom_text]
            atom={'atomic_claim_id':'ATOM-'+fingerprint([old['claim_id'],start,end])[:24],
                'parent_claim_id':old['claim_id'],'case_id':old['case_id'],'question_id':old['question_id'],
                'answer_sha256':content_sha(answer),'answer_span':{'start':start,'end':end,'unit':'unicode_codepoint','end_exclusive':True},
                'claim_text':atom_text,'context_answer_span':old['answer_span'],'context_text':text,
                'source_evidence_references':comparison,'evidence_role':'COMPARISON_SCOPE_NOT_APPROVED_SUPPORT',
                'proposed_proposition_references':linked or matches,
                'proposed_classification':'UNKNOWN','classification':'UNKNOWN','category':category,
                'proposal_assessment':'LITERAL_SOURCE_CANDIDATE' if literal else 'SEMANTIC_OR_SCOPE_REVIEW_REQUIRED',
                'rationale':reason+' Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.',
                'context_dependencies':[], 'review_status':'AI_PROPOSED','human_decision':None,'approval_receipts':[]}
            atoms.append(atom)
    # Clause2 exception and repayment must travel with the advance obligation in the same answer.
    for x in atoms:
        same=[y for y in atoms if y['case_id']==x['case_id'] and y['atomic_claim_id']!=x['atomic_claim_id']]
        if 'nhập ngũ' in x['claim_text'] or 'hoàn trả' in x['claim_text']:
            x['context_dependencies']=[y['atomic_claim_id'] for y in same if 'thực hiện nghĩa vụ công dân' in y['claim_text']]
    return rows,atoms


def legacy_audit(c):
    inventory,missing=comparison_inventory(c)
    sft=[r for r in inventory if r['split'] in {'train','validation'}]
    benchmark=[r for r in inventory if r['split']=='legacy_benchmark']
    sft_ids={rid for r in sft for rid in r['source_record_ids']}
    bench_ids={rid for r in benchmark for rid in r['source_record_ids']}
    overlap=sft_ids&bench_ids
    links=[]
    for rid in sorted(overlap):
        links.append({'source_record_id':rid,'document_number':c['sources'][rid]['law_id'],
            'benchmark_question_ids':[r['id'] for r in benchmark if rid in r['source_record_ids']],
            'train_sample_ids':[r['id'] for r in sft if r['split']=='train' and rid in r['source_record_ids']],
            'validation_sample_ids':[r['id'] for r in sft if r['split']=='validation' and rid in r['source_record_ids']]})
    sh=[(r,normalized_question(r['question']),shingles(r['question'])) for r in sft]
    duplicates=[]
    for b in benchmark:
        norm=normalized_question(b['question']);bs=shingles(b['question'])
        for r,n,ss in sh:
            score=similarity(bs,ss)
            if norm==n or score>=.8:
                duplicates.append({'benchmark_id':b['id'],'split':r['split'],'sample_id':r['id'],
                    'exact':norm==n,'word_3_shingle_jaccard':score})
    affected=[r for r in benchmark if set(r['source_record_ids'])&overlap]
    bytype=[]
    for kind in sorted({b['question_type'] for b in c['old_benchmark']}):
        qq=[b for b in c['old_benchmark'] if b['question_type']==kind];ids={b['id'] for b in qq}
        rr={rid for b in benchmark if b['id'] in ids for rid in b['source_record_ids']}&overlap
        bytype.append({'question_type':kind,'benchmark_questions_total':len(qq),
                      'affected_question_ids':[b['id'] for b in affected if b['id'] in ids],
                      'overlapping_source_records':len(rr),
                      'train_samples':sum(bool(set(r['source_record_ids'])&rr) for r in sft if r['split']=='train'),
                      'validation_samples':sum(bool(set(r['source_record_ids'])&rr) for r in sft if r['split']=='validation')})
    bydoc=[]
    for doc in sorted({c['sources'][r]['law_id'] for r in overlap}):
        ll=[r for r in links if r['document_number']==doc]
        bydoc.append({'document_number':doc,'source_records':len(ll),
                      'benchmark_questions':len({i for r in ll for i in r['benchmark_question_ids']}),
                      'train_samples':len({i for r in ll for i in r['train_sample_ids']}),
                      'validation_samples':len({i for r in ll for i in r['validation_sample_ids']})})
    fp=defaultdict(set);fp_mismatch=[]
    for split,key in [('train','train'),('validation','val')]:
        for i,r in enumerate(c[key]):
            rid=r['metadata'].get('source_record_id');sha=r['metadata'].get('source_content_sha256')
            if rid in c['sources']:
                actual=content_sha(c['sources'][rid]['full_content'])
                fp[actual].add((split,r['metadata'].get('sample_id',str(i+1)),rid))
                if sha!=actual:fp_mismatch.append({'split':split,'row':i+1,'source_record_id':rid,'declared':sha,'actual':actual})
    fingerprint_matches=[]
    for b in benchmark:
        for rid in b['source_record_ids']:
            if rid not in c['sources']:continue
            sha=content_sha(c['sources'][rid]['full_content'])
            if sha in fp:
                fingerprint_matches.append({'benchmark_id':b['id'],'source_record_id':rid,'source_sha256':sha,
                    'matched_sft_samples':[{'split':s,'sample_id':i,'source_record_id':r} for s,i,r in sorted(fp[sha])]})
    return {'version':VERSION,'overlapping_source_records':len(overlap),'source_links':links,
        'affected_benchmark_questions':len(affected),'affected_benchmark_question_ids':[b['id'] for b in affected],
        'related_train_samples':sum(bool(set(r['source_record_ids'])&overlap) for r in sft if r['split']=='train'),
        'related_validation_samples':sum(bool(set(r['source_record_ids'])&overlap) for r in sft if r['split']=='validation'),
        'benchmark_questions_total':len(benchmark),'seen_source_questions':[b['id'] for b in affected],
        'unseen_source_questions':[b['id'] for b in benchmark if b['source_record_ids'] and not set(b['source_record_ids'])&sft_ids],
        'mixed_seen_unseen_questions':[b['id'] for b in benchmark if set(b['source_record_ids'])&sft_ids and set(b['source_record_ids'])-sft_ids],
        'negative_no_source_questions':[b['id'] for b in benchmark if not b['source_record_ids']],
        'by_document':bydoc,'by_question_type':bytype,'question_duplicate_pairs':duplicates,
        'exact_question_pairs':sum(d['exact'] for d in duplicates),'near_question_pairs':sum(not d['exact'] for d in duplicates),
        'question_similarity_method':'NFC/casefold word 3-shingles Jaccard >=0.80; near is a review candidate, not semantic proof',
        'source_fingerprint_matches':fingerprint_matches,'source_fingerprint_mismatches':fp_mismatch,
        'unresolved_lineage':missing,'fingerprint_scope':'full source record bytes UTF-8, not benchmark answer or supporting quote identity',
        'limitations':['No inference of Adapter memorization from provision exposure.','Near-question check is lexical, not exhaustive semantic paraphrase detection.',
                       'Source fingerprints recomputed via exact source lineage; negative unanswerable questions legitimately have no source.']}


def content_inventory(c):
    """Cross-document exact unit matches and near FULL source-record matches.

    Near-unit semantic/paraphrase alias detection is not exhaustive. It remains
    an explicit release blocker, rather than a false unseen-source certificate.
    """
    rows=[];pairs=[];exact=defaultdict(list)
    for rid,r in sorted(c['sources'].items()):
        rows.append({'source_record_id':rid,'unit_id':rid,'text':r['full_content']})
    for u in c['units'].values():
        if u['evidence_type'] in {'CLAUSE','POINT','SUPPLEMENT'}:
            rows.append({'source_record_id':u['source_record_id'],'unit_id':u['evidence_id'],'text':u['evidence_text']})
    seen=set()
    def add(left,right,eq,jac,containment,scope):
        key=tuple(sorted([left['unit_id'],right['unit_id']]))
        if key in seen:return
        seen.add(key)
        pairs.append({'left_source_id':left['source_record_id'],'right_source_id':right['source_record_id'],
            'left_unit_id':left['unit_id'],'right_unit_id':right['unit_id'],'exact_normalized':eq,
            'word_5_shingle_jaccard':jac,'shorter_shingle_containment':containment,
            'comparison_scope':scope,'status':'DUPLICATE_CONTENT_CANDIDATE_NOT_LEGAL_EQUIVALENCE'})
    for row in rows:
        norm=normalized_question(row['text'])
        for other in exact[norm]:
            if c['sources'][row['source_record_id']]['law_id']!=c['sources'][other['source_record_id']]['law_id']:
                add(other,row,True,1.0,1.0,'EXACT_SOURCE_OR_CLAUSE_POINT_SUPPLEMENT')
        exact[norm].append(row)
    records=rows[:len(c['sources'])];sets=[]
    for row in records:
        w=normalized_question(row['text']).split()
        sets.append({tuple(w[k:k+5]) for k in range(max(0,len(w)-4))})
    for i,row in enumerate(records):
        for j in range(i):
            other=records[j]
            if c['sources'][row['source_record_id']]['law_id']==c['sources'][other['source_record_id']]['law_id']:continue
            small=min(len(sets[i]),len(sets[j]))
            if small<20:continue
            inter=len(sets[i]&sets[j]);containment=inter/small
            jac=inter/(len(sets[i])+len(sets[j])-inter)
            if inter>=20 and (jac>=.8 or containment>=.9):
                add(other,row,False,jac,containment,'NEAR_FULL_SOURCE_RECORD_ONLY')
    return rows,sorted(pairs,key=lambda p:(p['left_unit_id'],p['right_unit_id']))


def reservation(c, prior_drafts, content_pairs):
    inv,missing=comparison_inventory(c)
    exposed={rid for row in inv for rid in row['source_record_ids']}
    previous={rid for row in prior_drafts for rid in row['source_record_ids']}
    occupied=exposed|previous
    # Transitive content-alias closure keeps near versions of seen provisions out of unseen holdout.
    adjacency=defaultdict(set)
    for p in content_pairs:
        a,b=p['left_source_id'],p['right_source_id'];adjacency[a].add(b);adjacency[b].add(a)
    closed=set(occupied);pending=list(occupied)
    while pending:
        rid=pending.pop()
        for peer in adjacency[rid]-closed: closed.add(peer);pending.append(peer)
    projections={r['source_record_id']:r for r in c['projections']['approved-only'][PROJECTION_NAMES['approved-only']]}
    allrows=[];relationships=[];references=[]
    for doc in c['metadata']['documents']:
        rel=doc['legacy_metadata'].get('version_relationships',[])
        if rel:relationships.append({'catalog_id':doc['catalog_id'],'evidence_path':'data_pipeline/data/law_metadata.json',
                                     'relationships':rel,'status':'SNAPSHOT_RELATIONSHIP_REVIEW_REQUIRED'})
    for rid,r in sorted(c['sources'].items()):
        # Detection inventory only: article references can point to a different named law.
        refs=[{'literal':m.group(),'span':{'start':m.start(),'end':m.end()}} for m in re.finditer(r'(?i)(?:khoản\s+\d+\s+)?Điều\s+\d+[a-zđ]?',r['full_content'])
              if m.start()>len(r['full_content'].split('\n')[0])]
        if refs:references.append({'source_record_id':rid,'references':refs,'resolution':'NEEDS_REVIEW_NOT_ASSUMED_SAME_DOCUMENT'})
        reasons=[]
        if rid not in projections:reasons.append('IDENTITY_NOT_APPROVED')
        if rid in exposed:reasons.append('EXPOSED_LEGACY_SFT_BENCHMARK_OR_REGRESSION')
        if rid in previous:reasons.append('PRIOR_628A_DRAFT_RESERVED_SEPARATELY')
        if rid in closed-occupied:reasons.append('CONTENT_ALIAS_OF_EXPOSED_OR_PRIOR_DRAFT')
        allrows.append({'source_record_id':rid,'document_number':r['law_id'],'domain':r['domain'],
            'source_sha256':content_sha(r['full_content']),'status':'EXCLUDED' if reasons else 'RESERVED_RESEARCH_HOLDOUT',
            'exclusion_reasons':reasons,'article_number':r.get('article_number'),
            'clause_count':len(r.get('clauses',[])),'is_annex':r.get('is_annex',False),'record_type':r['record_type'],
            'cross_reference_review_pending':bool(refs),
            'future_sft_excluded':not reasons or rid in previous})
    result={'version':VERSION,'reservation_stage':'BEFORE_PILOT_CREATION',
        'inventories':{split:sorted({rid for row in inv if row['split']==split for rid in row['source_record_ids']})
                       for split in ['train','validation','legacy_benchmark','task628_regression']},
        'previous_628a_draft_source_ids':sorted(previous),'source_inventory':allrows,
        'reserved_source_ids':[r['source_record_id'] for r in allrows if r['status']=='RESERVED_RESEARCH_HOLDOUT'],
        'content_alias_closure_additional_sources':sorted(closed-occupied),
        'cross_document_content_pairs':content_pairs,'content_matching_method':'Full source record near: word 5-shingles, >=20 shared, Jaccard>=0.80 or containment>=0.90. Source/clause/point/supplement exact normalized matches including short text. Near-unit aliases and semantic paraphrases require further review.',
        'local_document_relationships':relationships,'cross_reference_inventory':references,
        'unresolved_lineage':missing,'independent_unseen_semantics_certified':False,
        'policy':{'future_sft_exclude_reserved_and_alias_closure':True,
                  'excluded_derivatives':['ARTICLE','CLAUSE','POINT','SUPPLEMENT','PARAPHRASED_QUESTION','SYNTHETIC_QA','DERIVED_SUMMARY'],
                  'rag_corpus_may_retain_sources':True,'rag_index_modified':False,
                  'multi_source_requires_all_ids':True,
                  'before_release':'Resolve local amendment/cross-reference dependencies and expand reservation to all sources needed by each question; block unresolved questions. No semantic unseen certification from lexical checks.'}}
    return result


def pilot(c, holdout, prior_drafts):
    """One draft per type, selected on literal structural availability and balanced domains."""
    reserved=set(holdout['reserved_source_ids']);projections={r['source_record_id']:r for r in c['projections']['approved-only'][PROJECTION_NAMES['approved-only']]}
    byrid=defaultdict(list)
    for u in c['units'].values():byrid[u['source_record_id']].append(u)
    inv,missing=comparison_inventory(c)
    inv += [{'split':'task628a_drafts','id':r['benchmark_id'],'question':r['question_text'],
             'source_record_ids':r['source_record_ids']} for r in prior_drafts]
    candidates=[];shortages=[];used=set();domains=Counter();docs=Counter()
    # Select rarest scope first. Reserve all IDs in holdout before this function runs.
    order=['POINT_SPECIFIC','EXCEPTIONS','CONDITIONS','PRACTICAL_APPLICATION','RIGHTS_AND_OBLIGATIONS','MULTI_CLAUSE','CLAUSE_SPECIFIC','ARTICLE_FULL']
    for kind in order:
        pool=[]
        for rid in sorted(reserved-used):
            r=projections[rid];text=r['full_content'];units=byrid[rid]
            if r['source_record_snapshot']['record_type']!='article' or len(text)>8000:continue
            clauses=sorted([u for u in units if u['evidence_type']=='CLAUSE'],key=lambda u:u['evidence_span']['start'])
            points=sorted([u for u in units if u['evidence_type']=='POINT'],key=lambda u:u['evidence_span']['start'])
            full=[u for u in units if u['evidence_type']=='ARTICLE']
            if not full:continue
            eligible={'POINT_SPECIFIC':bool(points),'EXCEPTIONS':bool(re.search(r'\btrừ (?:trường hợp|khi)|ngoại trừ',text,re.I)),
                      'CONDITIONS':bool(re.search(r'\b(nếu|khi|trường hợp)\b',text,re.I)),
                      'PRACTICAL_APPLICATION':bool(re.search(r'\b(nếu|khi|trường hợp)\b',text,re.I)) and 'phải' in text,
                      'RIGHTS_AND_OBLIGATIONS':bool(re.search(r'\b(có quyền|nghĩa vụ|phải)\b',text,re.I)),
                      'MULTI_CLAUSE':len(clauses)>=2,'CLAUSE_SPECIFIC':bool(clauses),'ARTICLE_FULL':True}[kind]
            if not eligible:continue
            chosen=[points[0]] if kind=='POINT_SPECIFIC' else [clauses[0]] if kind=='CLAUSE_SPECIFIC' else clauses if kind=='MULTI_CLAUSE' else full
            # Always include parent context for a point, not just the isolated point text.
            required=list(chosen)
            if kind=='POINT_SPECIFIC':
                parent=c['units'].get(chosen[0]['parent_evidence_id'])
                if parent:required.append(parent)
            label=f"Điều {r['article_number']} ({r['source_record_snapshot'].get('article_title') or 'không có tiêu đề riêng'}) của {r['official_title']}"
            location=' / '.join(chosen[0]['hierarchy_path'][1:])
            prompts={
              'ARTICLE_FULL':f'Theo snapshot, {label} quy định những nội dung nào? Trình bày đủ các nhóm quy định và điều kiện đi kèm.',
              'CLAUSE_SPECIFIC':f'Theo snapshot {r["document_number"]}, hãy trình bày đúng phạm vi {location}; phân biệt với các khoản khác trong cùng Điều.',
              'POINT_SPECIFIC':f'Theo snapshot {r["document_number"]}, {location} quy định nội dung gì? Giữ phần dẫn của khoản cha và các giới hạn liên quan.',
              'MULTI_CLAUSE':f'Đối chiếu các khoản trong {label} theo snapshot: các khoản bổ sung hoặc giới hạn nhau thế nào? Không chỉ trích một khoản.',
              'CONDITIONS':f'Trong {label} theo snapshot, những trường hợp và điều kiện nào làm phát sinh quy tắc? Gắn từng điều kiện với đúng chủ thể và hệ quả.',
              'EXCEPTIONS':f'Theo snapshot {label}, ngoại lệ có từ ngữ “trừ” điều chỉnh quy tắc nào? Trình bày cả quy tắc và phạm vi ngoại lệ, không suy rộng.',
              'RIGHTS_AND_OBLIGATIONS':f'Trong {label} theo snapshot, ai là chủ thể của từng quyền hoặc nghĩa vụ? Nêu đủ hành động cùng điều kiện/giới hạn kèm theo.',
              'PRACTICAL_APPLICATION':f'Một người muốn thực hiện đúng quy tắc tại {label}, nhưng chưa cung cấp dữ kiện cá nhân. Theo snapshot, cần kiểm tra những dữ kiện và điều kiện nào trước khi áp dụng? Chỉ rõ điều chưa thể kết luận.'}
            item={'benchmark_id':'PILOT628B-'+kind,'question_text':prompts[kind],'primary_question_type':kind,
                'secondary_question_types':[],'source_record_ids':[rid],
                'source_fingerprints':{rid:r['content_fingerprint']},'required_evidence_candidates':[u['evidence_id'] for u in required],
                'proposed_propositions':[{'candidate_id':'PILOT-PROP-'+fingerprint([kind,u['evidence_id']])[:20],
                    'text':u['evidence_text'],'source_record_id':rid,'evidence_id':u['evidence_id'],
                    'source_span':u['evidence_span'],'status':'AI_PROPOSED_CONTEXT_REQUIRING_ATOMIC_REVIEW'} for u in chosen],
                'answer':None,'difficulty':'HARD' if kind in {'EXCEPTIONS','MULTI_CLAUSE','PRACTICAL_APPLICATION'} else 'MEDIUM',
                'difficulty_basis':'Proposed by evidence scope and dependency burden, not measured model performance',
                'source_exposure_status':'UNSEEN_BY_DECLARED_IDS_AND_LEXICAL_ALIAS_CHECKS_ONLY',
                'review_status':'DRAFT','leakage_status':'LEXICAL_AND_ID_CHECK_PENDING',
                'current_law_certification':False,'approval_receipts':[],
                'strata':{'domain':r['collection_domain'],'document':r['catalog_id'],'clause_count':len(clauses),
                          'point_count':len(points),'is_annex':r['source_record_snapshot']['is_annex'],
                          'source_count':1,'complexity':'MULTI_UNIT' if len(clauses)+len(points)>1 else 'SINGLE_UNIT'},
                'dependency_review':'Full article supplied for review; cross-references and temporal relationships not certified resolved'}
            pool.append((domains[r['collection_domain']],docs[r['catalog_id']],len(text),rid,item))
        chosen=None
        for option in sorted(pool,key=lambda row:row[:-1]):
            item=option[-1]
            if check_leakage(candidates+[item],inv,missing)['leakage_clear']:
                chosen=item;break
        if chosen is None:shortages.append({'primary_question_type':kind,'reason':'No isolated structural candidate found; no fabricated replacement'});continue
        item=chosen;candidates.append(item);rid=item['source_record_ids'][0];used.add(rid)
        domains[item['strata']['domain']]+=1;docs[item['strata']['document']]+=1
    leakage=check_leakage(candidates,inv,missing)
    for item in candidates:item['leakage_status']='ID_AND_LEXICAL_CHECKS_CLEAR_SEMANTIC_DEPENDENCIES_PENDING' if leakage['leakage_clear'] else 'BLOCKED'
    leakage.update({'semantic_independence_verified':False,'current_law_certified':False,
                    'content_alias_check':'All pilot source IDs within precomputed content-closure-filtered reservation',
                    'distribution':dict(Counter(x['primary_question_type'] for x in candidates)),
                    'shortages':shortages,'release_status':'DRAFT_REQUIRES_SCOPE_AND_DEPENDENCY_REVIEW'})
    return sorted(candidates,key=lambda r:list(TARGETS).index(r['primary_question_type'])),leakage


def build():
    if file_reference(ROOT,PREVIOUS+'/annotation_manifest.json')['sha256']!=PIN_A: raise ValueError('untrusted_628a_manifest')
    c=load_context()
    a=read_jsonl(ROOT,PREVIOUS+'/annotation_candidates.jsonl');p=read_jsonl(ROOT,PREVIOUS+'/proposition_candidates.jsonl')
    cl=read_jsonl(ROOT,PREVIOUS+'/claim_review_candidates.jsonl');co=read_jsonl(ROOT,PREVIOUS+'/conclusion_review_candidates.jsonl')
    olddraft=read_jsonl(ROOT,PREVIOUS+'/benchmark_candidates.jsonl')
    assert [len(a),len(p),len(cl),len(co)]==[10,32,54,21]
    pr,bundles=group_propositions(c,a,p);ar=audit_annotations(c,a,bundles);cr,atoms=claim_audit(c,cl,p,a)
    legacy=legacy_audit(c)
    _,pairs=content_inventory(c)
    holdout=reservation(c,olddraft,pairs)  # Reservation completed before any pilot question is created.
    candidates,pl=pilot(c,holdout,olddraft)
    cases={r['case_id']:r for r in c['cases']}
    conclusions=[]
    for old in co:
        case=cases[old['case_id']];ann=next(x for x in a if x['annotation_id']==old['annotation_id'])
        missing=[r['proposition_id'] for r in p if r['annotation_id']==ann['annotation_id'] and r['text'] not in case['answer']]
        conclusions.append({'conclusion_id':old['conclusion_id'],'case_id':old['case_id'],
            'question_id':case['question_id'],'answer_sha256':old['answer_sha256'],
            'classification':'UNKNOWN','semantic_coverage':None,'review_status':'NEEDS_REVIEW','human_decision':None,
            'literal_fragments_absent_not_semantic_missing_verdict':missing,
            'checklist':[{'facet':facet,'human_decision':None,'rationale':None} for facet in old['facets']],
            'proposal':'SOURCE_COMPLETE_CANDIDATE_REVIEW_CONCLUSION' if case['answer'] in [c['sources'][r]['full_content'] for r in ann['source_record_ids']] else
                       'INSUFFICIENT_INPUT' if not case['answer'] else 'REVIEW_OMISSIONS_AND_INCONSISTENCIES',
            'training_eligible':False,'approval_receipts':[]})
    design={'version':VERSION,'target_total':150,'primary_types_mutually_exclusive':True,'target_by_primary_type':TARGETS,
        'secondary_tags_nonexclusive':True,'status':'RESEARCH_PLANNING_TARGET_NOT_OPTIMALITY_CLAIM',
        'adjustment_policy':'Reallocate only after measuring clean source availability, annotation capacity and model error strata; do not fill quotas with duplicates.',
        'stratify':['collection_domain','document','article_complexity','clause_count','point_count','annex_or_supplement',
                    'single_or_multi_source','conditions','exceptions','difficulty'],
        'pilot_count':len(candidates),'pilot_distribution':pl['distribution'],
        'pilot_strata':{k:dict(Counter(str(x['strata'][k]) for x in candidates)) for k in ['domain','document','is_annex','source_count','complexity']},
        'remaining_strata':'Pilot is a scope survey, not all 150 or exhaustive coverage. Multi-source and supplement questions require separate source/dependency review; no quota forced.',
        'future_multi_source_contract':'List and reserve ALL source IDs, exact evidence spans and source hashes; if reference resolution adds any seen-source record, relabel seen-source or exclude from independent holdout.',
        'release_requirements':['real independent question/scope/claims/conclusion review','adjudication and version freeze',
                                'content-alias and dependency closure','no SFT holdout derivatives','independent benchmark approval before training'],
        'answer_source':'Never Adapter v1; answers remain null until scope and evidence review.'}
    policy={'AI_SOURCE_CHECKED':{'existing_status':'SOURCE_CHECKED','approval':False},
        'RESEARCHER_REVIEWED':{'existing_status':'NEEDS_REVIEW','approval':False,'note':'External descriptive role/provenance only; no promotion to HUMAN_REVIEWED on self-review.'},
        'INDEPENDENT_HUMAN_REVIEWED':{'existing_status':'HUMAN_REVIEWED','approval':'ONLY_AFTER_EXISTING_AUTHENTICATED_WORKFLOW','note':'Actual independent identity, scope and valid signed receipts required.'},
        'EXPERT_APPROVED':{'existing_status':'EXPERT_APPROVED','approval':'ONLY_AFTER_EXISTING_AUTHENTICATED_WORKFLOW','note':'Real expertise evidence and distinct authorized expert after human review.'},
        'research_grade_future_proposal':'Separate snapshot-only research release could be considered by user in a later task. Not implemented, not export-authorized.',
        'decisions':'Blank checklist choices are not signatures or receipts. Import decisions only through existing authenticated workflow; ACCEPT alone does not open gate.'}
    audit={'version':VERSION,'annotations':ar,'context_bundles':bundles,'claim_segmentation_audit':cr,
           'conclusion_audit':conclusions,'reviewer_policy_mapping':policy,
           'counts':{'annotations':len(ar),'propositions':len(pr),'claims':len(cr),'conclusions':len(conclusions),
                     'propositions_needing_structural_correction':sum(r['needs_structural_correction'] for r in pr),
                     'claims_needing_segmentation_or_scope_correction':sum(r['needs_segmentation_or_scope_correction'] for r in cr),
                     'atomic_claim_candidates':len(atoms)},
           'human_review':'PENDING','expert_review':'PENDING','current_law_certified':False}
    ready={'version':VERSION,'preparation':'PASS' if len(candidates)==8 and pl['leakage_clear'] else 'PARTIAL',
           'gold_content_audit':'COMPLETE','research_review_packet':'READY','counts':audit['counts'],
           'human_review':'PENDING','expert_review':'PENDING','gold_data_ready':False,'training_export_allowed':False,
           'ready_for_sft_generator_v2':False,'holdout_reservation':'READY_FOR_RESEARCH_PLANNING_NOT_SEMANTIC_RELEASE',
           'pilot_benchmark':'DRAFT','independent_benchmark_approved':False,
           'pending':['Actual reviewer decisions and authentic receipts','Complete denominator and atomic claims review',
                      'Cross-reference/amendment closure for release','Independent benchmark gold approval',
                      'Current law not independently certified; external Adapter/checkpoint/tokenizer unverified']}
    outputs={BASE+'/gold_content_audit.json':body(audit),BASE+'/proposition_review_candidates.jsonl':body(pr,True),
        BASE+'/atomic_claim_candidates.jsonl':body(atoms,True),BASE+'/legacy_benchmark_leakage_audit.json':body(legacy),
        BASE+'/benchmark_v2_design.json':body(design),BASE+'/holdout_source_reservation.json':body(holdout),
        BASE+'/pilot_benchmark_candidates.jsonl':body(candidates,True),BASE+'/pilot_leakage_report.json':body(pl),
        BASE+'/review_readiness_report.json':body(ready)}
    outputs[DOCS+'/research_review_packet.md']=body(packet(c,a,pr,ar,atoms,conclusions,bundles,policy))
    outputs[DOCS+'/research_review_checklist.md']=body(checklist(ar,pr,cr,conclusions,candidates))
    outputs[DOCS+'/legacy_benchmark_leakage_report.md']=body(legacy_report(legacy))
    outputs[DOCS+'/task628b_report.md']=body(report(audit,legacy,holdout,design,pl,ready))
    refs={r['path']:r for r in c['input_references']}
    for directory in [ROOT/PREVIOUS,ROOT/'docs/task73_remediation/v2/task628a']:
        for path in directory.iterdir():
            if path.is_file():refs[str(path.relative_to(ROOT))]=file_reference(ROOT,str(path.relative_to(ROOT)))
    for path in [Path(__file__).relative_to(ROOT)]: refs[str(path)]=file_reference(ROOT,str(path))
    manifest={'version':VERSION,'task628a_manifest_pin':PIN_A,'input_references':[refs[p] for p in sorted(refs)],
              'artifact_sha256':{p:hashlib.sha256(b).hexdigest() for p,b in sorted(outputs.items())},
              'review_policy':'No human/expert decisions synthesized; production 6.28A gates unchanged',
              'fresh_only':True,'reservation_sha256_before_pilot':hashlib.sha256(outputs[BASE+'/holdout_source_reservation.json']).hexdigest()}
    outputs[BASE+'/task628b_manifest.json']=body(manifest)
    return outputs


def packet(c, annotations, props, audits, atoms, conclusions, bundles, policy):
    lines=['# Task 6.28B — Bộ tài liệu kiểm duyệt nội dung',
        '\nPhạm vi: snapshot local, ngày 24/11/2026. Toàn bộ nhận xét dưới đây do AI đề xuất; chưa có human/expert approval. Không chứng nhận hiệu lực hiện hành.',
        '\nĐọc từng nguồn nguyên văn, rồi kiểm proposition, dependency và từng answer. Điền quyết định trong [checklist](research_review_checklist.md); không dùng tên file hay nút ACCEPT làm bằng chứng ký duyệt.',
        '\nLựa chọn: '+', '.join(DECISIONS)+'. Các ô quyết định, reviewer và lý do được để trống.',
        '\n## Reviewer policy\n\n```json\n'+json.dumps(policy,ensure_ascii=False,indent=2)+'\n```']
    for a,review in zip(annotations,audits):
        lines += ['\n## '+a['question_id'], '\n'+a['question_text'],'\n**Phạm vi đề xuất:** '+', '.join(a['question_types']),
                  '\n**Nhận xét:** '+review['findings']]
        for rid in a['source_record_ids']:
            r=c['sources'][rid];doc=next(d for d in c['metadata']['documents'] if d['document_number']==r['law_id'])
            lines += ['\n### Nguồn: '+doc['official_title'], '\nSource ID: `'+rid+'`; SHA-256: `'+content_sha(r['full_content'])+'`.',
                      '\nĐiều: '+str(r.get('article_number'))+'; source location: `'+json.dumps(c['locations'].get(rid),ensure_ascii=False)+'`.',
                      '\n```text\n'+r['full_content']+'\n```']
        lines += ['\n### Required/optional evidence\n\n```json\n'+json.dumps(review['evidence_locations'],ensure_ascii=False,indent=2)+'\n```',
                  '\nRequired: '+', '.join(a['required_evidence_ids'])+'\n\nOptional: '+', '.join(a['optional_evidence_ids'])]
        lines += ['\n### Proposition, điều kiện, ngoại lệ và dependencies']
        pp=[p for p in props if p['annotation_id']==a['annotation_id']]
        if not pp:lines.append('\nChưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.')
        for p in pp:
            lines += ['\n- `'+p['proposition_id']+'` — '+p['original']['text']+'\n  '+p['rationale']+
                      '\n  Source span: '+str(p['original']['source_span'])+'; sửa cấu trúc đề xuất: '+str(p['needs_structural_correction'])+'.']
        lines += ['\nDependencies hiện có (đề xuất, chưa duyệt):\n\n```json\n'+json.dumps(a['dependency_relations'],ensure_ascii=False,indent=2)+'\n```',
                  '\nContext bundles cần duyệt (không phải số quy tắc độc lập):']
        for b in bundles:
            if b['question_id']==a['question_id']:lines+=['\n`'+b['bundle_id']+'`\n\n```text\n'+b['text']+'\n```']
        lines += ['\n### Answer claims và kết luận từng case']
        for conclusion in conclusions:
            if conclusion['question_id']!=a['question_id']:continue
            case=next(r for r in c['cases'] if r['case_id']==conclusion['case_id'])
            lines += ['\n#### '+case['case_id'],'\nAnswer SHA-256: `'+conclusion['answer_sha256']+'`.',
                      '\n```text\n'+(case['answer'] or '[Không có answer input]')+'\n```',
                      '\nKết luận đề xuất: '+conclusion['proposal']+'. Classification vẫn UNKNOWN.',
                      '\nCác fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): '+', '.join(conclusion['literal_fragments_absent_not_semantic_missing_verdict'])]
            for atom in atoms:
                if atom['case_id']==case['case_id']:
                    lines += ['\n- `'+atom['atomic_claim_id']+'` '+str(atom['answer_span'])+': '+atom['claim_text']+
                        '\n  '+atom['rationale']+'\n  Proposition refs: '+', '.join(atom['proposed_proposition_references'])+
                        '\n  Evidence comparison refs: '+', '.join(atom['source_evidence_references'])+
                        '\n  Dependency claims: '+', '.join(atom['context_dependencies'])]
        lines += ['\n### Quyết định cần người duyệt',
                  '\n1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.\n2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.\n3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.\n4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.',
                  '\n**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________']
    return '\n'.join(lines)+'\n'


def checklist(annotations, props, claims, conclusions, pilots):
    lines=['# Checklist kiểm duyệt — để trống quyết định',
        '\nCác lựa chọn: '+', '.join(DECISIONS)+'. Ghi reviewer thật, phạm vi snapshot, ngày và lý do; chuyển qua workflow xác thực hiện có sau đó. Không có quyết định nào đã được điền.',
        '\n| Loại | ID | Điểm cần kiểm | Quyết định | Reviewer / Ngày | Lý do |',
        '|---|---|---|---|---|---|']
    for kind,rows,idkey in [('ANNOTATION',annotations,'annotation_id'),('PROPOSITION',props,'proposition_id'),
                           ('CLAIM',claims,'claim_id'),('CONCLUSION',conclusions,'conclusion_id'),('PILOT',pilots,'benchmark_id')]:
        for r in rows:
            note=r.get('findings',r.get('rationale',r.get('proposal','Scope/evidence/dependency và leakage trước release')))
            lines.append('| '+kind+' | '+r[idkey]+' | '+note.replace('|','/').replace('\n',' ')+' | | | |')
            if kind=='CONCLUSION':
                for facet in r['checklist']:lines.append('| CONCLUSION_FACET | '+r[idkey]+' / '+facet['facet']+' | Xác nhận bằng source và claims đã duyệt | | | |')
    return '\n'.join(lines)+'\n'


def legacy_report(r):
    lines=['# Legacy benchmark leakage — read-only audit',
        '\nSource overlap không phải bằng chứng Adapter memorization. Seen-source vẫn có thể dùng đánh giá trong phạm vi đã công bố; không gọi đó là independent unseen-source evaluation.',
        f'\n{r["overlapping_source_records"]} distinct source records overlap; {r["affected_benchmark_questions"]}/150 câu bị ảnh hưởng; {r["related_train_samples"]} train và {r["related_validation_samples"]} validation samples liên quan.',
        f'\nSeen-source: {len(r["seen_source_questions"])}; unseen theo declared source IDs: {len(r["unseen_source_questions"])}; mixed: {len(r["mixed_seen_unseen_questions"])}; negative không source: {len(r["negative_no_source_questions"])}.',
        f'\nExact question pairs: {r["exact_question_pairs"]}; near pairs: {r["near_question_pairs"]}. '+r['question_similarity_method']+'.',
        f'\nFull-source fingerprint matches: {len(r["source_fingerprint_matches"])} benchmark-reference rows; metadata fingerprint mismatches: {len(r["source_fingerprint_mismatches"])}; unresolved lineage: {len(r["unresolved_lineage"])}.',
        '\nFingerprint match ở đây xác nhận dùng chung nguồn được resolve, không khẳng định trùng câu trả lời hay supporting quote.',
        '\n## Theo văn bản\n\n| Văn bản | Sources | Questions | Train | Val |\n|---|---:|---:|---:|---:|']
    for d in r['by_document']:lines.append(f'| {d["document_number"]} | {d["source_records"]} | {d["benchmark_questions"]} | {d["train_samples"]} | {d["validation_samples"]} |')
    lines += ['\n## Theo loại câu hỏi\n\n| Loại | Questions tổng | Questions ảnh hưởng | Sources | Train | Val |\n|---|---:|---:|---:|---:|---:|']
    for d in r['by_question_type']:lines.append(f'| {d["question_type"]} | {d["benchmark_questions_total"]} | {len(d["affected_question_ids"])} | {d["overlapping_source_records"]} | {d["train_samples"]} | {d["validation_samples"]} |')
    lines += ['\nMột source/sample có thể liên quan nhiều câu hỏi/loại nên không cộng các strata để suy tổng distinct. JSON đi kèm có đủ source→question→sample links, fingerprint matches và duplicate pairs để tái kiểm.',
              '\nGiới hạn: chưa chứng nhận semantic paraphrase leakage hay hiệu lực pháp luật hiện hành; negative unanswerable không có source là hợp lệ. Không sửa/xóa benchmark v1.']
    return '\n'.join(lines)+'\n'


def report(a,l,h,d,p,r):
    return '\n'.join(['# Task 6.28B — Báo cáo chuẩn bị kiểm duyệt',
        '\nNgày: 24/11/2026. Preparation '+r['preparation']+'; human/expert PENDING; gold chưa sẵn sàng. Chỉ dùng snapshot local, không xác minh pháp luật hiện hành.',
        '\n## Nội dung đã đối chiếu\n\n```json\n'+json.dumps(a['counts'],ensure_ascii=False,indent=2)+'\n```',
        '\n32 fragments đều exact source/span. 17 đề xuất sửa cấu trúc không đồng nghĩa 17 quy định sai: 11 mảnh mục tiêu cần gộp context, 3 mảnh lao động (ngưỡng thời gian/chồng lấp mức), 3 mảnh thời điểm BLDS. 15 mảnh còn lại vẫn cần duyệt dependencies.',
        '\nĐiều 41: không thấy mất cụm mục tiêu literal trong inventory; cần giữ nhằm/để/góp phần. Điều 101: giữ thỏa thuận, không lãi, nghĩa vụ công dân, 01 tuần, 01 tháng, hoàn trả, nhập ngũ và nghỉ hằng năm. Điều 450: giữ hai nghĩa vụ khoản 1, các điều kiện đồng thời khoản 2 và hai nhánh thời điểm khoản 3. Không suy hiệu lực hay thêm quy định ngoài nguồn.',
        '\nCác claim được đánh giá theo nội dung và exact spans, không theo tên fixture. Heading bị loại khỏi substantive claims; compound được tách tại vị ngữ độc lập nhưng giữ parent context. Việc tách còn là AI proposal, chưa phải gold atomicity. Từng conclusion có sáu facets để người duyệt điền.',
        f'\nLegacy: {l["overlapping_source_records"]} source IDs; {l["affected_benchmark_questions"]} câu benchmark; {l["related_train_samples"]} train, {l["related_validation_samples"]} val liên quan. Xem [báo cáo leakage](legacy_benchmark_leakage_report.md). Không suy Adapter memorization.',
        '\n## Holdout và pilot',
        f'\nĐã inventory {len(h["source_inventory"])} source records; {len(h["reserved_source_ids"])} reserved research holdout; 14 nguồn draft cũ giữ riêng. Đóng closure của cross-document full-source near matches và source/clause/point/supplement exact matches trước khi tạo câu pilot. Near-unit aliases chưa được kiểm tra toàn diện.',
        f'\nPhát hiện {len(h["cross_document_content_pairs"])} content-pair candidates; {len(h["content_alias_closure_additional_sources"])} source aliases bị loại thêm. Đây là lexical candidate detection, không phải chứng nhận tương đương pháp lý.',
        '\nReservation là kế hoạch loại khỏi future SFT mọi article/clause/point/supplement/paraphrase/synthetic QA/summary derivative. Chưa tích hợp generator v2 vì ngoài scope. RAG được giữ nguồn, không thay index. Cross-reference/amendment inventory được ghi để duyệt trước release; chưa tuyên bố dependency closure ngữ nghĩa hoàn chỉnh.',
        '\nPilot distribution:\n\n```json\n'+json.dumps(p['distribution'],indent=2)+'\n```',
        '\nThiết kế 150 primary types: '+json.dumps(TARGETS)+'. Đây là target nghiên cứu ban đầu; không ép số lượng. Pilot tối đa 24, hiện một ứng viên mỗi nhóm có nguồn cấu trúc phù hợp; answer=null. Supplement/multi-source và các strata chưa đủ phải bổ sung sau kiểm duyệt, không giả gold.',
        '\n## Tài liệu và quyết định còn chờ',
        '\nBắt đầu từ [research review packet](research_review_packet.md) và [checklist](research_review_checklist.md). Mọi ô reviewer/quyết định trống. Researcher self-review không được ánh xạ thành independent approval. Giữ enum, authentication và training gate 6.28A. Research-grade release chỉ là đề xuất tương lai, chưa áp dụng.',
        '\nArtifacts JSON/JSONL ở data_pipeline/data/v2/gold/task628b; mỗi artifact và input được hash trong task628b_manifest.json. prepare_review.py mặc định read-only, --write fresh-only; validate_packet.py đối soát spans, references, gates và reproducibility. Xem verification.json và test_results.txt cho kiểm thử/hậu kiểm thực tế.',
        '\nExternal Adapter/checkpoints/Qwen tokenizer vẫn EXTERNAL_UNVERIFIED. Không network/API/model/training/SFT export hoặc commit/push; dừng sau 6.28B.'])+'\n'


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args()
    outputs=build()
    if args.write:
        # Validate every destination BEFORE any artifact write, not one path at a time only.
        baseline_preflight(ROOT,list(outputs))
        for path,data in outputs.items():fresh_write(path,data)
    print(json.dumps({'version':VERSION,'written':args.write,'artifact_sha256':{p:hashlib.sha256(b).hexdigest() for p,b in sorted(outputs.items())}},indent=2))


if __name__=='__main__':main()
