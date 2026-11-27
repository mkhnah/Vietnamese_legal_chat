"""Reproduce AI-authored review proposals; never approves, trains, or edits A.
Default read-only. --reproduce compares bytes; --write is fresh-only in B namespaces.
Static specifications below were authored after reading all eleven full source records.
"""
import csv,io,json,hashlib,re,unicodedata,os,sys
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
A='data_pipeline/data/v2/sft/task629a/'
D='data_pipeline/data/v2/sft/task629b/'
DOC='docs/task73_remediation/v2/task629b/'
A_PIN='d710de054d23c04c083be571dd7140cbf1e66492c1fa01185f2a262c02e4c801'
HUMAN=['human_decision','human_rationale','human_reviewer_identity','human_review_timestamp']
LIMIT='AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.'
def encode(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def norm(s):return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
def rows():return [json.loads(l) for l in (ROOT/(A+'pilot_sft_candidates.jsonl')).read_text().splitlines()]
def context():
 assert sha(A+'task629a_manifest.json')==A_PIN
 for k in ['input_sha256','implementation_sha256','artifact_sha256']:
  for p,h in read(A+'task629a_manifest.json')[k].items():assert sha(p)==h,p
 out={}
 for r in rows():
  lin=r['direct_source_lineage'][0];loc=lin['source_location']
  src=json.loads((ROOT/loc['path']).read_text().splitlines()[loc['line']-1])
  rid=r['source_record_ids'][0];assert src['record_id']==rid
  assert hashlib.sha256(src['full_content'].encode()).hexdigest()==lin['raw_utf8_sha256']
  out[rid]=src
 return out
# Source-specific review notes: semantic observations, NOT approved propositions.
PROFILES={
 '346':('bên có quyền/bên cầm giữ; bên có nghĩa vụ','Nắm giữ hợp pháp tài sản là đối tượng hợp đồng song vụ; không thực hiện HOẶC thực hiện không đúng nghĩa vụ. Các yếu tố về tài sản/chủ thể là đồng thời.','Khái niệm cầm giữ có quyền chiếm giữ với điều kiện, không phải danh sách mọi quyền/nghĩa vụ của bên cầm giữ.','Không suy quyền/nghĩa vụ khác hoặc thủ tục từ Điều 346.'),
 '564':('bên được ủy quyền; bên ủy quyền; người nhận ủy quyền lại','Khoản 1: đồng ý HOẶC bất khả kháng kèm điều kiện mục đích giao dịch vì lợi ích người ủy quyền không thể thực hiện nếu không ủy quyền lại; khoản 2 giới hạn phạm vi; khoản 3 hình thức phù hợp.','Các trường hợp cho phép ủy quyền lại không được tự gọi là ngoại lệ. “trừ” nằm trong “trường hợp”, không phải mệnh đề loại trừ.','Trích điểm a chỉ là tra cứu điểm; không phải toàn bộ điều kiện đủ cho giao dịch thực tế.'),
 '62':('người sử dụng lao động và người lao động','Khoản 1 có điều kiện đào tạo/nguồn kinh phí, 02 bản/mỗi bên 01; khoản 2 có sáu điểm a,b,c,d,đ,e; khoản 3 có chứng từ và bổ sung chi phí khi đào tạo nước ngoài.','Tra cứu khoản 1,2 không yêu cầu khoản 3; trích điểm a phải giữ phần dẫn khoản 2.','Không suy nghĩa vụ hoàn trả cụ thể hoặc mức tiền khi chưa có dữ kiện/hợp đồng.'),
 '77':('người sử dụng lao động tham gia thỏa ước','10 ngày KỂ TỪ ngày ký; gửi 01 bản đến cơ quan chuyên môn về lao động thuộc UBND cấp tỉnh nơi đặt trụ sở chính.','Đây là nghĩa vụ gửi với chủ thể, thời điểm bắt đầu, số bản và cơ quan nhận xác định.','Không kết luận quá hạn khi chưa biết ngày ký/ngày gửi; không suy chế tài.'),
 '57':('hiệu trưởng; hội đồng tư vấn trong nhà trường','Hiệu trưởng thành lập hội đồng để tư vấn giúp thực hiện nhiệm vụ/quyền hạn; khoản 2 dẫn tổ chức/hoạt động theo điều lệ.','Mô tả thành lập/chức năng; chữ “quyền hạn”, “được” không tạo danh mục quyền/nghĩa vụ của hội đồng.','Chỉ trả lời nơi quy định tại khoản 2; không mô tả nội dung điều lệ chưa có trong nguồn.'),
 '106':('Nhà nước; các bên hợp tác quốc tế về giáo dục','Tôn trọng độc lập VÀ chủ quyền quốc gia, bình đẳng VÀ các bên cùng có lợi.','Tra cứu trực tiếp nguyên tắc, không suy thủ tục hoặc quyền áp dụng.','Không xác minh hoạt động hợp tác cụ thể.'),
 '118':('nguồn liệt kê nội dung quản lý/sử dụng nhà ở; không chỉ định một người có nghĩa vụ','Bốn nhóm: hồ sơ; nhà có giá trị nghệ thuật/kiến trúc/văn hóa/lịch sử; tài sản công; bảo hiểm/bảo hành/bảo trì/cải tạo/phá dỡ.','Điều này liệt kê nội dung, không tự xác định ai phải thực hiện hay thủ tục cụ thể.','Clarification hỏi nội dung cần tra cứu; không lấy thông tin định danh hay kết luận quyền sử dụng.'),
 '187':('các chủ sở hữu chung hợp nhất; chủ sở hữu chung theo phần; tổ chức/cá nhân nhận quản lý','Phân biệt hợp nhất và theo phần. Theo phần: chỉ phần sở hữu mình, không ảnh hưởng quyền lợi chủ khác VÀ thông báo việc ủy quyền.','Không dùng sự đồng ý ở khoản 1 thay cho nghĩa vụ thông báo ở khoản 2 hoặc ngược lại.','Không suy tất cả đồng sở hữu phải đồng ý cho trường hợp theo phần.'),
 '74':('người sử dụng lao động có sử dụng nhiều lao động nữ','Một trong BA trường hợp (OR). K1: [10,100) VÀ >=50%; K2: [100,1000) VÀ >=30%; K3: >=1000, không tự thêm tỷ lệ.','Số lượng đơn vị lao động nữ, tỷ lệ so tổng lao động; giữ “dưới” và “trở lên”.','Trích khoản 1 không được biến thành toàn bộ định nghĩa hoặc kết luận doanh nghiệp cụ thể.'),
 '76':('lao động nữ là người sử dụng không gian; nguồn định nghĩa phòng, không phân công nghĩa vụ xây dựng cho chủ thể','Không phải buồng tắm HAY vệ sinh; các trang bị được liệt kê, quạt HOẶC điều hòa; thuận tiện VÀ che chắn xâm phạm/tầm nhìn, mục đích cho con bú/vắt,trữ sữa.','Định nghĩa có nhiều thuộc tính, không phải danh sách quyền/nghĩa vụ; “không phải” không đồng nghĩa nghĩa vụ phải làm.','Không suy mọi doanh nghiệp bắt buộc bố trí phòng hoặc ngưỡng lao động từ Điều 76.'),
 '17':('UBND cấp tỉnh trình HĐND cấp tỉnh; nhóm người học/vùng được nêu','Sự kiện do cơ quan có thẩm quyền công bố; tùy mức độ/phạm vi thiệt hại; HĐND xem xét quyết định có thời hạn. Không thu không tự động.','Giữ trẻ mẫu giáo, học sinh phổ thông công lập, học viên GDTX theo chương trình GDPT thuộc vùng sự kiện; không mở rộng mọi sinh viên.','Chưa có quyết định địa phương/thời gian cụ thể; chỉ nêu cơ chế snapshot, không kết luận cá nhân được miễn.'),
}
# Each revision explicitly authored for an actual candidate, not a generic template expander.
# tuple: question, proposed enum (existing only), answer content mode, citation scope, reason.
SPECS={
 '289da769':('Theo khoản 1 Điều 57 Luật Giáo dục số 43/2019/QH14 trong snapshot, ai thành lập hội đồng tư vấn trong nhà trường và hội đồng này giúp hiệu trưởng làm gì?','CLAUSE_SPECIFIC','edu57','khoản 1','Nhãn quyền/nghĩa vụ không mô tả đúng vai trò; thu hẹp vào chủ thể thành lập và chức năng tư vấn, bỏ phần tổ chức/hoạt động ngoài câu hỏi.'),
 '28d7619d':('Theo Điều 564 Bộ luật Dân sự số 91/2015/QH13 trong snapshot, bên được ủy quyền được ủy quyền lại khi nào, và phải giữ giới hạn phạm vi, hình thức nào?','CONDITIONS','blds564','','Nguồn nêu trường hợp được phép và giới hạn; “trừ” trong “trường hợp” kích hoạt EXCEPTIONS sai. Không đặt tiền đề có ngoại lệ.'),
 '4d32278b':('Theo Điều 346 Bộ luật Dân sự số 91/2015/QH13 trong snapshot, bên nào được chiếm giữ tài sản và quyền đó gắn với những điều kiện gì?','RIGHTS_AND_OBLIGATIONS','blds346','','Có quyền chiếm giữ có điều kiện, nhưng không có danh sách mọi nghĩa vụ. Câu hỏi mới xác định đúng chủ thể và quyền giới hạn.'),
 '504ea156':('Theo Điều 17 Nghị định số 81/2021/NĐ-CP trong snapshot, việc không thu học phí có thời hạn gắn với sự kiện nào, nhóm người học nào và quyết định của cấp nào?','CONDITIONS','nd17','','Thay lời dẫn chung bằng cơ chế, nhóm người học và thẩm quyền; giữ yêu cầu công bố sự kiện và mức độ/phạm vi thiệt hại.'),
 '6716ba61':('Tôi muốn biết trường hợp của mình có thuộc diện không thu học phí có thời hạn theo Điều 17 Nghị định số 81/2021/NĐ-CP trong snapshot hay không, nhưng chưa nêu thông tin cụ thể. Cần làm rõ những gì?','CLARIFICATION','clar17','','Bổ sung các khoảng trống riêng của nguồn, không dùng cùng một đáp án làm rõ cho mọi điều luật.'),
 '73e8ce7a':('Theo Điều 346 Bộ luật Dân sự số 91/2015/QH13 trong snapshot, việc cầm giữ tài sản gắn với những điều kiện nào về việc nắm giữ tài sản, hợp đồng và việc thực hiện nghĩa vụ?','CONDITIONS','blds346','','Giữ enum CONDITIONS; tách mục tiêu điều kiện khỏi câu quyền của cùng nguồn. Nguồn ngắn nên cùng đáp án đầy đủ có thể hợp lý, cần researcher quyết định giữ cả hai.'),
 '77bda4d3':('Sau khi ký thỏa ước lao động tập thể, theo Điều 77 Bộ luật Lao động số 45/2019/QH14 trong snapshot, người sử dụng lao động tham gia thỏa ước phải gửi bao nhiêu bản, trong thời hạn bao lâu và đến cơ quan nào?','RIGHTS_AND_OBLIGATIONS','lab77','','Enum phù hợp nghĩa vụ nhưng câu gốc gom quyền/được phép quá rộng; hỏi trực tiếp số bản, mốc thời hạn, cơ quan nhận.'),
 '7b672f12':('Tôi muốn hỏi về việc gửi thỏa ước lao động tập thể theo Điều 77 Bộ luật Lao động số 45/2019/QH14 trong snapshot nhưng chưa nói rõ vai trò và việc ký kết. Bạn cần thông tin gì trước khi đối chiếu?','CLARIFICATION','clar77','','Hỏi vai trò, đã ký hay chưa, ngày ký/ngày gửi hoặc thời điểm đang hỏi; không tự kết luận trễ hạn.'),
 'ac5a7d61':('Tôi muốn tìm hiểu việc quản lý, sử dụng nhà ở theo Điều 118 Luật Nhà ở số 27/2023/QH15 trong snapshot nhưng chưa nói rõ nội dung. Cần làm rõ vấn đề nào trước?','CLARIFICATION','clar118','','Hỏi nhóm nội dung quản lý/sử dụng thay cho chủ thể/thời điểm chung chung không cần thiết.'),
 'cc7caaad':('Theo khoản 2 Điều 187 Luật Nhà ở số 27/2023/QH15 trong snapshot, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có thể ủy quyền quản lý phần nhà của mình với những giới hạn và trách nhiệm thông báo nào?','CONDITIONS','house187','khoản 2','Nhắm vào theo phần và giữ cả giới hạn quyền lợi lẫn nghĩa vụ thông báo; không lặp toàn bộ khoản 1 đã có mẫu tra cứu riêng.'),
 'f0a100a0':('Theo Điều 74 Nghị định số 145/2020/NĐ-CP trong snapshot, những trường hợp nào được coi là người sử dụng lao động có sử dụng nhiều lao động nữ? Nêu đủ ngưỡng số lượng và tỷ lệ tương ứng.','CONDITIONS','keep','','Câu hỏi mới có mục tiêu ngưỡng cụ thể. Giữ toàn bộ ba trường hợp và phần dẫn vì tất cả đều cần cho câu hỏi này; trùng đáp án với ARTICLE_FULL không tự động là lỗi.'),
 'f9bba0f0':('Theo Điều 76 Nghị định số 145/2020/NĐ-CP trong snapshot, phòng vắt, trữ sữa mẹ được mô tả thế nào về không gian, trang bị, vị trí và sự riêng tư?','ARTICLE_FULL','keep','','Reclassify sang tra cứu định nghĩa, không suy nghĩa vụ xây phòng. Nội dung đầy đủ cần thiết nhưng trùng ARTICLE_FULL cùng nguồn: researcher cân nhắc chọn một cách hỏi.'),
}
def span_binding(r,src,quote):
 text=src['full_content'];start=text.index(quote);end=start+len(quote)
 bindings=r['required_evidence']+r['contextual_evidence']+r['optional_evidence']
 covering=[b for b in bindings if b['source_span']['start']<=start and b['source_span']['end']>=end]
 # revisions may narrow an article; source-bound ARTICLE unit always available in these actual cases
 assert covering,(r['candidate_id'],quote)
 b=min(covering,key=lambda x:x['source_span']['end']-x['source_span']['start'])
 return {'source_record_id':src['record_id'],'source_sha256':hashlib.sha256(text.encode()).hexdigest(),'evidence_id':b['evidence_id'],'source_span':{'start':start,'end':end,'unit':'unicode_codepoint','end_exclusive':True},'quote':quote}
def sentences_for(mode,text):
 lines=text.splitlines()
 if mode=='edu57':return [('Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.',lines[1])]
 if mode=='blds346':return [(lines[1],lines[1])]
 if mode=='lab77':return [(lines[1],lines[1])]
 if mode=='house187':return [(lines[2][3:],lines[2])]
 if mode=='blds564':return [
  ('Bên được ủy quyền được ủy quyền lại khi có sự đồng ý của bên ủy quyền; hoặc do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.','\n'.join(lines[1:4])),
  ('Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.',lines[4]),
  ('Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.',lines[5])]
 if mode=='nd17':return [
  ('Điều 17 nêu trường hợp xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố.','Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố;'),
  ('Tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định.','tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định'),
  ('Nhóm người học được nêu là trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.','đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.')]
 raise ValueError(mode)
CLAR={
 'clar17':'Bạn thuộc nhóm người học nào: mẫu giáo, phổ thông công lập hay học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông? Bạn đang hỏi về khu vực và khoảng thời gian nào, sự kiện thiên tai, dịch bệnh hoặc bất khả kháng nào? Đã có công bố của cơ quan có thẩm quyền và quyết định không thu học phí của Hội đồng nhân dân cấp tỉnh liên quan chưa; nếu có, bạn có thể cung cấp tên hoặc nội dung quyết định? Chưa đủ dữ kiện để kết luận áp dụng cho bạn. Không cần cung cấp tên, mã học sinh hay thông tin định danh cá nhân.',
 'clar77':'Bạn đang hỏi với vai trò người sử dụng lao động tham gia thỏa ước, người lao động hay người tra cứu? Thỏa ước đã được ký kết chưa? Nếu đã ký, ngày ký là khi nào, đã gửi hay chưa và bạn đang hỏi tại thời điểm nào? Nếu đã gửi, ngày gửi và nơi nhận là gì? Chưa đủ dữ kiện để kết luận việc gửi của một trường hợp cụ thể đúng hay quá hạn. Không cần cung cấp thông tin định danh cá nhân.',
 'clar118':'Bạn muốn hỏi về hồ sơ nhà ở; quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử; nhà ở thuộc tài sản công; hay bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở? Bạn muốn tra cứu nội dung chung hay đang muốn xác định vấn đề quản lý, sử dụng cụ thể nào? Chưa đưa ra kết luận pháp lý cho trường hợp cụ thể; không cần cung cấp tên hoặc địa chỉ nhà.'}
def revision(r,src,spec,risk):
 q,typ,mode,cite_scope,reason=spec
 cite=f"Nguồn (snapshot): {r['official_document_titles'][0]}, Điều {r['article_numbers'][0]}"+(', '+cite_scope if cite_scope else '')+'.'
 claims=[];prompts=[]
 if mode.startswith('clar'):
  ans=CLAR[mode];prompts=[span_binding(r,src,src['full_content'])];strategy='AI_PROPOSED_SOURCE_SPECIFIC_CLARIFICATION_NO_LEGAL_DETERMINATION'
 elif mode=='keep':
  ans=r['proposed_answer'];claims=[{'claim_text':src['full_content'],'evidence':[span_binding(r,src,src['full_content'])]}];strategy='UNCHANGED_FAITHFUL_EXTRACTION_NEW_QUESTION'
 else:
  pairs=sentences_for(mode,src['full_content'])
  claims=[{'claim_text':claim,'evidence':[span_binding(r,src,quote)]} for claim,quote in pairs]
  ans='\n'.join(c for c,_ in pairs)+'\n\n'+cite
  strategy='AI_PROPOSED_PARAPHRASE_WITH_CLAIM_SPANS' if mode in {'nd17','blds564'} else 'AI_PROPOSED_TARGETED_SOURCE_RESTATEMENT'
 payload={'original_candidate_id':r['candidate_id'],'proposed_question':q,'proposed_answer':ans,'proposed_question_type':typ,'source_record_ids':r['source_record_ids'],'dependency_source_ids':r['dependency_source_ids'],'claim_evidence':claims,'clarification_context_evidence':prompts,'answer_strategy':strategy}
 return {**payload,'revision_id':'SFTV2-REV-'+digest(payload),'revision_digest':digest(payload),'identity_contract':'SHA256 canonical JSON payload: original ID, proposed Q/A/type, sources/deps, claim/context evidence, strategy; review/risk fields outside identity','identity_payload':payload,'original_question':r['question'],'original_answer':r['proposed_answer'],'original_question_type':r['primary_question_type'],'reason_for_revision':reason,'risk_classification_proposal':risk,'historical_exposure':r['historical_exposure'],'source_group_id':r['source_group_id'],'proposed_split_group':r['proposed_split_group'],'direct_source_lineage':r['direct_source_lineage'],'contextual_source_lineage':r['contextual_source_lineage'],'dependency_lineage':r['dependency_lineage'],'semantic_status':'UNKNOWN_NOT_AUTOMATICALLY_ASSESSED','semantic_limitations':LIMIT,'review_status':'HUMAN_REVIEW_REQUIRED','human_approved':False,'training_export_eligible':False,**dict.fromkeys(HUMAN)}

def numeric_audit(r,src):
 text=src['full_content'];items=[]
 for m in re.finditer(r'\d+(?:\.\d+)*%?',text):
  line_start=text.rfind('\n',0,m.start())+1;prefix=text[line_start:m.start()]
  structural=line_start==0 or not prefix.strip()
  kind='ARTICLE_NUMBER' if line_start==0 else 'CLAUSE_OR_LIST_NUMBER' if structural else 'LEGAL_QUANTITY'
  items.append({'token':m.group(),'start':m.start(),'end':m.end(),'kind':kind,'context':text[max(0,m.start()-28):min(len(text),m.end()+35)]})
 body=text.split('\n',1)[1];genuine=[x for x in items if x['kind']=='LEGAL_QUANTITY']
 false_reason='NUMERIC' in r['risk_reasons'] and not genuine
 scoped=r['required_evidence']+r['contextual_evidence']
 scoped_quantities=[x for x in genuine if any(b['source_span']['start']<=x['start'] and b['source_span']['end']>=x['end'] for b in scoped)]
 nd76='ND_145' in src['record_id'] and r['article_numbers']==[76]
 issues=[]
 if false_reason:issues.append('NUMERIC_STRUCTURAL_ONLY_NOT_LEGAL_QUANTITY')
 if 'NUMERIC' in r['risk_reasons'] and genuine and not scoped_quantities and r['primary_question_type']!='CLARIFICATION':issues.append('SOURCE_NUMERIC_OUTSIDE_SELECTED_ANSWER_EVIDENCE')
 if r['article_numbers']==[564] and 'EXCEPTIONS' in r['risk_reasons']:issues.append('FALSE_EXCEPTION_SUBSTRING_TRU_IN_TRUONG_HOP')
 if nd76 and r['risk_level']=='LOW':issues.append('LOW_UNDERESTIMATES_DEFINITION_ATTRIBUTE_AND_OR_REVIEW')
 reason=('Giữ HIGH: điều kiện/giới hạn, vai trò, scope và full human review; bỏ lý do đại lượng số không có bằng chứng.' if false_reason else 'Giữ risk hiện có; human review100%.')
 if nd76:reason='Đề xuất HIGH do nhiều thuộc tính, phủ định và quạt HOẶC điều hòa; mẫu quyền/nghĩa vụ còn sai type. Không có đại lượng số trong body.'
 return {'candidate_id':r['candidate_id'],'original_risk':r['risk_level'],'original_reasons':r['risk_reasons'],'numeric_scan_scope':'raw full_content; header and line-leading clause numbers separated; document numbers exist in Q/citation, not body risk detector; source-level quantities separately intersect required+contextual answer spans','numeric_tokens':items,'body_has_digit':bool(re.search(r'\d',body)),'genuine_quantities':genuine,'selected_answer_evidence_quantities':scoped_quantities,'numeric_reason_structural_only':false_reason,'issues':issues,'proposed_risk':'HIGH' if nd76 else r['risk_level'],'proposal_rationale':reason,'human_review_required':True}

# A source-specific scope checklist for all accepted lookup answers.
def scope_note(r):
 typ=r['primary_question_type'];art=r['article_numbers'][0]
 if typ=='ARTICLE_FULL':return 'Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.'
 if typ=='CLAUSE_SPECIFIC':
  return {74:'Chỉ khoản 1: giữ phần dẫn “một trong”, khoảng [10,100) và >=50%; không cần khoản 2,3 cho câu hỏi tra cứu này.',57:'Chỉ khoản 1: giữ chủ thể hiệu trưởng, mục đích tư vấn; không hỏi nội dung điều lệ tại khoản 2.',187:'Chỉ khoản 1: nhà ở chung hợp nhất và đồng ý của các chủ sở hữu; không chuyển điều kiện sang chung theo phần.',118:'Chỉ khoản 1: đủ bốn hành vi lập, lưu trữ, bàn giao, quản lý hồ sơ; không hỏi ba nhóm khác.'}[art]
 if typ=='POINT_SPECIFIC':return 'Chỉ điểm a: giữ tiêu đề Điều và phần dẫn khoản '+('1 (bên được ủy quyền); không coi điểm a là điều kiện đủ cho toàn giao dịch, khoản 2,3 không thuộc yêu cầu trích điểm.' if art==564 else '2 (nội dung chủ yếu hợp đồng); không nói đây là toàn bộ sáu nội dung, khoản 1,3 ngoài scope.')
 if typ=='MULTI_CLAUSE':return 'Khoản 1 và 2: có cả điều kiện đào tạo, 02/01 bản và đủ sáu điểm a,b,c,d,đ,e; khoản 3 về chi phí không thuộc yêu cầu.'
 if typ=='CLARIFICATION':return 'Không có kết luận pháp lý nên không gán factual coverage; thiếu câu hỏi làm rõ riêng theo nguồn.'
 return 'Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.'

def validate(review,revs,sources):
 original={r['candidate_id']:r for r in rows()};assert len(review)==len(original)==30
 assert len({r['candidate_id'] for r in review})==30
 by={r['candidate_id']:r for r in review};assert set(by)==set(original)
 protected=read(A+'pilot_holdout_protection_set.json')
 assert set(protected['original_414_ids'])<=set(protected['minimum_accepted_423_ids'])<=set(protected['protected_source_ids'])
 assert [len(protected[k]) for k in ['original_414_ids','minimum_accepted_423_ids','protected_source_ids']]==[414,423,437]
 assert not set(sources)&set(protected['protected_source_ids'])
 for r in review:
  assert all(r[k] is None for k in HUMAN) and r['review_status']=='HUMAN_REVIEW_REQUIRED'
  assert len(r['dimensions'])==16 and not r['training_export_eligible']
  o=original[r['candidate_id']]
  for k in ['source_record_ids','historical_exposure','source_group_id','proposed_split_group','direct_source_lineage','contextual_source_lineage','dependency_lineage']:assert r[k]==o[k]
 seen=set()
 for r in revs:
  cid=r['original_candidate_id'];assert cid in original and cid not in seen;seen.add(cid);o=original[cid]
  assert by[cid]['ai_proposed_decision']=='NEEDS_CORRECTION'
  assert r['original_question']==o['question'] and r['original_answer']==o['proposed_answer']
  assert r['source_record_ids']==o['source_record_ids'] and r['dependency_source_ids']==o['dependency_source_ids']==[]
  for k in ['historical_exposure','source_group_id','proposed_split_group','direct_source_lineage','contextual_source_lineage','dependency_lineage']:assert r[k]==o[k]
  assert r['revision_digest']==digest(r['identity_payload']) and r['revision_id']=='SFTV2-REV-'+r['revision_digest']
  for k,v in r['identity_payload'].items():assert r[k]==v
  assert r['proposed_question']!=o['question'] or r['proposed_answer']!=o['proposed_answer']
  assert all(r[k] is None for k in HUMAN) and not r['human_approved'] and not r['training_export_eligible']
  assert r['semantic_status']=='UNKNOWN_NOT_AUTOMATICALLY_ASSESSED'
  for claim in r['claim_evidence']:
   assert claim['claim_text'] in r['proposed_answer'] and claim['evidence']
  if not r['clarification_context_evidence']:
   body=r['proposed_answer'].split('\n\nNguồn (snapshot):',1)[0]
   assert '\n'.join(c['claim_text'] for c in r['claim_evidence'])==body,'unmapped factual answer segment'
  else:assert not r['claim_evidence'] and r['proposed_question_type']=='CLARIFICATION'
  for b in [b for c in r['claim_evidence'] for b in c['evidence']]+r['clarification_context_evidence']:
   text=sources[b['source_record_id']]['full_content'];s=b['source_span'];assert text[s['start']:s['end']]==b['quote'] and b['source_sha256']==hashlib.sha256(text.encode()).hexdigest()
   available=o['required_evidence']+o['contextual_evidence']+o['optional_evidence'];assert b['evidence_id'] in {e['evidence_id'] for e in available}
 assert seen=={r['candidate_id'] for r in review if r['ai_proposed_decision']=='NEEDS_CORRECTION'}
 return True

def build():
 rr=rows();sources=context();review=[];revs=[];risks=[];types=[]
 for i,r in enumerate(rr,1):
  rid=r['source_record_ids'][0];src=sources[rid];art=str(r['article_numbers'][0]);actor,logic,roles,limits=PROFILES[art]
  key=r['candidate_id'][6:14];spec=SPECS.get(key);risk=numeric_audit(r,src);risks.append(risk)
  type_issue=key in {'289da769','28d7619d','f9bba0f0'}
  reason=spec[4] if spec else 'Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.'
  dimensions={
   'source_identity_citation':{'finding':'MATCHED_TO_PINNED_SNAPSHOT','note':f"{r['document_numbers'][0]}, Điều {art}; citation scope {r['clause_identifiers']}, {r['point_identifiers']}; không thay official title bằng chapter/topic."},
   'question_intent':{'finding':'REFINE' if spec else 'CLEAR_LOOKUP_SCOPE','note':spec[0] if spec else r['question']},
   'question_type_correctness':{'finding':'RECLASSIFY' if type_issue else 'KEEP_ENUM_REFINE_WORDING' if spec else 'APPROPRIATE_AS_SCOPED','note':roles},
   'question_naturalness':{'finding':'REVISION_PROPOSED' if spec else 'ACCEPTABLE_DIRECT_LOOKUP','note':reason},
   'answer_relevance':{'finding':'REVISE_OR_TARGET' if spec else 'WITHIN_EXPLICIT_LOOKUP_SCOPE','note':reason},
   'answer_completeness':{'finding':'AI_SCOPE_REVIEW_NOT_GOLD','note':scope_note(r)},
   'actors_legal_subject':{'finding':'SOURCE_CHECKED_PROPOSAL','note':actor},
   'rights_obligations_permissions':{'finding':'SOURCE_CHECKED_PROPOSAL','note':roles},
   'conditions_exceptions':{'finding':'SOURCE_CHECKED_PROPOSAL','note':logic},
   'quantities_units_thresholds_deadlines':{'finding':'SOURCE_CHECKED_PROPOSAL','note':risk['genuine_quantities'] or 'Không có đại lượng số viết bằng chữ số trong nguồn; xem logic/qualitative limits. Số Điều/Khoản không phải đại lượng pháp lý.'},
   'and_or_logic':{'finding':'SOURCE_CHECKED_PROPOSAL','note':logic},
   'parent_context':{'finding':'PRESERVED_AS_SCOPED','note':scope_note(r)},
   'unsupported_additions':{'finding':'NONE_IDENTIFIED_IN_ORIGINAL_EXTRACT_OR_NONDETERMINATIVE_CLARIFICATION','note':limits+' Không suy legal relevance từ exact quote.'},
   'required_dependencies':{'finding':'NO_NEW_EXTERNAL_DEPENDENCY_FOR_DECLARED_SCOPE','note':limits+' Các yêu cầu bổ sung ngoài scope phải DEFER/expert; không đã xác minh mọi cross-reference.'},
   'redundancy_training_usefulness':{'finding':'RESEARCHER_DECISION_REQUIRED','note':'Tra cứu toàn Điều và phần nhỏ có mục tiêu khác. Specialized cùng answer xem pair audit; không tính revision và original thành hai mẫu đã duyệt.'},
   'snapshot_only_compliance':{'finding':'SNAPSHOT_ONLY','note':'Không tuyên bố đang có hiệu lực; không thêm nguồn mới, không tự truy cập CSDL luật.'}}
  result={'item_number':i,'candidate_id':r['candidate_id'],'original_question':r['question'],'original_answer':r['proposed_answer'],'original_question_type':r['primary_question_type'],'ai_proposed_decision':'NEEDS_CORRECTION' if spec else 'ACCEPT_AS_SCOPED','ai_proposed_rationale':reason,'dimensions':dimensions,'risk_classification_proposal':risk,'review_status':'HUMAN_REVIEW_REQUIRED','training_export_eligible':False,'semantic_limitations':LIMIT,**dict.fromkeys(HUMAN)}
  for k in ['source_record_ids','historical_exposure','source_group_id','proposed_split_group','direct_source_lineage','contextual_source_lineage','dependency_lineage']:result[k]=r[k]
  review.append(result)
  if spec:revs.append(revision(r,src,spec,risk))
  types.append({'candidate_id':r['candidate_id'],'original_type':r['primary_question_type'],'semantic_type_issue':type_issue,'proposed_type':spec[1] if spec else r['primary_question_type'],'role_analysis':roles,'proposed_question':spec[0] if spec else r['question'],'rationale':reason})
 validate(review,revs,sources)
 raw=Counter(r['proposed_answer'] for r in rr);normalized=Counter(norm(r['proposed_answer']) for r in rr)
 pairs=[]
 for x,y in combinations(rr,2):
  same=norm(x['proposed_answer'])==norm(y['proposed_answer']);shared=x['source_record_ids']==y['source_record_ids']
  if not (same or shared):continue
  ts={x['primary_question_type'],y['primary_question_type']};arts=x['article_numbers']
  if ts=={'CLARIFICATION'}:cat='GENERIC_CLARIFICATION_DUPLICATION';note='Cùng chuỗi dù khác nguồn; cần câu làm rõ riêng.'
  elif 'CLARIFICATION' in ts:cat='LEGITIMATE_DIFFERENT_INTENT';note='Hỏi làm rõ khác mục tiêu tra cứu; không coi same-source là duplicate.'
  elif not same:cat='LEGITIMATE_DIFFERENT_INTENT';note='Phạm vi toàn Điều/khoản/điểm khác nhau, nội dung chọn lọc khác.'
  elif shared and 'ND_145' in x['source_record_ids'][0] and arts==[76]:cat='SAME_INTENT_REWORDING';note='Nhãn quyền/nghĩa vụ sai; sau reclassify đều tra cứu định nghĩa, cân nhắc chọn một.'
  elif shared and arts==[346]:cat='REQUIRES_RESEARCHER_DECISION';note='Định nghĩa rất ngắn, quyền và điều kiện gắn nhau; cùng answer có thể cần thiết, cân nhắc tính đa dạng.'
  elif shared and arts==[77]:cat='LEGITIMATE_DIFFERENT_INTENT';note='Toàn Điều chỉ một câu nghĩa vụ; câu hỏi chuyên biệt hỏi đủ số bản/thời hạn/nơi nhận nên cùng đáp án cần thiết, sửa câu hỏi chứ không diễn giải cho khác chuỗi.'
  elif ts & {'RIGHTS_AND_OBLIGATIONS','EXCEPTIONS'}:cat='DIFFERENT_INTENT_UNNECESSARILY_IDENTICAL_ANSWER';note='Mục tiêu specialized chưa rõ hoặc sai type; đề xuất nhắm chủ thể/chức năng/điều kiện thay vì quote toàn Điều mặc định.'
  else:cat='LEGITIMATE_DIFFERENT_INTENT';note='Câu hỏi specialized cần đủ các trường hợp; toàn nguồn ngắn phù hợp mục tiêu. Không xóa vì cùng answer.'
  pairs.append({'a':x['candidate_id'],'b':y['candidate_id'],'same_raw_answer':x['proposed_answer']==y['proposed_answer'],'same_normalized_answer':same,'same_source':shared,'category':cat,'ai_rationale':note,'human_decision':None})
 full=[r['candidate_id'] for r in rr if r['proposed_answer'].split('\n\nNguồn (snapshot):',1)[0]==sources[r['source_record_ids'][0]]['full_content']]
 stats={'original_candidates':len(rr),'ai_reviewed':len(review),'coverage_percent':100*len(review)/len(rr),'decisions':dict(Counter(r['ai_proposed_decision'] for r in review)),'question_type_issues':sum(t['semantic_type_issue'] for t in types),'answer_redundancy_issue_pairs':sum(p['same_normalized_answer'] and p['category']!='LEGITIMATE_DIFFERENT_INTENT' for p in pairs),'risk_issue_candidates':sum(bool(r['issues']) for r in risks),'numeric_structural_only_candidates':sum(r['numeric_reason_structural_only'] for r in risks),'risk_upgrade_proposals':sum(r['original_risk']!=r['proposed_risk'] for r in risks),'revision_proposals':len(revs)}
 red={'normalization':'raw exact Unicode strings separately; normalized=NFC + casefold + collapse whitespace, citation retained; full-source count strips only final snapshot citation, no whitespace normalization','actual_pairs':len(rr),'distinct_raw_answer_strings':len(raw),'distinct_normalized_answer_strings':len(normalized),'repeated_raw_occurrences_beyond_first':sum(n-1 for n in raw.values()),'shared_raw_answer_pairs':sum(n*(n-1)//2 for n in raw.values()),'shared_normalized_answer_pairs':sum(n*(n-1)//2 for n in normalized.values()),'full_source_answer_count':len(full),'full_source_candidate_ids':full,'full_source_denominator':len(rr),'all_unordered_pair_denominator':len(rr)*(len(rr)-1)//2,'same_source_or_same_answer_pairs':pairs,'categories_by_pair':dict(Counter(p['category'] for p in pairs)),'issue_pair_definition':'same normalized answer AND category other than LEGITIMATE_DIFFERENT_INTENT; pairs, not candidate count or rejected samples','preliminary_numbers_comparison':{'reference_only':{'actual_pairs':30,'distinct_raw_answer_strings':19,'repeated_raw_occurrences_beyond_first':11,'shared_normalized_answer_pairs':13,'full_source_answer_count':20},'not_expected_assertions':True},'automatic_deletions':0,'semantic_duplicate_detection':'NOT_VERIFIED'}
 red['preliminary_numbers_comparison']['differences']={k:{'reference':v,'actual':red[k]} for k,v in red['preliminary_numbers_comparison']['reference_only'].items() if red[k]!=v}
 def jlines(xs):return ''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in xs).encode()
 out={D+'pilot_ai_review_results.jsonl':jlines(review),D+'pilot_revision_proposals.jsonl':jlines(revs),D+'question_type_audit.json':encode({'items':types,'issues':stats['question_type_issues'],'schema_enum_changed':False,'method':'source-first manual AI semantic review, lexical cues insufficient'}),D+'answer_redundancy_audit.json':encode(red),D+'risk_classification_audit.json':encode({'items':risks,'original_counts':dict(Counter(r['original_risk'] for r in risks)),'proposed_counts':dict(Counter(r['proposed_risk'] for r in risks)),'issue_candidates':stats['risk_issue_candidates'],'scope':'No original risk rewritten; no downgrades or reduced human review.'}),D+'review_decision_proposals.json':encode({'statistics':stats,'items':[{'candidate_id':r['candidate_id'],'ai_proposed_decision':r['ai_proposed_decision'],'ai_proposed_rationale':r['ai_proposed_rationale'],**dict.fromkeys(HUMAN)} for r in review],'advisory_comparison':'Independently reached 18/12 after actual source review; previous advisory supplied no per-ID map, so per-ID agreement cannot be established. This is not human approval.','human_approved_items':0,'training_export':'BLOCKED'})}
 # Compact packet groups by source: raw source once per group, linked from each card.
 packet=['# 6.29B — Phiếu đọc và quyết định','AI hỗ trợ; SNAPSHOT_ONLY / CANDIDATE_ONLY. Chưa có mẫu được duyệt. Không dùng làm training input.','Đọc nguồn nguyên văn đầu mỗi nhóm trước từng Q/A; đề xuất sửa là lựa chọn thay thế, không cộng thêm mẫu. Các spans/lineage nằm trong JSONL; người nghiên cứu ghi quyết định thật ở CSV, không suy AI ACCEPT là đã duyệt.','Quyết định: ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW. Mọi quyết định cần lý do, danh tính, thời gian thực tế theo workflow.']
 before=['# 6.29B — Câu hỏi và đáp án trước/sau',LIMIT]
 revmap={r['original_candidate_id']:r for r in revs}
 for g,(rid,src) in enumerate(sorted(sources.items()),1):
  packet.extend([f'<a id="source-{g}"></a>',f'## Nguồn {g}: {rid}','```text',src['full_content'],'```'])
  for r in review:
   if r['source_record_ids']!=[rid]:continue
   cid=r['candidate_id'];rv=revmap.get(cid)
   packet.extend([f"### Mẫu {r['item_number']:02d} — {cid}",f"Nguồn nguyên văn: [nhóm {g}](#source-{g}).",'**Câu hỏi gốc**',r['original_question'],'**Câu trả lời gốc**',r['original_answer'],'**Đánh giá AI — '+r['ai_proposed_decision']+'**',r['ai_proposed_rationale'],scope_note(next(x for x in rr if x['candidate_id']==cid))])
   if rv:packet.extend(['**Đề xuất câu hỏi**',rv['proposed_question'],'**Đề xuất câu trả lời**',rv['proposed_answer'],f"Type đề xuất: {rv['proposed_question_type']}. Revision: {rv['revision_id']}. {LIMIT}"])
   else:packet.append('**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.')
   packet.extend(['**Điểm cần giữ:** '+PROFILES[str(next(x for x in rr if x['candidate_id']==cid)['article_numbers'][0])][1],'**Giới hạn:** '+PROFILES[str(next(x for x in rr if x['candidate_id']==cid)['article_numbers'][0])][3],'**Quyết định người nghiên cứu:** ______','**Lý do / sửa thêm:** ______','**Người duyệt / thời gian:** ______'])
 for rv in revs:before.extend(['## '+rv['original_candidate_id'],'**Type:** '+rv['original_question_type']+' → '+rv['proposed_question_type'],'**Câu hỏi trước**',rv['original_question'],'**Đáp án trước**',rv['original_answer'],'**Câu hỏi sau — đề xuất**',rv['proposed_question'],'**Đáp án sau — đề xuất**',rv['proposed_answer'],'**Lý do**',rv['reason_for_revision'],'**Claim spans**','```json',json.dumps(rv['claim_evidence'] or rv['clarification_context_evidence'],ensure_ascii=False,indent=2),'```'])
 out[DOC+'human_review_packet_compact.md']=('\n\n'.join(packet)+'\n').encode()
 out[DOC+'question_answer_before_after.md']=('\n\n'.join(before)+'\n').encode()
 buf=io.StringIO(newline='');writer=csv.DictWriter(buf,fieldnames=['item_number','candidate_id','revision_id','ai_proposed_decision','ai_proposed_rationale']+HUMAN,lineterminator='\n');writer.writeheader()
 for r in review:writer.writerow({k:(revmap.get(r['candidate_id'],{}).get('revision_id','') if k=='revision_id' else r.get(k,'')) for k in writer.fieldnames})
 out[DOC+'human_review_checklist.csv']=buf.getvalue().encode()
 report=f'''# 6.29B — AI-assisted content review

SNAPSHOT_ONLY / CANDIDATE_ONLY; review {len(review)}/{len(rr)} actual pairs sau khi đọc nguyên văn 11 nguồn. Source-first AI analysis không phải human/expert approval hoặc kiểm chứng luật hiện hành.

## Kết quả

```json
{json.dumps(stats,ensure_ascii=False,indent=2)}
```

## Câu hỏi, scope và đáp án

Giữ 11 ARTICLE_FULL, 4 CLAUSE_SPECIFIC, 2 POINT_SPECIFIC, 1 MULTI_CLAUSE cho mục tiêu tra cứu giới hạn. Đã đối chiếu các thành phần được hỏi, phần dẫn cha và nội dung cuối; không coi extractive accuracy tự chứng minh relevance, completeness hoặc usefulness. 12 đề xuất sửa có lý do theo từng actual ID, không sinh thêm mẫu/nguồn. Hai câu BLDS346 có thể dùng chung định nghĩa ngắn nhưng cần researcher quyết định giá trị đa dạng; không buộc diễn giải lại chỉ để khác chuỗi.

Ba type cần đổi: Giáo dục57 RIGHTS → CLAUSE_SPECIFIC (chủ thể thành lập/chức năng); BLDS564 EXCEPTIONS → CONDITIONS; NĐ145/76 RIGHTS → ARTICLE_FULL (định nghĩa). BLDS346 RIGHTS/CONDITIONS giữ enum nhưng hỏi rõ chủ thể/quyền có điều kiện, không suy thêm mọi nghĩa vụ. LAB77 giữ nghĩa vụ gửi, đủ 10 ngày từ ký, 01 bản và đúng cơ quan nhận. NĐ145/76 không suy nghĩa vụ bố trí phòng từ định nghĩa; sau sửa vẫn gần cùng intent ARTICLE_FULL, researcher có thể chỉ chọn một.

BLDS564 false exception do regex `trừ` match trong `trường hợp` (`docs/task73_remediation/v2/task629a/sft_candidate_v2.py:78–83`); không có mệnh đề ngoại lệ. Không diễn giải quyền cho phép thành ngoại lệ. EDU57 khoản2 dẫn điều lệ: chỉ nêu nơi quy định, không trả lời nội dung điều lệ chưa có. Không thêm dependency để mở rộng scope.

Đáp án sửa targeted hoặc extractive khi toàn nguồn ngắn/cần thiết. Riêng BLDS564 và NĐ81/17 có AI-proposed paraphrase với mỗi factual claim gắn exact source span. Toàn bộ revision semantic UNKNOWN_NOT_AUTOMATICALLY_ASSESSED; không sửa validator/extractive contract6.29A. Clarification có context spans cho thiết kế prompt, không gán factual legal coverage; ba câu không kết luận cá nhân hoặc yêu cầu PII không cần thiết.

## Redundancy — denominator độc lập

Raw exact: {len(raw)} chuỗi khác nhau / {len(rr)} đáp án; {red['repeated_raw_occurrences_beyond_first']} occurrences sau lần đầu; {red['shared_raw_answer_pairs']} unordered exact-answer pairs / {red['all_unordered_pair_denominator']} possible pairs. Normalized NFC/casefold/collapse-whitespace giữ citation: {red['shared_normalized_answer_pairs']} pairs; không gọi đó là semantic duplicates. {len(full)}/{len(rr)} đáp án có body bằng toàn raw source sau bỏ đúng suffix citation. Kết quả provisional comparison: {red['preliminary_numbers_comparison']['differences'] or 'khớp; không dùng làm expected assertion'}.

Pair audit gồm same-source hoặc shared-answer; từng pair được phân loại và giải thích. {stats['answer_redundancy_issue_pairs']} issue pairs là ưu tiên researcher xem xét, không phải số mẫu lỗi hoặc phải xóa. Cùng nguồn/cùng đáp án có thể hợp lý cho ngưỡng toàn bộ, định nghĩa ngắn hoặc intent tra cứu khác. Generic clarification cần sửa; không tự xóa candidate.

## Risk

Original {dict(Counter(r['original_risk'] for r in risks))}; {stats['numeric_structural_only_candidates']} candidates có lý do NUMERIC chỉ do số thứ tự khoản/list, không có đại lượng số body. Số Điều header, số hiệu trong Q/citation được phân loại riêng; detector A chỉ xét body nên chúng không phải nguyên nhân kích hoạt body NUMERIC. BLDS564 false EXCEPTIONS cũng cần bỏ lý do. Point-specific LAB62 khoản2 điểm a thừa kế NUMERIC từ 02/01 bản ở khoản1 ngoài required/contextual answer spans; risk audit ghi riêng source-level và selected-evidence quantities. Đây là vấn đề scope của lý do risk, không tự hạ HIGH. LEGAL_QUANTITY thực sự chỉ ở LAB62 (02/01 bản), LAB77 (10 ngày/01 bản), ND145/74 (số lao động/tỷ lệ). Không có chữ số không đồng nghĩa không có điều kiện định tính. Không hạ risk: HIGH cũ giữ HIGH theo lý do scope/conditions/role; đề xuất nâng hai ND145/76 LOW lên HIGH do chuỗi thuộc tính/AND-OR và type. EDU106 LOW giữ LOW. Review100% bất kể risk.

## So với advisory 18 giữ / 12 sửa

Độc lập đạt cùng tổng18/12, không dùng nó làm quota. Không có mapping per-ID của advisory nên không khẳng định từng ID đồng ý/khác. Mỗi kết luận có rationale tại review JSONL/packet. Không ép ND74/ND17 có answer khác chỉ vì cùng full quote; chuyên biệt hóa câu hỏi và giữ các điều kiện cần. Chỉ sửa paraphrase trong artifact đề xuất, không biến thành sample approved.

## Lineage và ranh giới

Giữ original414 ⊆ accepted423 ⊆ effective437, 11 primary IDs và dependency IDs rỗng. Mọi proposal chỉ dẫn đến source/evidence hiện có; nguồn, span, fingerprint, historical exposure và source-component split proposal giữ nguyên; không assigned split. Semantic leakage UNVERIFIED, historical train/validation exposure không bị xóa. Nếu reviewer cần giải quyết ngoài scope hoặc tranh luận pháp lý, dùng DEFER/NEEDS_EXPERT_REVIEW. Không sửa closure/gate/registry/corpus/index/Adapter, không truy cập Drive/Colab, không train.

AI ACCEPT_AS_SCOPED chỉ là đề xuất. Cả original lẫn revision vẫn HUMAN_REVIEW_REQUIRED; không cộng thành hai approved samples. HUMAN APPROVED ITEMS0; EXPERT/INDEPENDENT BENCHMARK PENDING; GOLD DATA READY NO; TRAINING EXPORT BLOCKED. Authenticated review/release workflow D.3 vẫn áp dụng; CSV tick không tự mở gate.
'''
 out[DOC+'pilot_content_review_report.md']=report.encode()
 out[DOC+'START_HERE.md']=('''# 6.29B — Chờ người nghiên cứu quyết định

AI đã review 30/30 cặp theo snapshot; chưa có phê duyệt.

1. Đọc [packet theo 11 nguồn](human_review_packet_compact.md): nguồn nguyên văn một lần mỗi nhóm, từng câu hỏi/đáp án gốc, nhận xét và đề xuất sửa.
2. So sánh [12 đề xuất trước/sau](question_answer_before_after.md), đọc claim spans khi có diễn giải.
3. Ghi quyết định thật vào [checklist](human_review_checklist.csv). AI decision tách riêng bốn ô human đang trống; không coi AI ACCEPT là duyệt. Nếu giữ revision thì chọn thay original, không cộng cả hai.
4. Xem [báo cáo](pilot_content_review_report.md), [verification](verification.json), [test log](test_results.txt).

Data/lineage ở `data_pipeline/data/v2/sft/task629b/`. Manifest pin preexisting snapshot, source artifacts và các outputs; verification không tự hash chính nó. Không trainer input, không train/validation export.

Reproduce read-only: `python3 -B docs/task73_remediation/v2/task629b/build_review_packet.py --reproduce`
Tests: `python3 -B -m unittest discover -s docs/task73_remediation/v2/task629b -p test_review_packet.py -v`

Gate vẫn BLOCKED. HUMAN/EXPERT/INDEPENDENT BENCHMARK PENDING. Dừng tại6.29B, chưa6.30/Colab/fine-tuning.
''').encode()
 return out,stats

def safe_write(path,data):
 assert path.startswith(D) or path.startswith(DOC)
 p=ROOT/path;assert not p.is_symlink()
 assert any(p.resolve().is_relative_to((ROOT/prefix).resolve()) for prefix in [D,DOC]),'namespace traversal'
 for parent in p.parents:
  if parent==ROOT:break
  assert not parent.is_symlink()
 fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o644)
 with os.fdopen(fd,'wb') as f:f.write(data)
def main():
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--reproduce',action='store_true');args=ap.parse_args()
 out,stats=build()
 if args.write:
  snap=read(DOC+'pre_task_snapshot.json')['snapshot']
  for p,h in snap.items():assert sha(p)==h,p
  assert all(not (ROOT/p).exists() for p in out),'fresh-only destination exists'
  for p,b in out.items():safe_write(p,b)
 if args.reproduce:
  for p,b in out.items():assert (ROOT/p).read_bytes()==b,p
 print(json.dumps({'status':'PASS','deterministic_artifacts':len(out),'statistics':stats},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
