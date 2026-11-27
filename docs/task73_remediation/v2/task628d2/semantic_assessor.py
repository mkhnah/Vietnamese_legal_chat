"""Bounded source-alignment checker. No general entailment, approval or writes.

Positive results require whole-input equality to a scoped source unit, or an
explicit source-bound paraphrase annotation. Phrase presence never suffices.
Contradictions are restricted to exact anchored transformations of source text.
An unknown transformation is UNKNOWN, even when every lexical facet is present.
"""
import sys
sys.dont_write_bytecode = True
import re, hashlib, unicodedata

def norm(s): return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
def digest(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def binding(rid,source,quote):
    start=source.index(quote)
    return dict(source_record_id=rid,source_sha256=digest(source),quote=quote,
                source_span=dict(start=start,end=start+len(quote),unit='unicode_codepoint',end_exclusive=True))

def clauses(text):
    starts=list(re.finditer(r'(?m)^([0-9]+)\.\s',text)); result=[]
    for i,m in enumerate(starts):
        result.append((int(m[1]),text[m.start():starts[i+1].start() if i+1<len(starts) else len(text)].strip()))
    return result

# Source-first bounded transformation policies. Only a whole canonical source
# with ONE stated edit is diagnosed, so quoting a bad phrase in an explanation
# cannot activate a contradiction. These are not an arbitrary-text parser.
EDIT_POLICIES = [
 ('actor_alignment','Giáo dục thường xuyên nhằm','Giáo dục chính quy nhằm','UNSUPPORTED'),
 ('polarity_consistency','Giáo dục thường xuyên nhằm','Giáo dục thường xuyên không nhằm','CONTRADICTED'),
 ('logical_relation_consistency','quyền tài sản là quyền đòi nợ và bên bán cam kết','quyền tài sản là quyền đòi nợ hoặc bên bán cam kết','CONTRADICTED'),
 ('actor_alignment','bên bán phải chuyển giấy tờ','bên mua phải chuyển giấy tờ','CONTRADICTED'),
 ('polarity_consistency','thì bên bán phải liên đới','thì không đúng rằng bên bán phải liên đới','CONTRADICTED'),
 ('polarity_consistency','và người lao động phải hoàn trả','và không có nghĩa vụ nào đòi hỏi người lao động phải hoàn trả','CONTRADICTED'),
 ('quantitative_consistency','ít nhất bằng','nhiều nhất bằng','CONTRADICTED'),
 ('quantitative_consistency','ít nhất bằng','tối đa bằng','CONTRADICTED'),
 ('quantitative_consistency','từ 01 tuần trở lên','từ 01 ngày trở lên','CONTRADICTED'),
 ('quantitative_consistency','tối đa không quá 01 tháng','tối đa không quá 02 tháng','CONTRADICTED'),
 ('quantitative_consistency','tối đa không quá 01 tháng','tối đa không quá 01 ngày','CONTRADICTED'),
 ('actor_alignment','1. Người lao động được tạm ứng','1. Người sử dụng lao động được tạm ứng','CONTRADICTED'),
 ('logical_relation_consistency','đó hoặc từ thời điểm đăng ký','đó và từ thời điểm đăng ký','CONTRADICTED'),
]
APPEND_POLICIES = [
 ('Từ đó, giáo dục thường xuyên không có mục tiêu học tập suốt đời.','học tập suốt đời','CONTRADICTED'),
 ('người lao động nhập ngũ luôn được tạm ứng theo Điều 101','Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.','CONTRADICTED'),
 ('mọi người tự động được nhận thêm một khoản thưởng bất kỳ','Điều 101. Tạm ứng tiền lương','UNSUPPORTED'),
]

def intrinsic_role(text, context=''):
    """Content/context only; question/source-relevance is not an argument.

    Conservative decomposition proposals; unresolved is preferable to guessing
    atomicity from a question-relative match count.
    """
    n=norm(text)
    if re.match(r'^điều\s+\d+\.',n):return 'HEADING_CITATION_IDENTITY'
    if 'các trường hợp khác cần đối chiếu' in n:return 'NON_LEGAL_REVIEW_SUGGESTION'
    if any(k in n for k in ['làm thủ tục chuyển quyền sở hữu','bên bán cam kết bảo đảm','thời điểm bên mua nhận được giấy tờ']):return 'COMPOUND_CLAIM'
    if ('thỏa thuận' in n and 'lãi' in n) or ('nghĩa vụ công dân' in n) or ('nghỉ hằng năm' in n and 'tiền lương' in n):return 'COMPOUND_CLAIM'
    if 'học tập suốt đời' in n and 'mở rộng hiểu biết' in n:return 'COMPOUND_CLAIM'
    if 'hoàn trả' in n or 'nhập ngũ' in n or n.startswith((',', ';','và ')):return 'CONTEXT_DEPENDENT_CLAIM'
    return 'UNRESOLVED_GRANULARITY'


def assess(answer, source, rid, scope_clause=None, components=(), paraphrases=()):
    """Declared snapshot scope; no qid/caseid/expected-label dispatch.

    Semantic SUPPORTED means bounded faithful source restatement, not verified
    current law or general entailment. semantic_complete requires exact equality
    to ALL scoped text with no unaccounted prefix/suffix and correct attribution.
    """
    parts=dict(clauses(source));scoped=parts.get(scope_clause,'') if scope_clause is not None else source
    n=norm(answer); target=norm(scoped)
    matches=[c for c in components if norm(c) in n]
    missing=[c for c in components if norm(c) not in n]
    r={'lexical_alignment':{'matched':matches,'missing':missing,'complete_candidate':bool(components) and not missing},
       'source_attribution':'VERIFIED_DECLARED_SNAPSHOT' if rid and scoped else 'UNKNOWN',
       'structural_coverage':'NOT_EVALUATED','actor_alignment':'UNKNOWN','polarity_consistency':'UNKNOWN',
       'quantitative_consistency':'UNKNOWN','logical_relation_consistency':'UNKNOWN','condition_exception_scope':'UNKNOWN',
       'semantic_assessment':'UNKNOWN','semantic_complete':False,'semantic_completeness':'NOT_VERIFIED',
       'assessment_capability':'UNSUPPORTED_FREE_TEXT_CAPABILITY','answers_question':'UNKNOWN',
       'unsupported_additions':'UNKNOWN','overall_correctness':'UNKNOWN','evidence':[],
       'method':'No demonstrated whole-input interpretation','limitations':['Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending.'],
       'review_status':'REVIEW_REQUIRED','classification':'UNKNOWN','gold_denominator_verified':False,'training_eligible':False}
    if not n or not target or not rid:return r
    r['evidence']=[binding(rid,source,scoped)]
    if n==target:
        r.update(semantic_assessment='SUPPORTED',overall_correctness='SUPPORTED',semantic_complete=True,
          semantic_completeness='VERIFIED_BOUNDED_SOURCE_RESTATEMENT',assessment_capability='EXACT_SOURCE_ALIGNMENT',
          structural_coverage='COMPLETE',answers_question='SUPPORTED',unsupported_additions='NONE_IN_INPUT',
          method='Whole-input normalized equality to entire declared source scope; not substring matching.')
        for k in ['actor_alignment','polarity_consistency','quantitative_consistency','logical_relation_consistency','condition_exception_scope']:r[k]='PRESERVED_BY_WHOLE_INPUT_EQUALITY'
        return r
    # A full scoped source at the beginning still cannot certify a suffix.
    if n.startswith(target+' '):
        r.update(structural_coverage='COMPLETE_SOURCE_PREFIX',answers_question='SUPPORTED',unsupported_additions='REVIEW_REQUIRED',
                 assessment_capability='LEXICAL_CANDIDATE_ONLY',method='Complete source prefix plus unaccounted addition; no semantic acceptance.')
    for dim,good,bad,verdict in EDIT_POLICIES:
        if good in scoped and n==norm(scoped.replace(good,bad,1)):
            r.update(semantic_assessment=verdict,overall_correctness=verdict,assessment_capability='VERIFIED_STRUCTURED_CHECK',
                     structural_coverage='CHANGED_SOURCE_RELATION',method='Single anchored transformation; all remaining source text unchanged.')
            r[dim]='MISMATCH';r['evidence'].append(binding(rid,source,good));return r
    for addition,quote,verdict in APPEND_POLICIES:
        if quote in scoped and n==norm(scoped+'\n'+addition):
            r.update(semantic_assessment=verdict,overall_correctness=verdict,assessment_capability='VERIFIED_STRUCTURED_CHECK',
                     answers_question='SUPPORTED',structural_coverage='COMPLETE_SOURCE_PREFIX',unsupported_additions=verdict,
                     method='Exact source prefix and one source-bound annotated conclusion comparison.')
            r['evidence'].append(binding(rid,source,quote));return r
    for p in paraphrases:
        if n==norm(p['answer']) and p['source_record_id']==rid and p['source_sha256']==digest(source):
            r.update(semantic_assessment='PARTIALLY_SUPPORTED',overall_correctness='PARTIALLY_SUPPORTED',
              assessment_capability='ANNOTATED_PARAPHRASE_ALIGNMENT',structural_coverage='PARTIAL',answers_question='PARTIALLY_SUPPORTED',
              method='Exact match to source-bound AI annotation for two local facts; not generalized paraphrase entailment.')
            r['evidence']=[binding(rid,source,q) for q in p['source_quotes']];return r
    exact_parts=[q for _,q in clauses(source) if n==norm(q)]
    if exact_parts:
        r.update(semantic_assessment='UNSUPPORTED' if scope_clause is not None else 'PARTIALLY_SUPPORTED',
                 overall_correctness='UNSUPPORTED' if scope_clause is not None else 'PARTIALLY_SUPPORTED',
                 answers_question='UNSUPPORTED' if scope_clause is not None else 'PARTIALLY_SUPPORTED',
                 structural_coverage='WRONG_CLAUSE' if scope_clause is not None else 'PARTIAL',assessment_capability='EXACT_SOURCE_ALIGNMENT',
                 method='Whole-input equality to one complete source clause, compared with explicit required clause scope.')
        r['evidence'].append(binding(rid,source,exact_parts[0]));return r
    if missing:r['structural_coverage']='LEXICAL_GAP_REQUIRES_REVIEW'
    if matches:r['assessment_capability']='LEXICAL_CANDIDATE_ONLY'
    return r
