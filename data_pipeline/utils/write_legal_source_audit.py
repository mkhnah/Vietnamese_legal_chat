#!/usr/bin/env python3
"""Render the dated audit from measured checks and manually reviewed evidence.

Findings are a 2026-10-26 review snapshot, not reusable legal ground truth.
Never modifies original metadata, raw files, parsed articles, chunks or tests.
"""
import collections
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data_pipeline/data'
OUT = DATA / 'audit'
DATE = '2026-10-26'


def main():
    meta = json.loads((DATA / 'law_metadata.json').read_text())
    bynum = {m['document_number']: m for m in meta}
    lineage = json.loads((OUT / 'lineage_checks.json').read_text())
    screen = json.loads((OUT / 'article_screening_summary.json').read_text())
    test_log_name = 'existing_tests.log'
    test_summary = '190 passed in 115.42s'
    final_log = OUT / 'existing_tests_final.log'
    if final_log.exists():
        result = re.search(r'\b(\d+ passed in [\d.]+s)', final_log.read_text())
        if result:
            test_log_name = final_log.name
            test_summary = result[1]
    downloads = json.loads((OUT / 'source_download_manifest.json').read_text())
    attachments = json.loads((OUT / 'attachment_download_manifest.json').read_text())
    stats = {r['document_number']: r for r in lineage['documents']}
    screened = {r['document_number']: r for r in screen['per_document']}
    official = {r['document_number']: r for r in downloads if r['label'].endswith('_official')}
    official_metadata = {}
    for m in meta:
        n = m['document_number']
        page = ROOT / official[n]['response_file']
        text = page.with_suffix('.txt').read_text()
        def value(label):
            marker = label + '\n'
            return text.split(marker, 1)[1].split('\n', 1)[0].strip() if marker in text else None
        title = None
        if 'Trích yếu\n' in text:
            title = text.split('Trích yếu\n', 1)[1].split('\nTài liệu đính kèm', 1)[0].strip()
        if n == '2699/QĐ-BCT':
            official_metadata[n] = {'document_number':n, 'full_title':'Quyết định quy định về giá bán điện',
                'issue_date':'11/10/2024', 'effective_date_on_landing_page':'11/10/2024',
                'issuing_authority':'Bộ Công Thương', 'document_type_on_landing_page':'Quyết định'}
        else:
            official_metadata[n] = {'document_number':value('Số ký hiệu'), 'full_title':title,
                'issue_date':value('Ngày ban hành'), 'effective_date_on_landing_page':value('Ngày có hiệu lực'),
                'issuing_authority':value('Cơ quan ban hành'),
                'document_type_on_landing_page':value('Loại văn bản')}
    pdfs = collections.defaultdict(list)
    for r in attachments:
        pdfs[r['document_number']].append(r)
    findings = []

    def add(code, severity, number, location, existing, expected, evidence, impact, fix, url=None):
        m = bynum.get(number)
        findings.append({'finding_id': code, 'severity': severity, 'document_number': number,
            'document_title': m['title'] if m else 'Toàn corpus / quy trình',
            'location': location, 'affected_file': m['file_raw_path'] if m else 'data_pipeline/data/',
            'existing_content': existing, 'official_comparison': expected,
            'source_url': url or (official[number]['requested_url'] if m else ''),
            'local_evidence': evidence, 'impact': impact, 'proposed_fix': fix,
            'checked_date': DATE, 'finding_status': 'CONFIRMED_IN_SCOPE'})

    add('LSA-001', 'CRITICAL', '08/2021/TT-BGDĐT', 'Raw Điều 9 khoản 1 a,b; JSONL/chunk art9',
        'Giới hạn tuyệt đối tối thiểu 10, tối đa 30 tín chỉ; ghi Điều 9 là Đăng ký học tập.',
        'Quy chế: Điều 7 khoản 4 a,b quy định giới hạn 2/3 và 3/2 khối lượng trung bình theo kế hoạch chuẩn. Điều 9 là Đánh giá và tính điểm học phần.',
        'sources/TT_08_2021_TT_BGDDT_attachment_1.pdf trang vật lý 8–10; review_pages/*page8.png; generator_literal_matches trong lineage_checks.json',
        'Chatbot có thể kết luận sai về quyền đăng ký học và dẫn sai Điều.',
        'Cách ly 4 chunk; tạo bản raw sửa riêng từ PDF gồm Thông tư và Quy chế; đánh số theo phạm vi văn bản con.')
    add('LSA-002', 'HIGH', '08/2021/TT-BGDĐT', 'Toàn văn; Điều 10,11,23 trong raw',
        'Chỉ có các Điều 9,10,11,23; Điều 23 tự gắn nhãn Hiệu lực thi hành; không phân biệt thân Thông tư/Quy chế.',
        'Thân Thông tư có 3 Điều; Quy chế có 22 Điều. Thiếu 3 Điều thân và các Điều 1–8,12–22 Quy chế; Điều 23 Quy chế không tồn tại. Các Điều 10,11 cũng bị rút gọn/đặt lại tiêu đề.',
        'sources/TT_08_2021_TT_BGDDT_attachment_1.pdf trang 1–22; article_source_comparisons.csv; nguyên văn raw 1.953 bytes',
        'Thiếu điều kiện, ngoại lệ và căn cứ; corpus không phải toàn văn.',
        'Lưu đủ 25 Điều với document_component_id; giữ thư đính chính 2684/BGDĐT-GDĐH ngày 05/06/2024 như quan hệ phiên bản riêng.')
    add('LSA-003', 'CRITICAL', '2699/QĐ-BCT', 'Raw Điều 1–2, chữ ký và phụ lục; 2 chunk tương ứng',
        'Tự viết Điều 1 thành bảng sáu bậc; thêm điều kiện hợp đồng thuê dưới 12 tháng; Điều 2 là tổ chức thực hiện; ghi Nguyễn Hồng Diên ký.',
        'PDF có 4 Điều và phụ lục: Điều 1 ban hành phụ lục, Điều 2 giá bình quân 2.103,1159 đồng/kWh, Điều 3 thời gian áp dụng, Điều 4 trách nhiệm; ký thay Bộ trưởng là Trương Thanh Hoài. Điều kiện thuê trọ không phải nội dung Điều 1 quyết định này.',
        'sources/QD_2699_QD_BCT_attachment_1.pdf trang 2–8; review_pages/*page2.png; raw khớp literal trong collect_scoped_laws.py',
        'Gán quy tắc của văn bản khác cho quyết định; nguồn dẫn và cấu trúc pháp lý sai.',
        'Cách ly 2 chunk và dựng bản sửa riêng gồm đủ 4 Điều/phụ lục; không tự đưa quy tắc thuê trọ vào văn bản nguồn.')
    add('LSA-004', 'CRITICAL', '27/2023/QH15', 'Điều 2 khoản 20–24; JSONL full_content và chunk art2',
        'JSONL dừng ở nhãn 20.; các định nghĩa còn lại nằm ngoài Điều, trong node PART giả.',
        'PDF còn đầy đủ định nghĩa phần sở hữu riêng/chung, thuê mua, nhà có sẵn, nhà hình thành trong tương lai; khoản 22 có giới hạn trả trước không quá 50%. Raw/cleaned vẫn giữ chúng.',
        'sources/LUAT_27_2023_QH15_attachment_1.pdf trang 3; review_pages/*page3.png; 02_cleaned/housing/27_2023_QH15_Luat_Nha_O.txt dòng 45–57; lineage_checks.json',
        'Mất định nghĩa và giới hạn có ý nghĩa về quyền sở hữu/thuê mua khi RAG truy xuất Điều 2.',
        'Sửa regex PART có kiểm tra tiêu đề; phục hồi khoản 20–24 từ raw; xuất lại AST/JSONL/chunk sang bản riêng rồi đối chiếu có thứ tự.')
    add('LSA-005', 'CRITICAL', '81/2021/NĐ-CP', 'Điều 20: cuối khoản 2 b và khoản 3–11',
        'full_content chỉ có khoản 1 và khoản 2 a,b. Câu bắt đầu Phần còn lại trở thành PART; các khoản 3–11 đi vào node đó.',
        'PDF giữ phần người học phải đóng, cơ chế cấp trực tiếp, các trường hợp không áp dụng, thời gian cấp bù, mức hỗ trợ 150.000 đồng/học sinh/tháng và quyền truy lĩnh.',
        'sources/ND_81_2021_ND_CP_attachment_1.pdf trang 25–26; review_pages/*page26.png; 02_cleaned/education/81_2021_ND_CP_Hoc_Phi.txt dòng 208; parsed_legal_articles.jsonl Điều 20',
        'RAG bỏ mất ngoại lệ, đối tượng, thời hạn và số tiền hỗ trợ; dễ trả lời sai quyền lợi.',
        'Khôi phục toàn bộ khoản 2 b–11; kiểm tra nội dung đầy đủ theo thứ tự và số lần xuất hiện, không chỉ tập từ.')
    add('LSA-006', 'MEDIUM', '27/2023/QH15', 'Metadata part/context_path/chunk_header Điều 3–198',
        '196 bản ghi Điều và 254 chunk nhận Phần sở hữu chung... làm tổ tiên giả.',
        'Đây là nội dung định nghĩa trong Điều 2; không phải Phần của Luật.',
        'lineage_checks.json: suspicious_structure_nodes và false_part_article_contexts; chunk JSONL',
        'Header nhiễu và sai phân cấp; sai bộ lọc ngữ cảnh và citation lineage.',
        'Tạo lại ngữ cảnh từ cấu trúc hợp lệ; không dùng câu nội dung làm tiêu đề Phần.')
    add('LSA-007', 'MEDIUM', '81/2021/NĐ-CP', 'Metadata part/context_path/chunk_header Điều 21–33',
        '13 bản ghi Điều và 21 chunk nhận Phần còn lại người học phải đóng... làm Phần.',
        'Câu này thuộc Điều 20 khoản 2 b, không phải một cấp cấu trúc.',
        'lineage_checks.json; chunk JSONL có part dài hơn 80 ký tự',
        'Ngữ cảnh truy xuất sai và định danh record phình theo nội dung khoản.',
        'Sửa parser và tái tạo tổ tiên; bổ sung kiểm tra phủ định với câu bắt đầu bằng Phần.')
    for code, number, content, source in [
        ('LSA-008','74/2024/NĐ-CP','Danh mục địa bàn vùng I–IV','ND_74_2024_ND_CP_attachment_1.pdf trang 5–9'),
        ('LSA-009','81/2021/NĐ-CP','Các phụ lục I–X, gồm biểu mẫu đề nghị/xác nhận và tổng hợp','ND_81_2021_ND_CP_attachment_1.pdf trang 34–48'),
        ('LSA-010','10/2016/TT-BGDĐT','Phụ lục Một số nội dung vi phạm và khung xử lý kỷ luật sinh viên','TT_10_2016_TT_BGDDT_attachment_1.pdf trang 17–19')]:
        add(code, 'HIGH', number, 'Phụ lục bị thiếu ngay ở 01_raw',
            'Raw kết thúc ở phần thân/quy chế, không chứa phụ lục thực tế của PDF.',
            content + ' có trong bản chính thức.', 'sources/' + source,
            'Thiếu căn cứ xác định vùng lương, hồ sơ hoặc mức xử lý; không thể gọi raw là toàn văn.',
            'Thu thập phụ lục vào bản sửa riêng; giữ cấu trúc bảng và ánh xạ tới văn bản mẹ.')
    for code, number, content, source in [
        ('LSA-011','38/2022/NĐ-CP','Danh mục vùng lương: raw/cleaned có nhưng không xuất thành chunk.','ND_38_2022_ND_CP_attachment_1.pdf trang 4–8'),
        ('LSA-012','145/2020/NĐ-CP','Các danh mục không có Điều như nghề cho thuê lại lao động và nơi không được đình công; các chuỗi Phiên dịch/Biên dịch/Tốc ký và Công ty Điều hành đường ống Tây Nam có trong raw nhưng vắng khỏi toàn bộ chunk của nghị định.','ND_145_2020_ND_CP_attachment_1.pdf các Phụ lục II,VI')]:
        add(code, 'HIGH', number, 'Phụ lục không có cấu trúc Điều tại bước export', content,
            'Phụ lục là nội dung đi kèm văn bản chính thức, cần được truy xuất nếu corpus tuyên bố toàn văn.',
            'sources/' + source + '; kiểm tra raw so với legal_chunks.jsonl',
            'RAG mất nội dung quy phạm mặc dù số Điều và vocabulary recall của các Điều đều đạt.',
            'Thêm loại record annex/table/form thay vì chỉ xuất ARTICLE; đo coverage trên toàn nội dung quy phạm.')
    status_rows = [
        ('LSA-013','74/2024/NĐ-CP','Còn hiệu lực; mô tả mới nhất.','Nghị định 293/2025/NĐ-CP Điều 5: có hiệu lực 01/01/2026, Nghị định 74 hết hiệu lực từ thời điểm đó.','status_293_2025_pdf_1.ocr.txt','https://vanban.chinhphu.vn/?pageid=27160&docid=215832'),
        ('LSA-014','81/2021/NĐ-CP','Được sửa đổi, bổ sung; chỉ liên kết Nghị định 97.','Nghị định 238/2025/NĐ-CP Điều 29 khoản 1 thay thế từ 03/09/2025.','status_238_2025_pdf_1.ocr.txt trang 28','https://vanban.chinhphu.vn/?pageid=27160&docid=215169'),
        ('LSA-015','97/2023/NĐ-CP','Còn hiệu lực.','Nghị định 238/2025/NĐ-CP Điều 29 khoản 1 thay thế cả Nghị định 97 từ 03/09/2025.','status_238_2025_pdf_1.ocr.txt trang 28','https://vanban.chinhphu.vn/?pageid=27160&docid=215169'),
        ('LSA-016','25/2018/TT-BCT','Còn hiệu lực; amended_by=null.','Thông tư 60/2025/TT-BCT Điều 21 khoản 2 b quy định hết hiệu lực từ 02/12/2025, cần xét chuyển tiếp Điều 20.','status_60_2025_pdf_1.ocr.txt trang 20–21','https://vanban.chinhphu.vn/?pageid=27160&docid=216125'),
        ('LSA-017','2699/QĐ-BCT','Biểu giá hiện hành; Còn hiệu lực.','Quyết định 1279/QĐ-BCT ngày 09/05/2025 quy định giá mới áp dụng từ 10/05/2025. Không thể dùng biểu 2699 làm biểu hiện hành vào ngày kiểm toán. Không suy diễn rằng PDF 1279 tự chứng minh toàn bộ chuỗi giá đến 26/10/2026.','status_1279_2025_pdf_1.ocr.txt trang 1–2','https://vanban.chinhphu.vn/?pageid=27160&docid=213617'),
        ('LSA-018','12/2022/NĐ-CP','Còn hiệu lực; amended_by=null.','Nghị định 283/2026/NĐ-CP Điều 66 khoản 1,4 có hiệu lực 10/09/2026 và quy định Nghị định 12 hết hiệu lực; phải xét Điều 67 chuyển tiếp.','status_283_2026_pdf_1.ocr.txt trang 99–100','https://vanban.chinhphu.vn/?pageid=27160&docid=218871'),
        ('LSA-019','34/2018/QH14','Còn hiệu lực, chưa có quan hệ thay thế.','Luật 125/2025/QH15 Điều 45 khoản 3 quy định Luật Giáo dục đại học 08/2012 đã sửa đổi, gồm Luật 34/2018, hết hiệu lực từ 01/01/2026, trừ chuyển tiếp Điều 46. Cần mô hình quan hệ thay thế và áp dụng chuyển tiếp, không coi bản 2018 là khung hiện hành đầy đủ.','status_125_2025_pdf_1.ocr.txt trang 24–25','https://vanban.chinhphu.vn/?pageid=27160&docid=216506'),
        ('LSA-020','43/2019/QH14','amended_by=null, dùng nguyên văn 2019 với nhãn Còn hiệu lực.','Luật 123/2025/QH15 sửa đổi nhiều Điều; Điều 2 quy định hiệu lực từ 01/01/2026 với một số khoản từ 01/07/2026. Metadata không thể biểu thị bản gốc là bản đã cập nhật.','status_123_2025_pdf_1.ocr.txt','https://vanban.chinhphu.vn/?pageid=27160&docid=216504'),
    ]
    for code, number, before, after, evidence, url in status_rows:
        add(code, 'HIGH', number, 'status/amended_by; các chunk kế thừa status', before, after,
            'sources/' + evidence, 'Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.',
            'Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.', url)
    for code, number, url, description in [
        ('LSA-021','45/2019/QH14','https://vbpl.moj.gov.vn/TW/Pages/vbpq-thuoctinh.aspx?ItemID=139264&Keyword=', 'CSDL ghi Hết hiệu lực một phần.'),
        ('LSA-022','145/2020/NĐ-CP','https://vbpl.moj.gov.vn/bolaodong/Pages/vbpq-thuoctinh.aspx?ItemID=152668&Keyword=&dvid=318', 'CSDL liệt kê sửa đổi/bãi bỏ một phần bởi 35/2022,10/2024,129/2025.')]:
        add(code, 'HIGH', number, 'status/amended_by', 'Còn hiệu lực; amended_by=null.',
            description + ' Bằng chứng ở đây là nội dung trang chính thức được công cụ tìm kiếm lập chỉ mục; không tải được trang trực tiếp. Chưa xác nhận đầy đủ toàn bộ chuỗi sửa đổi đến ngày kiểm toán.',
            'search_status_evidence.json', 'Che mất lịch sử sửa đổi và có thể áp dụng nhầm điều khoản cũ.',
            'Ghi trạng thái hiệu lực một phần và nguồn chứng cứ; hoàn tất đối chiếu từng sửa đổi trước khi cho phép current-law RAG.', url)
    add('LSA-023','MEDIUM','ALL','source_url của 15/15 metadata và manifest',
        '15 deep-link vbpl.vn đều nhận HTTP 200 nhưng final_url=https://vbpl.vn/; không chứa số hiệu văn bản.',
        'Trang chủ cổng mới không phải bản đối chiếu đúng văn bản. Đã tìm nguồn thay thế chính thức riêng cho từng văn bản.',
        'source_download_manifest.json: *_metadata; các response HTML và SHA-256 lưu nguyên trạng',
        'Mất đường truy xuất công khai; bộ kiểm tra chỉ xét status_code có thể cho PASS sai.',
        'Lưu requested_url/final_url, định danh văn bản và bản tải bất biến; kiểm tra nội dung định danh sau redirect.', 'https://vbpl.vn/')
    add('LSA-024','MEDIUM','10/2016/TT-BGDĐT','title trong metadata/manifest/law_name',
        'Quy chế công tác học sinh, sinh viên đối với ngành đào tạo giáo viên... và các ngành đào tạo trình độ đại học hệ chính quy.',
        'Tên chính thức: Ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy.',
        'sources/TT_10_2016_TT_BGDDT_official.txt; PDF trang 1',
        'Mô tả nhầm phạm vi đối tượng; header của 30 chunk kế thừa tên sai.',
        'Tách official_title chính xác khỏi display_title hoặc mô tả lĩnh vực.')
    for i, (number, before, after) in enumerate([
        ('12/2022/NĐ-CP',57,'64 Điều thân'),('74/2024/NĐ-CP',6,'5 Điều thân'),
        ('38/2022/NĐ-CP',6,'5 Điều thân'),('08/2021/TT-BGDĐT',24,'3 Điều thân + 22 Điều Quy chế'),
        ('10/2016/TT-BGDĐT',18,'3 Điều thân + 23 Điều Quy chế'),('25/2018/TT-BCT',5,'2 Điều thân')],25):
        add(f'LSA-{i:03d}','MEDIUM',number,'metadata.total_articles',str(before),after,
            'PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn',
            'Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.',
            'Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.')
    add('LSA-031','MEDIUM','97/2023/NĐ-CP','title',
        'Tên kết thúc bằng dấu ... sau cụm quản lý học phí.',
        'Trang nguồn chính thức ghi đầy đủ tên văn bản sửa đổi Nghị định 81.',
        'sources/ND_97_2023_ND_CP_official.txt', 'Tên đầy đủ không được lưu; citation và tra cứu khó tái lập.',
        'Lưu official_title đầy đủ và display_title rút gọn ở trường riêng.')
    add('LSA-032','MEDIUM','27/2023/QH15','Điều 197 khoản 1; metadata.effective_date/amended_by',
        'Raw bản gốc ghi 01/01/2025, metadata ghi 01/08/2024 nhưng amended_by=null.',
        'Ngày 01/08/2024 trong metadata là đúng theo Điều 2 Luật 43/2024/QH15; bản gốc được giữ lịch sử là hợp lệ. Thiếu quan hệ phiên bản giải thích khác biệt, không phải lỗi bắt buộc phải sửa raw thành bản mới.',
        'sources/LUAT_27_2023_QH15_attachment_2.pdf Điều 197; sources/status_43_2024_pdf_1.ocr.txt Điều 2',
        'Chatbot có thể nhầm thời điểm áp dụng khi đọc body so với metadata.',
        'Ghi version_kind=original, sửa amended_by/validity events và phạm vi thời gian; không ghi đè nguyên văn bản gốc.',
        'https://vanban.chinhphu.vn/?pageid=27160&docid=211201')
    add('LSA-033','MEDIUM','ALL','Chuỗi nguồn raw→nguồn pháp lý gốc',
        'Có hash raw và URL khai báo, nhưng không có bản HTTP/PDF gốc, redirect, phương thức trích xuất và thời điểm tải cho từng raw. 13 raw được chép từ cache .txt; 2 raw khớp chuỗi viết sẵn trong script.',
        'Các bản tải chính thức trong lần audit chứng minh nguồn đối chiếu, không chứng minh ngược lần thu thập ban đầu dùng đúng nguồn/phiên bản.',
        'collect_scoped_laws.py; upgrade_fulltext_corpus.py DOC_MAPPING; scratch/crawled_raw_html; lineage_checks.json',
        'Nguồn gốc lịch sử của 15 raw vẫn UNVERIFIED; khó tái lập nghiên cứu.',
        'Lưu tệp nguồn bất biến, extraction_method/version, retrieved_at, source_hash và output_hash; không sửa nhật ký cũ để giả lập bằng chứng quá khứ.')
    add('LSA-034','MEDIUM','145/2020/NĐ-CP','Reverse join chunk→record trong Phụ lục III',
        '3 nhóm có cùng law_id/article_number/is_annex/annex_title, mỗi nhóm ứng với 2 record; chunk không lưu record_id.',
        'Hai mẫu khác nhau có thể đánh lại cùng số Điều; cần định danh mẫu/phụ lục và khóa record nguồn.',
        'lineage_checks.json: ambiguous_article_groups; toàn bộ 1.825 chunk thiếu record_id',
        'Join theo số Điều không đủ để xác định duy nhất node nguồn dù chunk_id không trùng.',
        'Lưu source_record_id, component_id, template_id và span; không dựa riêng số Điều để ghép nguồn.')
    add('LSA-035','HIGH','ALL','Các báo cáo PASS hiện có và quality metrics',
        'Manifest 15/15 PASS; báo cáo cũ nói toàn văn/toàn vẹn 100%. Test còn miễn kiểm tra gap cho riêng TT08. norm_fidelity chỉ xét cleaned_body nằm trong cleaned_text; word recall dùng tập từ.',
        'Những phép kiểm này không xác nhận tính chính thống, đúng phiên bản, số lần từ xuất hiện, thứ tự hay khoản bị mất ngoài ARTICLE.',
        'docs/corpus_manifest_report.md; clean_legal_noise.py; export_chunks.py compute_word_recall; tests/test_statutory_tree_integrity.py; existing_tests.log',
        '190 test đạt vẫn cho qua ít nhất 4 nhóm sai nội dung trọng yếu; nhãn PASS dễ gây tin cậy quá mức.',
        'Tách pipeline_check_status khỏi legal_source_verification; ground truth độc lập, kiểm tra chuỗi theo thứ tự và chứng cứ nguồn.')
    add('LSA-036','LOW','74/2024/NĐ-CP','Cuối Điều 5 trong raw/JSONL',
        'Câu Các Bộ trưởng, Thủ trưởng... chịu trách nhiệm thi hành xuất hiện hai lần liên tiếp.',
        'PDF trang 4 chỉ có một lần; nội dung trách nhiệm không đổi nhưng đoạn bị nhân đôi.',
        'sources/ND_74_2024_ND_CP_attachment_1.pdf trang 4; review_pages/*page4.png',
        'Nhiễu nội dung và có thể tăng trọng số truy xuất; chưa thấy thay đổi quyền/nghĩa vụ ở đoạn này.',
        'Xóa bản lặp ở bản sửa riêng sau đối chiếu; giữ raw ban đầu.')
    add('LSA-037','LOW','ALL','Raw→02_clean: chuẩn hóa trình bày',
        'Nối dấu phân cách đầu trang vào Số hiệu; bỏ soft hyphen; bỏ một số dấu nối năm học.',
        'Không phát hiện mất số tiền/tuổi/tỷ lệ trong các vùng thay đổi raw→02_clean đã liệt kê; khác biệt chính ở trình bày. Việc raw đã sai từ trước không được bước clean sửa.',
        'raw_to_clean_differences.json', 'Rủi ro chủ yếu ở khả năng đọc/đối chiếu; không đánh đồng với lỗi nội dung đã xác nhận.',
        'Giữ chính sách chuẩn hóa có phiên bản; lưu patch/diff và bảng biểu có cấu trúc.')

    # Identify the actually defective layer: a correct historical raw must not
    # be named as the broken file when loss happened only during AST export.
    article_file = 'data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl'
    chunk_file = 'data_pipeline/data/03_chunks/legal_chunks.jsonl'
    metadata_files = 'data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv'
    for f in findings:
        code = int(f['finding_id'].split('-')[1])
        if code in (4, 5, 6, 7):
            m = bynum[f['document_number']]
            stem = Path(m['file_raw_path']).stem
            f['affected_file'] = f'data_pipeline/data/02_cleaned/parsed_trees/{m["domain"]}/{stem}.json; {article_file}; {chunk_file}'
        elif code in (11, 12, 34):
            f['affected_file'] = article_file + '; ' + chunk_file
        elif 13 <= code <= 24 or code == 31:
            f['affected_file'] = metadata_files + '; ' + article_file + '; ' + chunk_file
        elif 25 <= code <= 30 or code == 32:
            f['affected_file'] = 'data_pipeline/data/law_metadata.json'
        elif code == 33:
            f['affected_file'] = metadata_files + '; data_pipeline/utils/collect_scoped_laws.py; data_pipeline/utils/upgrade_fulltext_corpus.py'
        elif code == 35:
            f['affected_file'] = 'docs/corpus_manifest_report.md; data_pipeline/data/01_raw/manifest.csv; data_pipeline/utils/clean_legal_noise.py; data_pipeline/utils/export_chunks.py; tests/test_statutory_tree_integrity.py'
        elif code == 37:
            f['affected_file'] = 'data_pipeline/data/02_clean/; data_pipeline/utils/clean_and_preprocess.py'
        elif code in (1, 2, 3, 36):
            f['affected_file'] += '; ' + article_file + '; ' + chunk_file

    with (OUT / 'legal_dataset_audit_findings.csv').open('w', newline='', encoding='utf-8-sig') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(findings[0]))
        writer.writeheader(); writer.writerows(findings)
    (OUT / 'legal_dataset_audit_findings.json').write_text(json.dumps(findings, ensure_ascii=False, indent=2) + '\n')
    counts = collections.Counter(f['severity'] for f in findings)
    state = {}
    for m in meta:
        severe = any(f['document_number'] == m['document_number'] and f['severity'] in ('CRITICAL','HIGH') for f in findings)
        state[m['document_number']] = 'FAIL' if severe else 'UNVERIFIED'
    current = {
        '45/2019/QH14':'Hết hiệu lực một phần theo bản chỉ mục CSDL; toàn chuỗi đến ngày audit UNVERIFIED.',
        '145/2020/NĐ-CP':'Có sửa đổi/bãi bỏ một phần theo CSDL; toàn chuỗi đến ngày audit UNVERIFIED.',
        '12/2022/NĐ-CP':'Hết hiệu lực từ 10/09/2026; xét chuyển tiếp NĐ283.',
        '74/2024/NĐ-CP':'Hết hiệu lực từ 01/01/2026 theo NĐ293.',
        '38/2022/NĐ-CP':'Hết hiệu lực từ 01/07/2024 theo Điều 5 NĐ74.',
        '43/2019/QH14':'Đã được Luật123/2025 sửa đổi; toàn lịch sử hiện hành UNVERIFIED.',
        '34/2018/QH14':'Khung Luật08/2012 đã sửa đổi bị thay thế từ 01/01/2026; xét Điều46 Luật125.',
        '08/2021/TT-BGDĐT':'UNVERIFIED về hiệu lực đầy đủ tại 26/10/2026; đã tải thư đính chính 2024.',
        '10/2016/TT-BGDĐT':'UNVERIFIED về hiệu lực đầy đủ tại 26/10/2026.',
        '81/2021/NĐ-CP':'Bị thay thế từ 03/09/2025 theo Điều29 NĐ238.',
        '97/2023/NĐ-CP':'Bị thay thế từ 03/09/2025 theo Điều29 NĐ238.',
        '91/2015/QH13':'CSDL chỉ mục ghi Còn hiệu lực; xác nhận toàn lịch sử tại ngày audit UNVERIFIED.',
        '27/2023/QH15':'Ngày hiệu lực đã sửa thành 01/08/2024; toàn lịch sử đến ngày audit UNVERIFIED.',
        '25/2018/TT-BCT':'Hết hiệu lực theo TT60 từ 02/12/2025, trừ xét chuyển tiếp Điều20.',
        '2699/QĐ-BCT':'Biểu giá đã có biểu thay sau đó từ 10/05/2025; toàn chuỗi giá tại 26/10/2026 UNVERIFIED.',
    }
    manifest = {'audit_date': DATE, 'audit_timezone':'Asia/Ho_Chi_Minh',
        'scope':'15 documents; original versions and derived dataset; current-law claims audited separately',
        'overall_verdict':'FAIL', 'source_identity_verified_documents':15,
        'historical_download_provenance_verified_documents':0,
        'fully_content_verified_documents':0, 'fully_legally_verified_article_records':0,
        'automated_number_aligned_article_records':screen['number_aligned_records'],
        'normalized_equal_article_transcripts':screen['normalized_equal_records'],
        'severity_counts':dict(counts), 'documents':[]}
    for m in meta:
        n = m['document_number']
        manifest['documents'].append({
            'document_number':n, 'title':m['title'], 'document_type':m['document_type'],
            'issuing_authority':m['issuing_authority'], 'metadata_issue_date':m['issue_date'],
            'official_landing_page_metadata':official_metadata[n],
            'metadata_effective_date':m['effective_date'], 'metadata_status':m['status'],
            'current_status_review':current[n], 'checked_date':DATE,
            'review_verdict':state[n], 'source_identity_status':'VERIFIED_OFFICIAL_ALTERNATIVE',
            'historical_raw_provenance_status':'UNVERIFIED',
            'content_verification_status':'PARTIAL_SCREENED_NOT_FULLY_VERIFIED',
            'compared_version':'Original promulgated text, including attached regulations/annexes where available; amendments separate',
            'declared_source_url':m['source_url'], 'official_page_url':official[n]['requested_url'],
            'official_page_file':official[n]['response_file'], 'official_page_sha256':official[n]['sha256'],
            'official_attachments':[{'url':p['requested_url'], 'file':p['response_file'],
                                      'sha256':p['sha256'], 'retrieved_at':p['checked_at'],
                                      'method':p['method']} for p in pdfs[n]],
            'local_measurements':stats[n], 'automated_content_screen':screened[n],
            'finding_ids':[f['finding_id'] for f in findings if f['document_number'] in (n,'ALL')]})
    (OUT / 'legal_dataset_audit_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')

    def table(headers, rows):
        def cell(v):
            return str(v).replace('|','/').replace('\n',' ')
        return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+
                         ['| '+' | '.join(cell(v) for v in row)+' |' for row in rows])
    lines = ['# Kiểm toán nguồn và nội dung dataset pháp luật Việt Nam', '',
        f'> Ngày kiểm toán: **26/10/2026**, múi giờ Việt Nam. Kết luận toàn dataset: **FAIL**. Báo cáo không thay đổi dữ liệu gốc.', '',
        '## 1. Executive Summary', '',
        '**Dataset hiện tại chưa đúng và chưa đủ tin cậy để làm corpus toàn văn đã xác thực hoặc trả lời pháp luật hiện hành.** Có lỗi nội dung đã xác nhận trực tiếp từ PDF chính thức; không chỉ là nguồn chưa truy cập được.', '',
        f'Phạm vi thực tế: **15 văn bản, 1.502 bản ghi Điều, 1.825 chunk**. Phát hiện **{len(findings)} mục lỗi/rủi ro đã ghi nhận**, gồm '+', '.join(f'**{counts[k]} {k}**' for k in ('CRITICAL','HIGH','MEDIUM','LOW'))+'. Số mục lỗi không phải số Điều lỗi và các mục có thể cùng xuất phát từ một nguyên nhân.', '',
        'Bốn nhóm CRITICAL: TT08 tự ghi mức 10/30 tín chỉ và dẫn sai Điều; QĐ2699 bị viết lại thành hai Điều không đúng bản gốc; xuất Điều 2 Luật Nhà ở làm mất các khoản 20–24; xuất Điều 20 NĐ81 làm mất nhiều khoản, ngoại lệ và mức hỗ trợ. Hai raw TT08/QĐ2699 khớp nội dung viết sẵn trong script tạo dữ liệu, không phải chứng cứ tải nguyên văn.', '',
        'Kết quả riêng từng văn bản: **14 FAIL, 1 UNVERIFIED, 0 PASS, 0 PASS_WITH_WARNINGS**. FAIL có thể do nội dung, thiếu phụ lục, hiệu lực hoặc quan hệ phiên bản; không có nghĩa toàn bộ nội dung của cả 14 raw đều sai. Bộ luật Dân sự là UNVERIFIED vì chưa hoàn tất thẩm định toàn văn, dù đã có nguồn chính thức và nhiều đoạn khớp.', '',
        '**190/190 test hiện có đạt** trên bản sao cách ly. Điều này không phủ định các lỗi pháp lý: test chủ yếu kiểm tra tính nhất quán nội bộ, thậm chí dùng tập từ hoặc miễn kiểm tra gap cho TT08.', '',
        '## 2. Phạm vi và thời điểm kiểm toán', '',
        'Đã đọc metadata/manifest, 15 raw, 15 tệp 02_clean, 15 tệp 02_cleaned, 15 AST, toàn bộ JSONL Điều/chunk; xem script tạo/nạp cache, clean, parse và export. Đã mở SQLite trong scratch ở chế độ chỉ đọc để tìm đầu mối; các URL trong SQLite được xem là gợi ý, không là bằng chứng xác thực. Một link Luật Nhà ở trong SQLite trỏ tới Luật43/2024, nên nguồn đối chiếu cuối cùng được tìm lại độc lập.', '',
        'Đã tải 15 trang đối chiếu chính thức và 18 PDF đính kèm (gồm thư đính chính và các văn bản chia nhiều tệp); lưu byte gốc, URL yêu cầu/đích, thời điểm tải và SHA-256. Đã trích xuất/OCR toàn bộ các bản đối chiếu của 15 văn bản và chạy so sánh tự động trên tất cả 1.502 record. Xem trực tiếp các trang PDF trọng điểm cho lỗi đã xác nhận; **không tuyên bố đã đọc thủ công tất cả Khoản/Điểm hoặc xác nhận mọi ô bảng**.', '',
        'Ngày audit theo thời gian phía người dùng; last_verified_at=2026-10-08 trong metadata là tuyên bố cũ của dataset, không được dùng làm bằng chứng. Các lần GET được ghi thời điểm riêng trong manifest nguồn. Không gọi API LLM, không dùng/ghi .env, API key hoặc token.', '',
        '## 3. Cấu trúc dataset thực tế', '',
        '```text\ndata_pipeline/data/\n  law_metadata.json                         15 metadata\n  01_raw/{labor,education,housing}/*.txt      15 raw; tổng 2.207.152 bytes\n  01_raw/manifest.csv                        15 hàng, nhãn PASS của kiểm tra nội bộ\n  02_clean/{domain}/*.txt                    15 bản chuẩn hóa\n  02_cleaned/{domain}/*.txt                  15 bản lọc\n  02_cleaned/parsed_trees/{domain}/*.json     15 AST\n  02_cleaned/parsed_legal_articles.jsonl      1.502 bản ghi\n  03_chunks/legal_chunks.jsonl               1.825 chunk\n  validation/expected_articles.json          kỳ vọng nội bộ\n  audit/                                    bằng chứng và kết quả lần này\nscratch/crawled_raw_html/*.txt               14 cache văn bản\nscratch/vn_law.sqlite                       nguồn phụ trợ, chỉ đọc\n```', '',
        'Không có thư mục 02_processed trong corpus này. Các thư mục lao_dong/giao_duc/thue_tro ở raw chỉ có .gitkeep; dữ liệu thực nằm dưới labor/education/housing. Ba nhãn domain phù hợp cách chia đề tài, không thấy lỗi gán domain trong phạm vi kiểm tra. Nội dung BLDS và Luật Nhà ở là toàn luật theo số Điều thực có, dù title có chú thích chương/phạm vi thuê nhà.', '',
        '## 4. Danh sách văn bản và nguồn chính thức', '',
        'Tất cả các link metadata cũ hiện chuyển về trang chủ vbpl.vn. Điều đó chứng minh chúng không còn là link đối chiếu dùng được; **không tự chứng minh trước đây chúng trỏ đến văn bản nào**. Mã ItemID trong DOC_MAPPING khác metadata là dấu hiệu provenance không nhất quán, chưa đủ để kết luận mọi URL từng trỏ sai văn bản.', '',
        table(['Số hiệu','Tên/trích yếu đầy đủ trên nguồn','Nguồn đối chiếu chính thức đã tải','Bản đối chiếu','Kết quả'], [
            (m['document_number'],official_metadata[m['document_number']]['full_title'],f"[Trang nguồn]({official[m['document_number']]['requested_url']})",
             'Gốc + quy chế/phụ lục; TT08 có thêm đính chính' if m['document_number']=='08/2021/TT-BGDĐT' else 'Bản gốc và phần đính kèm',state[m['document_number']]) for m in meta]), '',
        'Danh sách đầy đủ URL PDF, SHA-256 từng bản nguồn và từng raw/clean/cleaned: [manifest audit](../data_pipeline/data/audit/legal_dataset_audit_manifest.json). HTTP 200, hash giống manifest nội bộ và số Điều khớp đều không được coi là xác nhận nguồn pháp luật.', '',
        '## 5. Đối chiếu metadata', '',
        table(['Số hiệu','Ban hành / hiệu lực metadata','Cơ quan','Đánh giá'],[
            (m['document_number'],m['issue_date']+' / '+m['effective_date'],m['issuing_authority'],
             'Ngày hiệu lực đã sửa theo Luật43/2024, thiếu quan hệ phiên bản' if m['document_number']=='27/2023/QH15' else
             'Ngày/cơ quan khớp trang nguồn; tên sai phạm vi' if m['document_number']=='10/2016/TT-BGDĐT' else
             'Ngày/cơ quan khớp trang nguồn; title bị rút gọn ...' if m['document_number']=='97/2023/NĐ-CP' else
             'Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng') for m in meta]), '',
        'Số hiệu và cơ quan/ ngày ban hành của 15 mục khớp định danh trang đối chiếu; tên chính thức TT10 sai và tên NĐ97 không đầy đủ. Tên BLDS/Luật Nhà ở có chú thích phạm vi nên cần tách tên chính thức khỏi tên hiển thị. Không có id hoặc document_number trùng giữa 15 mục. Không suy ra toàn văn đúng từ việc metadata định danh đúng.', '',
        table(['Số hiệu','total_articles metadata','Số Điều JSONL','Điều thân JSONL','Ghi chú'],[
            (m['document_number'],m['total_articles'],stats[m['document_number']]['parsed_articles'],stats[m['document_number']]['main_articles'],
             'Thân + phụ lục/quy chế/trích dẫn cần tách' if m['document_number'] in ('145/2020/NĐ-CP','10/2016/TT-BGDĐT','08/2021/TT-BGDĐT') else 'Không dùng số lượng làm bằng chứng nội dung') for m in meta]), '',
        'Ví dụ BLLĐ có 222 heading regex trong manifest nhưng 220 Điều thân vì có trích dẫn sửa đổi; không kết luận thừa hai Điều. NĐ145 có 115 Điều thân và 18 record Điều mẫu trong phụ lục. NĐ81 manifest đếm 32 nhưng có 33 Điều, do cách nhận diện dấu chấm; cần tránh báo thiếu Điều dựa riêng regex.', '',
        '## 6. Đối chiếu nội dung từng văn bản', '',
        'Chuẩn hóa so sánh: Unicode NFC và gom khoảng trắng; giữ số, dấu phủ định, dấu câu, dấu nối và toàn bộ số ở bảng. Bỏ marker trang do công cụ thêm và dòng header Công báo; giữ các dòng số trang khác vì xóa nhầm có thể mất số tiền. Ranh giới Điều nhận diện độc lập với parser corpus; trường hợp cùng số Điều có nhiều ứng viên chỉ được xếp hạng hỗ trợ, không chứng nhận đúng ánh xạ.', '',
        table(['Số hiệu','Record dataset','Ghép được số Điều vào nguồn','Khớp chuỗi chuẩn hóa','Kết luận/phát hiện'],[
            (m['document_number'],screened[m['document_number']]['dataset_records'],screened[m['document_number']]['number_aligned_records'],screened[m['document_number']]['normalized_equal_records'],
             '; '.join(f['finding_id'] for f in findings if f['document_number']==m['document_number'] and f['severity'] in ('CRITICAL','HIGH')) or 'UNVERIFIED: chưa thẩm định toàn văn') for m in meta]), '',
        'Bảng này là **screening**, không phải bảng PASS. Khớp số Điều không xác nhận đúng nội dung. Khớp chuỗi OCR/PDF không bảo đảm bảng biểu, cấu trúc con hoặc phiên bản áp dụng. Các sai khác chưa phân xử được giữ nguyên là REVIEW_REQUIRED. [CSV theo từng record](../data_pipeline/data/audit/article_source_comparisons.csv) và [diff có ngữ cảnh](../data_pipeline/data/audit/article_source_differences.json) cho phép kiểm tra lại.', '',
        'Các record chưa ghép được bằng OCR: BLLĐ Điều 43,219; BLDS Điều56; NĐ12 Điều14; TT08 Điều23. Bốn mục đầu chưa được coi là lỗi dataset, vì có thể do OCR/heading. Riêng Điều23 TT08 không tồn tại trong Quy chế, đã đối chiếu trực tiếp cấu trúc PDF và là lỗi xác nhận. Không biến toàn bộ phần khác OCR thành lỗi pháp luật.', '',
        '## 7. Điều/Khoản/Điểm thiếu, thừa hoặc sai đã xác nhận', '',
        table(['Văn bản/vị trí','Sai khác trọng yếu','Tầng dữ liệu','Mã'],[
            ('TT08 Điều9 so với Quy chế Điều7 khoản4 a,b','10/30 tín chỉ thay cho giới hạn theo tỷ lệ 2/3 và 3/2; dẫn sai Điều','raw→AST→Điều→chunk','LSA-001'),
            ('TT08 thân1–3; Quy chế1–8,12–22; Điều23 giả','Thiếu 22 Điều nguồn theo phạm vi thành phần; chỉ có 4 Điều dựng/rút gọn','raw trở đi','LSA-002'),
            ('QĐ2699 Điều1–4/phụ lục','Nội dung hai Điều bị viết lại, thiếu cấu trúc/phụ lục, sai người ký','raw trở đi','LSA-003'),
            ('Luật Nhà ở Điều2 khoản20–24','Mất nội dung từ khoản20, mất giới hạn 50% của định nghĩa thuê mua','AST→Điều→chunk; raw vẫn còn','LSA-004'),
            ('NĐ81 Điều20 cuối khoản2b, khoản3–11','Mất nghĩa vụ đóng chênh lệch, ngoại lệ, thời hạn, 150.000đ và truy lĩnh','AST→Điều→chunk; raw vẫn còn','LSA-005'),
            ('NĐ74, NĐ81, TT10 phụ lục','Thiếu địa bàn/biểu mẫu/khung kỷ luật','01_raw trở đi','LSA-008–010'),
            ('NĐ38 và NĐ145 các phụ lục không có Điều','Có ở raw nhưng không nằm trong dataset ARTICLE/chunk','export','LSA-011–012'),
            ('NĐ74 cuối Điều5','Đoạn trách nhiệm bị lặp một lần','raw trở đi','LSA-036')]), '',
        'Không có bằng chứng để kết luận mọi Khoản/Điểm còn lại đều đúng; danh sách trên là lỗi xác nhận tối thiểu, không phải cam kết đã tìm hết lỗi.', '',
        '## 8. Hiệu lực và phiên bản', '',
        table(['Số hiệu','Dataset đang ghi','Kết quả đối chiếu tại ngày audit'],[(m['document_number'],m['status'],current[m['document_number']]) for m in meta]), '',
        'Nguồn điều khoản hiệu lực đã lưu: [NĐ293](https://vanban.chinhphu.vn/?pageid=27160&docid=215832), [NĐ238](https://vanban.chinhphu.vn/?pageid=27160&docid=215169), [TT60](https://vanban.chinhphu.vn/?pageid=27160&docid=216125), [QĐ1279](https://vanban.chinhphu.vn/?pageid=27160&docid=213617), [NĐ283/2026](https://vanban.chinhphu.vn/?pageid=27160&docid=218871), [Luật125](https://vanban.chinhphu.vn/?pageid=27160&docid=216506), [Luật123](https://vanban.chinhphu.vn/?pageid=27160&docid=216504), [Luật43/2024](https://vanban.chinhphu.vn/?pageid=27160&docid=211201). PDF và OCR giữ trong sources/status_*; hai thông tin BLLĐ/NĐ145 dựa trên nguồn chỉ mục chính thức, giới hạn ghi rõ trong LSA-021/022.', '',
        'Dataset hiện trộn mục tiêu lưu văn bản gốc với mô tả “hiện hành/mới nhất”. Bản gốc chưa sửa **không tự là lỗi** nếu dùng nghiên cứu lịch sử và có nhãn phiên bản. Nhầm nó thành luật áp dụng ngày 26/10/2026 là lỗi. Với tình huống trước ngày thay thế, phải xét quy định chuyển tiếp; không loại bỏ cơ học mọi văn bản hết hiệu lực.', '',
        'Mô hình đề xuất: document_id + version_id + version_kind (original/amendment/consolidation), source_artifact_id, issued_at, valid_from/to, checked_as_of; quan hệ amends/repeals/supersedes/consolidates theo Điều/Khoản khi cần; giữ component_id cho Thông tư/Quy chế/phụ lục; truy xuất theo ngày sự kiện. Không tự ghép luật sửa đổi vào raw gốc hoặc coi VBHN là văn bản gốc.', '',
        '## 9. Parsing, cleaning và chunking', '',
        'Kết quả tốt trong phạm vi kỹ thuật: 15/15 hash raw khớp manifest; 1.502/1.502 record và 1.825/1.825 chunk tham chiếu đúng hash raw đã khai báo; UTF-8 đọc được; không trùng record_id/chunk_id; không thấy chunk ghép sang law_id của văn bản khác. Đây là **lineage nội bộ**, không phải nguồn chính thức.', '',
        '1.754/1.825 chunk là đoạn liên tục khớp sau NFC/khoảng trắng; 71 chunk còn lại ghép dẫn nhập và các nhóm nội dung có chủ đích. Tất cả 1.825 có từng dòng nằm trong Điều ứng viên và là dãy token theo thứ tự. Kết quả này không chứng minh không mất điều kiện khi đứng riêng; cũng không sửa được nội dung Điều đã thiếu trước chunking. Ba nhóm Điều mẫu NĐ145 còn mơ hồ khi join bằng khóa số Điều (6 record), cần source_record_id.', '',
        'clean_legal_noise bỏ quốc hiệu, tiêu ngữ, căn cứ, chữ ký và nơi nhận theo thiết kế. Đây không tự là lỗi pháp lý khi bản gốc và legal_bases/audit được giữ để truy vết. Các Điều thi hành vẫn hiện diện ở những văn bản kiểm tra cấu trúc; lỗi chính đã xác nhận nằm ở nguồn raw dựng sẵn, phụ lục thiếu và parser PART quá rộng. Không dùng chỉ số cleaned_body nằm trong cleaned_text để tuyên bố “bảo toàn 100%” so với nguồn chính thức.', '',
        '209 record Điều và 275 chunk có part sai do ba node PART giả trong hai văn bản. Các bảng ở nguồn PDF/HTML bị chuyển thành các dòng liên tiếp; chưa xác minh mọi quan hệ hàng/cột, nên không cấp PASS cho mức học phí/bảng điện/bảng địa bàn chỉ vì số còn xuất hiện.', '',
        '## 10. Danh sách lỗi theo mức độ', '',
        table(['Mức độ','Số mục','Ý nghĩa'],[(k,counts[k],{'CRITICAL':'Sai/mất nội dung có thể thay đổi kết luận pháp lý','HIGH':'Thiếu phạm vi, phụ lục, hiệu lực hoặc chứng nhận quá mức','MEDIUM':'Metadata, ngữ cảnh, lineage và số lượng kỳ vọng','LOW':'Trình bày hoặc đoạn lặp chưa thấy thay đổi nội dung pháp lý'}[k]) for k in ('CRITICAL','HIGH','MEDIUM','LOW')]), '',
        'Mỗi mục dưới đây có giá trị hiện có, đối chiếu chính thức/đối chiếu kỹ thuật, URL, bằng chứng, ảnh hưởng và hướng sửa. CSV có cùng trường dữ liệu: [legal_dataset_audit_findings.csv](../data_pipeline/data/audit/legal_dataset_audit_findings.csv).', '']
    for f in findings:
        lines.extend([f"### {f['finding_id']} — {f['severity']} — {f['document_number']}", '',
            f"- **Vị trí:** {f['location']}; tệp: `{f['affected_file']}`.",
            f"- **Hiện có:** {f['existing_content']}", f"- **Đối chiếu:** {f['official_comparison']}",
            f"- **Nguồn:** {f['source_url'] or 'Kiểm tra nội bộ; đối chiếu nguồn từng văn bản ở mục 4.'}",
            f"- **Bằng chứng cục bộ:** {f['local_evidence']}", f"- **Ảnh hưởng Legal Chat:** {f['impact']}",
            f"- **Khắc phục:** {f['proposed_fix']}", ''])
    lines.extend(['## 11. Bao phủ và giới hạn', '',
        table(['Chỉ tiêu','Kết quả','Cách hiểu'],[
            ('Định danh được nguồn đối chiếu chính thức','15/15 = 100%','Trang nguồn + PDF đã tải; không xác nhận provenance lịch sử'),
            ('Xác minh cách tải của raw lịch sử','0/15 = 0%','UNVERIFIED; các PDF audit được tải mới'),
            ('Văn bản có screening nội dung toàn bộ record','15/15 = 100%','So sánh tự động, có OCR và kết quả cần review'),
            ('Văn bản đối chiếu pháp lý đầy đủ mọi Khoản/Điểm/phụ lục','0/15 = 0%','Không có văn bản đủ điều kiện PASS'),
            ('Record ghép được số Điều vào nguồn',f"{screen['number_aligned_records']}/1502 = {100*screen['number_aligned_records']/1502:.2f}%",'Chỉ alignment theo số; có trường hợp trùng ứng viên'),
            ('Record khớp chuỗi chuẩn hóa nguồn trích xuất',f"{screen['normalized_equal_records']}/1502 = {100*screen['normalized_equal_records']/1502:.2f}%",'Không phải tỷ lệ Điều đã thẩm định pháp lý'),
            ('Điều được chứng nhận đầy đủ nội dung pháp lý/phiên bản','0/1502 = 0%','Lỗi trọng yếu đã xác nhận không đồng nghĩa mọi phần còn lại đã kiểm xong'),
            ('Văn bản thiếu chứng nhận toàn văn','15/15','Gồm 14 FAIL và 1 UNVERIFIED; không chỉ 1 văn bản còn hạn chế'),
            ('Hash corpus gốc không thay đổi',f"{lineage['original_files_checked']}/{lineage['original_files_checked']}",'Raw, clean, AST, JSONL, metadata, manifest và validation được giữ nguyên')]), '',
        'Giới hạn: OCR tiếng Việt có lỗi, đôi khi nhận nhầm cả dòng; PDF text-layer của Công báo có khoảng trắng tách âm tiết. Fuzzy matching chỉ xếp ứng viên, không chấm đúng pháp luật. Chưa đọc thủ công tất cả bảng, phụ lục, Điều/Khoản/Điểm, toàn chuỗi sửa đổi đến 26/10/2026; chưa kiểm tra nội dung đang nằm trong Qdrant/BM25 hay đối chiếu với index chạy thật. Dữ liệu trong hệ thống phục vụ có thể khác JSONL tại repo.', '',
        '## 12. Dataset đủ tin cậy cho mục đích nào?', '',
        '**Chưa đủ cho nghiên cứu tuyên bố corpus pháp luật nguyên văn/chính xác, đánh giá chất lượng tư vấn pháp lý hoặc hỏi đáp pháp luật hiện hành.** Có thể dùng như dữ liệu lỗi có nhãn để nghiên cứu kiểm tra pipeline, hoặc thử nghiệm kỹ thuật nội bộ sau khi công bố đầy đủ hạn chế. Không dùng nhãn PASS cũ làm gold standard hay dùng nội dung này để chứng minh kết luận pháp lý.', '',
        'Nghiên cứu lịch sử chỉ khả thi sau khi phục hồi nguồn đúng, đủ phụ lục và quản lý phiên bản; không cần thay toàn bộ bản gốc bằng bản mới nhất. Các luật hết hiệu lực vẫn có giá trị nghiên cứu và có thể áp dụng cho sự kiện quá khứ theo quy định chuyển tiếp.', '',
        '## 13. Kế hoạch khắc phục theo ưu tiên', '',
        '1. **P0 — chặn lỗi nội dung:** cách ly 4 chunk TT08 và 2 chunk QĐ2699; tạo bản sửa raw riêng từ nguồn đã lưu. Sửa parser PART; phục hồi Điều2 Luật Nhà ở khoản20–24 và Điều20 NĐ81; xuất lại AST/Điều/chunk vào thư mục mới, giữ bản trước audit.',
        '2. **P0 — thời điểm áp dụng:** cập nhật quan hệ thay thế/sửa đổi cho lương, học phí, xử phạt, điện và giáo dục; thêm ngày tình huống/validity filter, xét chuyển tiếp; hoàn tất xác minh trước khi cho phép trả lời hiện hành.',
        '3. **P1 — toàn văn và truy vết:** bổ sung các phụ lục thiếu; xuất cả bảng/danh mục/biểu mẫu không có Điều. Thêm khóa record/component/template, source span, URL nguồn đang dùng và hash bản gốc tải về.',
        '4. **P1 — metadata:** sửa tên TT10, tên đầy đủ NĐ97 và 6 kỳ vọng số Điều; phân biệt thân/quy chế/phụ lục/trích dẫn; sửa cây ngữ cảnh của 209 Điều/275 chunk.',
        '5. **P2 — xác minh độc lập:** đối chiếu mọi khoản/điểm và bảng từ nguồn, phân xử diff OCR, giữ kết quả từng đoạn và người/phương thức kiểm tra; chưa đủ thì UNVERIFIED. Tách chứng nhận pháp lý khỏi kiểm tra kỹ thuật.',
        '6. **P2 — nghiệm thu:** test tái hiện hai câu Phần... bị nhận nhầm, mất khoản/ngoại lệ, phụ lục không có Điều, phiên bản và trùng số trong mẫu; kiểm tra độ bao phủ có thứ tự và số lần từ; rà soát nguồn trước khi cấp PASS. Chỉ rebuild chỉ mục phục vụ sau khi corpus sửa được nghiệm thu.', '',
        '## Phụ lục: kiểm tra và tái lập', '',
        f'Đã chạy bộ test hiện có trong `/private/tmp/legal_source_audit_testcopy`, sao chép code/data/docs nhưng loại `.env` và thư mục audit để test ghi báo cáo/AST không đụng corpus gốc. Lệnh: `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false python -m pytest -q tests --ignore=tests/test_llm_connection.py --ignore=tests/test_database_health.py`. Lượt cuối: **{test_summary}**; [log](../data_pipeline/data/audit/{test_log_name}). Hai tệp tích hợp API/DB nằm ngoài audit nguồn, không gọi để tránh phụ thuộc dịch vụ bên ngoài.', '',
        'Các công cụ audit bổ sung chỉ ghi vào audit/: `audit_source_downloads.py` (GET/--attachments), `audit_extract_pdfs.py` (pypdf, giữ marker trang), `audit_pdf_ocr.swift` (macOS PDFKit/Vision, tiếng Việt vi-VT theo danh sách hỗ trợ máy), `audit_dataset_lineage.py`, `audit_official_articles.py`, `write_legal_source_audit.py`. Chuẩn bị snapshot hash trước khi chạy lại lineage; giữ bản sources hiện tại để tái lập vì nguồn web có thể đổi. Các nguồn trạng thái bổ sung được liệt kê đầy đủ trong status_download_manifest.json/status_attachment_manifest.json.', '',
        'SHA-256 chỉ kiểm tra tính bất biến và liên kết tệp; không so hash TXT với PDF để tuyên bố nội dung pháp luật giống nhau. Không có sửa đổi hoặc ghi đè corpus gốc trong lần audit này.', ''])
    report = ROOT / 'docs/legal_dataset_source_audit.md'
    report.write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps({'report':str(report.relative_to(ROOT)), 'findings':len(findings),
                      'severity_counts':dict(counts), 'document_verdicts':dict(collections.Counter(state.values()))},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
