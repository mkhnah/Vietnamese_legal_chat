"""Source-first AI proposals only. Never SFT, Gold, or human approvals."""
import re
import unicodedata
from itertools import combinations
from .core import *

# Hand-authored from the frozen source text inspected for this task.
# catalog, article, clauses (empty=whole source), type, question, answer, facets
SPECS=[
('TT_08_2021_TT_BGDDT',7,[2],'DIRECT_LOOKUP','Em học theo tín chỉ, khi đăng ký học kỳ em được đăng ký những nhóm học phần nào?', 'Theo khoản 2 Điều 7 trong snapshot, sinh viên đăng ký lớp các học phần dự định học gồm học phần mới, một số học phần chưa đạt để học lại và một số học phần đã đạt để cải thiện điểm nếu có, căn cứ danh sách học phần được mở và điều kiện đăng ký từng học phần.', ['Học phần mới, học lại, cải thiện nếu có','Phụ thuộc danh sách mở và điều kiện đăng ký']),
('TT_08_2021_TT_BGDDT',11,[1,3],'CONDITIONS','Em nghe nói nợ quá 24 tín chỉ sẽ bị cảnh báo học tập. Trong snapshot, điều kiện này có tự động áp dụng giống nhau ở mọi trường không?', 'Điểm a khoản 1 nêu tổng tín chỉ nợ đọng từ đầu khóa vượt quá 24 là một điều kiện cảnh báo. Điểm a khoản 3 giao quy chế cơ sở đào tạo lựa chọn áp dụng một số điều kiện cảnh báo, quy định giới hạn số lần hoặc mức cảnh báo nhưng không vượt quá hai lần cảnh báo liên tiếp. Cần xem quy chế trường; không suy ra áp dụng đồng nhất.', ['Ngưỡng vượt quá 24','Quyền lựa chọn điều kiện của trường','Không kết luận tự động hoặc đồng nhất']),
('TT_08_2021_TT_BGDDT',15,[1,4],'PRACTICAL_APPLICATION','Em mới học được nửa học kỳ đầu và muốn bảo lưu chỉ vì lý do cá nhân. Điều 15 trong snapshot có cho phép theo diện này không?', 'Điểm d khoản 1 yêu cầu đã học tối thiểu một học kỳ và không thuộc trường hợp bị xem xét buộc thôi học hoặc kỷ luật. Với dữ kiện mới học nửa học kỳ, chưa đáp ứng điều kiện thời gian của diện lý do cá nhân này. Khoản 4 giao trường quy định cụ thể điều kiện, thẩm quyền, thủ tục; không suy ra kết quả cho các diện nghỉ khác.', ['Tối thiểu một học kỳ','Không thuộc xem xét thôi học/kỷ luật','Giới hạn kết luận và thủ tục của trường']),
('TT_08_2021_TT_BGDDT',18,[2,3],'MULTI_CLAUSE','Nếu đủ điều kiện đăng ký chương trình thứ hai rồi, em có được tiếp tục học chương trình đó khi chương trình thứ nhất bị cảnh báo học tập không?', 'Khoản 2 quy định điều kiện đăng ký, sớm nhất ở trình độ năm thứ hai và đáp ứng một trong hai nhóm điều kiện cùng điều kiện khác của trường. Theo khoản 3, nếu điểm trung bình tích lũy chương trình thứ nhất dưới trung bình hoặc thuộc diện cảnh báo kết quả học tập thì phải dừng chương trình thứ hai ở học kỳ tiếp theo và bị loại khỏi danh sách đăng ký chương trình thứ hai.', ['Phân biệt điều kiện đăng ký với duy trì','Dừng học kỳ tiếp theo','Bị loại khỏi danh sách']),
('ND_81_2021_ND_CP',15,[2],'CLAUSE_SPECIFIC','Trong danh sách miễn học phí của Điều 15 Nghị định 81 ở snapshot, sinh viên khuyết tật được nêu tại khoản nào?', 'Khoản 2 Điều 15 nêu trẻ em học mẫu giáo và học sinh, sinh viên khuyết tật. Câu trả lời chỉ xác định nhóm được liệt kê trong snapshot, không xác nhận thủ tục, hồ sơ hay hiệu lực hiện hành.', ['Khoản 2','Sinh viên khuyết tật','Không suy ra thủ tục']),
('BLLD_45_2019_QH14',24,[3],'EXCEPTIONS','Em nhận việc theo hợp đồng lao động 20 ngày. Theo khoản 3 Điều 24 trong snapshot, có áp dụng thử việc cho hợp đồng này không?', 'Không áp dụng thử việc đối với người lao động giao kết hợp đồng lao động có thời hạn dưới một tháng. Hợp đồng 20 ngày trong tình huống thuộc ngưỡng này; câu trả lời giả định đây đúng là hợp đồng lao động.', ['Hợp đồng lao động dưới một tháng','Không áp dụng thử việc']),
('BLLD_45_2019_QH14',25,[],'NUMERIC_TEMPORAL','Em làm công việc yêu cầu trình độ cao đẳng trở lên. Trong snapshot, thời gian thử việc tối đa và số lần thử việc cho cùng công việc là bao nhiêu?', 'Phần dẫn Điều 25 quy định chỉ được thử việc một lần đối với một công việc; khoản 2 quy định không quá 60 ngày cho công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên. Không đồng nhất mọi người có bằng cao đẳng với mọi công việc họ làm.', ['Một lần cho một công việc','Không quá 60 ngày','Yêu cầu trình độ của công việc']),
('BLLD_45_2019_QH14',32,[2,3],'RIGHTS_OBLIGATIONS','Em đi làm bán thời gian khi học đại học. Điều 32 trong snapshot nói gì về thỏa thuận làm việc và quyền bình đẳng của em?', 'Người lao động thỏa thuận làm việc không trọn thời gian khi giao kết hợp đồng lao động. Người làm không trọn thời gian được hưởng lương, bình đẳng về quyền và nghĩa vụ, cơ hội, không bị phân biệt đối xử và được bảo đảm an toàn, vệ sinh lao động theo khoản 3.', ['Thỏa thuận khi giao kết','Hưởng lương và bình đẳng','An toàn vệ sinh lao động']),
('BLLD_45_2019_QH14',94,[1],'CONDITIONS','Nếu em không thể đến nhận lương trực tiếp, công ty có thể trả cho người khác nhận thay không?', 'Khoản 1 Điều 94 trong snapshot yêu cầu trả lương trực tiếp, đầy đủ, đúng hạn. Khi người lao động không thể nhận trực tiếp, người sử dụng lao động có thể trả cho người được người lao động ủy quyền hợp pháp. Không phải bất kỳ người nhận thay nào cũng đủ điều kiện.', ['Không thể nhận trực tiếp','Ủy quyền hợp pháp','Trách nhiệm trả đầy đủ đúng hạn']),
('BLLD_45_2019_QH14',96,[2],'DIRECT_LOOKUP','Em nhận lương làm thêm qua tài khoản ngân hàng. Theo khoản 2 Điều 96 trong snapshot, ai chịu phí mở tài khoản và chuyển lương?', 'Nếu trả lương qua tài khoản cá nhân của người lao động mở tại ngân hàng, người sử dụng lao động phải trả các loại phí liên quan đến mở tài khoản và chuyển tiền lương.', ['Tài khoản cá nhân ngân hàng','Người sử dụng lao động chịu phí']),
('BLLD_45_2019_QH14',97,[1],'NUMERIC_TEMPORAL','Em được trả lương theo giờ nhưng chủ quán muốn gộp trả. Khoản 1 Điều 97 trong snapshot giới hạn thời gian gộp thế nào?', 'Người hưởng lương theo giờ, ngày, tuần được trả sau giờ, ngày, tuần làm việc hoặc trả gộp theo thỏa thuận hai bên, nhưng không quá 15 ngày phải được trả gộp một lần.', ['Thỏa thuận hai bên','Không quá 15 ngày một lần']),
('BLLD_45_2019_QH14',98,[1],'NUMERIC_TEMPORAL','Trong snapshot, làm thêm vào ngày nghỉ hằng tuần có mức lương tối thiểu bằng bao nhiêu so với đơn giá hoặc tiền lương thực trả của công việc?', 'Điểm b khoản 1 Điều 98 nêu ít nhất bằng 200%, tính theo đơn giá tiền lương hoặc tiền lương thực trả theo công việc đang làm. Đây là ngày nghỉ hằng tuần, không tự áp dụng mức ngày lễ hay làm thêm ban đêm.', ['Ít nhất 200%','Căn cứ đơn giá hoặc lương thực trả','Ngày nghỉ hằng tuần']),
('BLLD_45_2019_QH14',99,[1,2],'MULTI_CLAUSE','Quán phải ngừng việc do lỗi của chủ quán hoặc do lỗi của chính người lao động thì tiền lương khác nhau thế nào theo Điều 99 trong snapshot?', 'Nếu do lỗi người sử dụng lao động, người lao động được trả đủ lương theo hợp đồng. Nếu do lỗi người lao động, người đó không được trả lương; người lao động khác trong cùng đơn vị phải ngừng việc được trả theo thỏa thuận nhưng không thấp hơn mức lương tối thiểu. Không áp dụng hai trường hợp này cho mọi nguyên nhân ngừng việc.', ['Lỗi người sử dụng: đủ lương hợp đồng','Người có lỗi: không lương','Người khác: thỏa thuận với sàn tối thiểu']),
('BLLD_45_2019_QH14',102,[2,3],'CLAUSE_SPECIFIC','Khi bị khấu trừ lương, em có quyền biết lý do không, và mức trần hằng tháng được tính trên khoản lương nào trong snapshot?', 'Khoản 2 cho người lao động quyền biết lý do khấu trừ. Khoản 3 giới hạn không quá 30% tiền lương thực trả hằng tháng sau khi trích nộp bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất nghiệp và thuế thu nhập cá nhân. Chưa kết luận căn cứ khấu trừ cụ thể là hợp pháp.', ['Quyền biết lý do','30% sau các khoản trích nộp','Không tự xác nhận tính hợp pháp của khấu trừ']),
('BLDS_91_2015_QH13',473,[1,2],'EXCEPTIONS','Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, snapshot quy định xác định giá ra sao?', 'Giá thuê do các bên thỏa thuận hoặc người thứ ba xác định theo yêu cầu của các bên, trừ trường hợp luật có quy định khác. Nếu không có thỏa thuận hoặc thỏa thuận không rõ ràng thì xác định theo giá thị trường tại địa điểm và thời điểm giao kết hợp đồng thuê.', ['Ngoại lệ luật quy định khác','Không có hoặc không rõ thỏa thuận','Giá thị trường theo địa điểm và thời điểm giao kết']),
('BLDS_91_2015_QH13',474,[1,2],'CONDITIONS','Nếu hợp đồng thuê tài sản không ghi thời hạn, em có thể chấm dứt ngay mà không báo trước không?', 'Không thể suy ra vậy chỉ từ việc không ghi thời hạn. Điều 474 cho phép xác định thời hạn theo mục đích thuê nếu không có thỏa thuận. Chỉ khi không thỏa thuận và cũng không xác định được theo mục đích, mỗi bên mới có quyền chấm dứt bất cứ lúc nào nhưng phải báo trước một thời gian hợp lý.', ['Ưu tiên xác định theo mục đích','Hai điều kiện đồng thời','Báo trước hợp lý']),
('BLDS_91_2015_QH13',475,[],'PRACTICAL_APPLICATION','Em muốn cho bạn thuê lại chiếc xe em đang thuê. Theo Điều 475 trong snapshot, cần điều kiện gì từ bên cho thuê?', 'Bên thuê được cho thuê lại tài sản mình đã thuê nếu được bên cho thuê đồng ý. Chỉ việc em đang có quyền thuê chưa đủ để tự ý cho thuê lại.', ['Bên cho thuê đồng ý']),
('BLDS_91_2015_QH13',477,[1,3],'EXCEPTIONS','Đối với tài sản thuê, việc sửa hư hỏng nhỏ và việc tự sửa khi bên cho thuê chậm sửa có giống nhau không?', 'Khoản 1 trừ các hư hỏng nhỏ mà theo tập quán bên thuê phải tự sửa khỏi nghĩa vụ sửa chữa của bên cho thuê. Khoản 3 cho phép bên thuê tự sửa với chi phí hợp lý khi đã thông báo mà bên cho thuê không sửa hoặc sửa không kịp thời; phải báo cho bên cho thuê và có quyền yêu cầu thanh toán chi phí sửa chữa.', ['Ngoại lệ hư hỏng nhỏ theo tập quán','Đã thông báo nhưng không sửa kịp','Chi phí hợp lý, báo và quyền yêu cầu thanh toán']),
('BLDS_91_2015_QH13',479,[1],'EXCEPTIONS','Em dùng tài sản thuê bình thường và có hao mòn tự nhiên. Khoản 1 Điều 479 trong snapshot có buộc em chịu trách nhiệm cho hao mòn đó không?', 'Bên thuê phải bảo quản, bảo dưỡng và sửa chữa nhỏ, bồi thường nếu làm mất hoặc hư hỏng; nhưng không chịu trách nhiệm về hao mòn tự nhiên do sử dụng tài sản thuê. Cần phân biệt hao mòn tự nhiên với làm hư hỏng.', ['Bảo quản/bảo dưỡng/sửa nhỏ','Ngoại lệ hao mòn tự nhiên','Phân biệt với hư hỏng']),
('BLDS_91_2015_QH13',481,[2],'CONDITIONS','Trong hợp đồng thuê tài sản trả tiền theo kỳ, bỏ trả ba kỳ liên tiếp có luôn cho bên cho thuê quyền đơn phương chấm dứt không?', 'Khoản 2 Điều 481 quy định bên cho thuê có quyền đơn phương chấm dứt nếu không trả tiền trong ba kỳ liên tiếp khi các bên thỏa thuận trả theo kỳ, trừ trường hợp có thỏa thuận khác hoặc pháp luật có quy định khác. Vì vậy không bỏ qua các ngoại lệ này.', ['Thỏa thuận trả theo kỳ','Ba kỳ liên tiếp','Ngoại lệ thỏa thuận/pháp luật khác']),
('BLDS_91_2015_QH13',482,[4,5],'MULTI_CLAUSE','Nếu em chậm trả lại tài sản thuê, nghĩa vụ trả tiền, phạt vi phạm và rủi ro được nêu thế nào trong snapshot?', 'Khoản 4 cho bên cho thuê quyền yêu cầu trả lại tài sản, trả tiền thuê thời gian chậm trả và bồi thường thiệt hại; tiền phạt vi phạm do chậm trả chỉ đặt ra nếu có thỏa thuận. Khoản 5 quy định bên thuê chịu rủi ro đối với tài sản trong thời gian chậm trả.', ['Tiền thuê và bồi thường','Phạt chỉ nếu có thỏa thuận','Rủi ro trong thời gian chậm trả']),
('BLLD_45_2019_QH14',25,[],'CLARIFICATION','Em vừa nhận một việc làm thêm, vậy em sẽ phải thử việc tối đa bao nhiêu ngày?', 'Cần hỏi công việc cụ thể, yêu cầu trình độ/chức danh và loại, thời hạn hợp đồng trước khi chọn ngưỡng. Điều 25 phân biệt các nhóm công việc; không tự chọn một mức chỉ vì người hỏi là sinh viên. Candidate này chỉ kiểm tra nhu cầu làm rõ, không kết luận số ngày.', ['Hỏi đặc điểm và yêu cầu công việc','Không chọn ngưỡng khi thiếu dữ kiện']),
('TT_08_2021_TT_BGDDT',15,[1,4],'CLARIFICATION','Em muốn nghỉ học một thời gian. Em có được bảo lưu không?', 'Cần hỏi lý do nghỉ, thời gian đã học và có đang bị xem xét thôi học/kỷ luật hay không; đối với nghỉ điều trị cần làm rõ chứng nhận phù hợp. Cần đối chiếu quy chế trường về điều kiện, thẩm quyền và thủ tục. Không kết luận đủ điều kiện từ câu hỏi hiện tại.', ['Lý do và dữ kiện cần thiết','Quy chế trường','Không kết luận sớm']),
('TT_08_2021_TT_BGDDT',15,[4],'UNANSWERABLE','Theo bộ snapshot này, trường riêng của em sẽ duyệt đơn bảo lưu trong chính xác mấy ngày?', 'Snapshot khoản 4 Điều 15 giao cơ sở đào tạo quy định cụ thể về điều kiện, thẩm quyền, thủ tục. Chưa có quy chế trường cụ thể trong dữ liệu được viện dẫn nên không xác định được chính xác số ngày; cần tên trường và quy định áp dụng, không bịa thời hạn.', ['Không có quy chế trường cụ thể','Không bịa số ngày','Yêu cầu nguồn bổ sung'])]

def normalize(text):return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFC',text).casefold()))
def shingles(t):
    w=normalize(t).split();return {tuple(w[i:i+3]) for i in range(len(w)-2)}
def near(a,b):
    x,y=shingles(a),shingles(b);return len(x&y)/len(x|y) if x|y else 0

def extract_questions(obj):
    if isinstance(obj,dict):
        for k,v in obj.items():
            if k in ('question','instruction','user_question') and isinstance(v,str):yield v
            elif isinstance(v,(dict,list)):yield from extract_questions(v)
    elif isinstance(obj,list):
        for v in obj:yield from extract_questions(v)

def build():
    c=load_contract();protected=set(read(ROOT/'data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')['protected_source_ids'])
    accepted={s for b in read(ROOT/'docs/task73_remediation/v2/task630b_finalization/accepted_inventory.json')['bindings'] for s in b['source_record_ids']}
    out=[]
    for catalog,article,clauses,kind,q,a,facets in SPECS:
        matches=[s for s in c['sources'].values() if s['document_id']==catalog and str(s['article_number'])==str(article)]
        if len(matches)!=1:raise ContractError('ambiguous development source')
        source=matches[0];sid=source['source_id']
        if sid in protected|accepted:raise ContractError('protected or accepted-SFT source selected')
        units=[u for u in c['by_source'][sid] if (u['type']=='CLAUSE' and str(u['clause_id']).split('::CLAUSE-')[-1] in list(map(str,clauses))) or (not clauses and u['type'] in ('ARTICLE','SUPPLEMENT'))]
        if len(units)!=len(clauses or [article]):raise ContractError('missing source evidence')
        evidence=[u['span'] for u in units]
        row={'question_id':'DEV631-'+digest([sid,q])[:24],'question':q,'question_type':kind,'domain':source['domain'],
            'student_life_relevance':'Học tập đại học, việc làm thêm hoặc giao dịch thuê tài sản phục vụ đời sống sinh viên.',
            'reference_answer_proposal':a,'canonical_evidence':evidence,'evidence_unit_ids':[u['id'] for u in units],
            'required_legal_facets':[{'facet':f,'evidence_spans':evidence,'status':'AI_PROPOSED_NEEDS_REVIEW'} for f in facets],
            'answerability':kind if kind in ('CLARIFICATION','UNANSWERABLE') else 'ANSWERABLE',
            'source_family':catalog,'source_family_policy':'conservative document-level; dependency closure UNKNOWN',
            'snapshot_version':c['corpus_hash'],'review_status':'PENDING_HUMAN_REVIEW','reviewer_provenance':None,'is_gold':False,
            'evidence_status':'UNKNOWN','evidence_role':'PROPOSED_SUPPORT_OR_ABSTENTION_RATIONALE','split':'DEVELOPMENT_CANDIDATE',
            'training_export_eligible':False,'current_law_verified':False,'dependency_closure':'UNKNOWN',
            'source_text':source['text'],'citation':sid,'source_hash':source['source_hash'],
            'limitations':['AI proposal only; scope/conditions/exceptions require actual review.','Source-family exposure is not semantic independence.']}
        row['payload_digest']=digest(row);out.append(row)
    if not 0<len(out)<=30:raise ContractError('candidate quota exceeded')
    # Compare actual questions in v1, all v2 SFT originals/revisions and legacy benchmark.
    inventory=[];files=set()
    roots=[ROOT/'data_pipeline/data/v2/sft',ROOT/'llm_finetuning_serving/data_processing']
    paths=[p for root in roots for p in root.rglob('*.jsonl')]+[ROOT/'tests/benchmarks/benchmark_150_questions.json']
    paths += list((ROOT/'docs/task73_remediation/v2/task630b_finalization').glob('*.jsonl'))
    paths += list((ROOT/'docs/task73_remediation/v2/task630b_review_import').glob('*.json'))
    paths += list((ROOT/'docs/task73_remediation/v2/task630b').glob('*.json'))
    for p in paths:
        obj=lines(p) if p.suffix=='.jsonl' else read(p)
        qs=list(extract_questions(obj))
        if qs:files.add(str(p.relative_to(ROOT)));inventory.extend((str(p.relative_to(ROOT)),t) for t in qs)
    found=[]
    for q in out:
        for path,t in inventory:
            eq=normalize(q['question'])==normalize(t);sim=near(q['question'],t)
            if eq or sim>=.8:found.append({'question_id':q['question_id'],'artifact':path,'exact':eq,'jaccard':sim})
    within=[{'left':a['question_id'],'right':b['question_id'],'jaccard':near(a['question'],b['question'])} for a,b in combinations(out,2) if near(a['question'],b['question'])>=.8]
    report={'count':len(out),'compared_question_occurrences':len(inventory),'compared_artifacts':sorted(files),'exact_near_matches':found,'internal_near_matches':within,
            'protected_direct_source_overlap':[],'accepted_sft_direct_source_overlap':[],
            'document_family_overlap_with_protected_sources':sorted({q['source_family'] for q in out if any(q['source_family'] in s for s in protected)}),
            'dependency_semantic_closure':'UNKNOWN','gold_status':'NOT_GOLD','independence':'NOT_ESTABLISHED_DEVELOPMENT_ONLY',
            'note':'Direct sources avoid protected437 and accepted70 sources. Shared document families remain; no test reservations modified and no claim of global protected-component independence.'}
    publish(DATA/'development/candidates.jsonl',out,jsonl=True)
    publish(DATA/'development/leakage_screen.json',report)
    publish(DATA/'development/manifest.json',{'count':len(out),'dataset_hash':digest(out),'artifact_sha256':file_hash(DATA/'development/candidates.jsonl'),'corpus_hash':c['corpus_hash'],'review_status':'PENDING_HUMAN_REVIEW','is_gold':False,'training_export_eligible':False})
    return out,report

if __name__=='__main__':
    out,report=build();print(json.dumps(report,ensure_ascii=False,indent=2))
