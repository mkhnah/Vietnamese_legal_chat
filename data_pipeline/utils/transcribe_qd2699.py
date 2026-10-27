#!/usr/bin/env python3
"""Checked transcription of QĐ2699, not generated legal rules.

Every paragraph/row below was read from the archived MOIT PDF pages 1–7.
Page 8 is blank. A physical source copy and rendered pages remain alongside it.
Formatting uses TSV; no rental conditions are added to the tariff table.
This is an agent source comparison, not an independent legal expert approval.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT/'data_pipeline/data/audit/remediation_20261026/official/QD_2699_QD_BCT'
PDF = ROOT/'data_pipeline/data/audit/sources/QD_2699_QD_BCT_attachment_1.pdf'

TEXT = """BỘ CÔNG THƯƠNG
CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
Số: 2699/QĐ-BCT
Hà Nội, ngày 11 tháng 10 năm 2024
QUYẾT ĐỊNH
Quy định về giá bán điện
BỘ TRƯỞNG BỘ CÔNG THƯƠNG
Căn cứ Nghị định số 96/2022/NĐ-CP ngày 29 tháng 11 năm 2022 của Chính phủ quy định chức năng, nhiệm vụ, quyền hạn và cơ cấu tổ chức của Bộ Công Thương; Nghị định số 105/2024/NĐ-CP ngày 01 tháng 8 năm 2024 của Chính phủ sửa đổi, bổ sung một số điều của Nghị định số 96/2022/NĐ-CP ngày 29 tháng 11 năm 2022 của Chính phủ quy định chức năng, nhiệm vụ, quyền hạn và cơ cấu tổ chức của Bộ Công Thương và Nghị định số 26/2018/NĐ-CP ngày 28 tháng 02 năm 2018 của Chính phủ về Điều lệ tổ chức và hoạt động của Tập đoàn Điện lực Việt Nam;
Căn cứ Luật Điện lực ngày 03 tháng 12 năm 2004; Luật sửa đổi, bổ sung một số điều của Luật Điện lực ngày 20 tháng 11 năm 2012;
Căn cứ Nghị định số 137/2013/NĐ-CP ngày 21 tháng 10 năm 2013 của Chính phủ quy định chi tiết thi hành một số điều của Luật Điện lực và Luật sửa đổi, bổ sung một số điều của Luật Điện lực;
Căn cứ Nghị định số 104/2022/NĐ-CP ngày 21 tháng 12 năm 2022 của Chính phủ sửa đổi, bổ sung một số điều của các nghị định liên quan đến việc nộp, xuất trình sổ hộ khẩu, sổ tạm trú giấy khi thực hiện thủ tục hành chính, cung cấp dịch vụ công;
Căn cứ Quyết định số 05/2024/QĐ-TTg ngày 26 tháng 3 năm 2024 của Thủ tướng Chính phủ quy định về cơ chế điều chỉnh mức giá bán điện lẻ bình quân;
Căn cứ Quyết định số 28/2014/QĐ-TTg ngày 07 tháng 4 năm 2014 của Thủ tướng Chính phủ quy định về cơ cấu biểu giá bán lẻ điện;
Căn cứ Quyết định số 02/2023/QĐ-TTg ngày 03 tháng 2 năm 2023 của Thủ tướng Chính phủ về khung giá của mức giá bán lẻ điện bình quân;
Căn cứ Thông tư số 16/2014/TT-BCT ngày 29 tháng 5 năm 2014 của Bộ trưởng Bộ Công Thương quy định về thực hiện giá bán điện; Thông tư số 25/2018/TT-BCT ngày 12 tháng 09 năm 2018 của Bộ trưởng Bộ Công Thương sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT; Thông tư số 06/2021/TT-BCT ngày 06 tháng 8 năm 2021 của Bộ trưởng Bộ Công Thương sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT; Thông tư số 09/2023/TT-BCT ngày 21 tháng 4 năm 2023 của Bộ trưởng Bộ Công Thương sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT và Thông tư số 25/2018/TT-BCT;
Quyết định số 1046/QĐ-EVN ngày 11 tháng 10 năm 2024 của Tập đoàn Điện lực Việt Nam về việc điều chỉnh mức giá bán lẻ điện bình quân;
Theo đề nghị của Cục trưởng Cục Điều tiết điện lực,
QUYẾT ĐỊNH:
Điều 1.
Ban hành giá bán lẻ điện cho các nhóm khách hàng sử dụng điện và giá bán điện cho các đơn vị bán lẻ điện tại Phụ lục kèm theo Quyết định này. Giá bán điện quy định tại Phụ lục kèm theo Quyết định này chưa bao gồm thuế giá trị gia tăng.
Điều 2.
Mức giá bán lẻ điện bình quân là 2.103,1159 đồng/kWh (chưa bao gồm thuế giá trị gia tăng).
Điều 3.
Thời gian áp dụng giá bán điện: từ ngày 11 tháng 10 năm 2024.
Điều 4.
Chánh Văn phòng Bộ, Cục trưởng Cục Điều tiết điện lực, Tổng giám đốc Tập đoàn Điện lực Việt Nam, các tổ chức, cá nhân có liên quan chịu trách nhiệm thi hành Quyết định này./.
KT. BỘ TRƯỞNG
THỨ TRƯỞNG
Trương Thanh Hoài
Phụ lục
GIÁ BÁN ĐIỆN
(Ban hành kèm theo Quyết định số 2699/QĐ-BCT ngày 11 tháng 10 năm 2024 của Bộ Công Thương)
"""


def main():
    rows=[]
    def row(page,number,label,price=''):
        rows.append({'page':page,'cells':[number,label,price]})
    def hours(page,values):
        for label,price in zip(['a) Giờ bình thường','b) Giờ thấp điểm','c) Giờ cao điểm'],values):
            row(page,'',label,price)
    labels=['Bậc 1: Cho kWh từ 0 - 50','Bậc 2: Cho kWh từ 51 - 100',
            'Bậc 3: Cho kWh từ 101 - 200','Bậc 4: Cho kWh từ 201 - 300',
            'Bậc 5: Cho kWh từ 301 - 400','Bậc 6: Cho kWh từ 401 trở lên']
    def tiers(page,values,last_page=None):
        for i,(label,price) in enumerate(zip(labels,values)):
            row(last_page if i==5 and last_page else page,'',label,price)
    row(3,'1','Giá bán lẻ điện cho các ngành sản xuất')
    row(3,'1.1','Cấp điện áp từ 110 kV trở lên');hours(3,['1.728','1.094','3.116'])
    row(3,'1.2','Cấp điện áp từ 22 kV đến dưới 110 kV');hours(3,['1.749','1.136','3.242'])
    row(3,'1.3','Cấp điện áp từ 6 kV đến dưới 22 kV');hours(3,['1.812','1.178','3.348'])
    row(3,'1.4','Cấp điện áp dưới 6 kV');hours(3,['1.896','1.241','3.474'])
    row(3,'2','Giá bán lẻ điện cho khối hành chính sự nghiệp')
    row(3,'2.1','Bệnh viện, nhà trẻ, mẫu giáo, trường phổ thông')
    row(3,'2.1.1','Cấp điện áp từ 6 kV trở lên','1.851')
    row(3,'2.1.2','Cấp điện áp dưới 6 kV','1.977')
    row(3,'2.2','Chiếu sáng công cộng; đơn vị hành chính sự nghiệp')
    row(3,'2.2.1','Cấp điện áp từ 6 kV trở lên','2.040')
    row(3,'2.2.2','Cấp điện áp dưới 6 kV','2.124')
    row(3,'3','Giá bán lẻ điện cho kinh doanh')
    row(3,'3.1','Cấp điện áp từ 22 kV trở lên');row(3,'','a) Giờ bình thường','2.755');row(4,'','b) Giờ thấp điểm','1.535');row(4,'','c) Giờ cao điểm','4.795')
    row(4,'3.2','Cấp điện áp từ 6 kV đến dưới 22 kV');hours(4,['2.965','1.746','4.963'])
    row(4,'3.3','Cấp điện áp dưới 6 kV');hours(4,['3.007','1.830','5.174'])
    row(4,'4','Giá bán lẻ điện cho sinh hoạt')
    row(4,'4.1','Giá bán lẻ điện sinh hoạt');tiers(4,['1.893','1.956','2.271','2.860','3.197','3.302'])
    row(4,'4.2','Giá bán lẻ điện sinh hoạt dùng công tơ thẻ trả trước','2.776')
    row(4,'5','Giá bán buôn điện nông thôn')
    row(4,'5.1','Giá bán buôn điện sinh hoạt');tiers(4,['1.581','1.644','1.789','2.218','2.513','2.617'])
    row(4,'5.2','Giá bán buôn điện cho mục đích khác','1.655')
    row(4,'6','Giá bán buôn điện khu tập thể, cụm dân cư')
    row(4,'6.1','Thành phố, thị xã')
    row(5,'6.1.1','Giá bán buôn điện sinh hoạt')
    row(5,'6.1.1.1','Trạm biến áp do Bên bán điện đầu tư');tiers(5,['1.768','1.831','2.072','2.623','2.960','3.059'])
    row(5,'6.1.1.2','Trạm biến áp do Bên mua điện đầu tư');tiers(5,['1.742','1.805','2.012','2.543','2.861','2.990'])
    row(5,'6.1.2','Giá bán buôn điện cho mục đích khác','1.669')
    row(5,'6.2','Thị trấn, huyện lỵ')
    row(5,'6.2.1','Giá bán buôn điện sinh hoạt')
    row(5,'6.2.1.1','Trạm biến áp do Bên bán điện đầu tư');tiers(5,['1.707','1.770','1.967','2.490','2.802','2.895'])
    row(5,'6.2.1.2','Trạm biến áp do Bên mua điện đầu tư');tiers(5,['1.681','1.744','1.924','2.386','2.703','2.794'],last_page=6)
    row(6,'6.2.2','Giá bán buôn điện cho mục đích khác','1.669')
    row(6,'7','Giá bán buôn điện cho tổ hợp thương mại - dịch vụ - sinh hoạt')
    row(6,'7.1','Giá bán buôn điện sinh hoạt');tiers(6,['1.858','1.919','2.227','2.805','3.136','3.238'])
    row(6,'7.2','Giá bán buôn điện cho mục đích khác');hours(6,['2.851','1.734','4.904'])
    row(6,'8','Giá bán buôn điện cho các khu công nghiệp, cụm công nghiệp')
    row(6,'8.1','Giá bán buôn điện tại thanh cái 110 kV của trạm biến áp 110 kV/35-22-10-6 kV')
    row(6,'8.1.1','Tổng công suất đặt các MBA của trạm biến áp lớn hơn 100 MVA');hours(6,['1.664','1.066','3.050'])
    row(6,'8.1.2','Tổng công suất đặt các MBA của trạm biến áp từ 50 MVA đến 100 MVA');hours(6,['1.657','1.035','3.037'])
    row(6,'8.1.3','Tổng công suất đặt các MBA của trạm biến áp dưới 50 MVA');row(6,'','a) Giờ bình thường','1.649');row(6,'','b) Giờ thấp điểm','1.030');row(7,'','c) Giờ cao điểm','3.018')
    row(7,'8.2','Giá bán buôn điện phía trung áp của trạm biến áp 110/35-22-10-6 kV')
    row(7,'8.2.1','Cấp điện áp từ 22 kV đến dưới 110 kV');hours(7,['1.717','1.115','3.181'])
    row(7,'8.2.2','Cấp điện áp từ 6 kV đến dưới 22 kV');hours(7,['1.779','1.155','3.284'])
    row(7,'9','Giá bán buôn điện cho chợ','2.687')
    header=['TT','Nhóm đối tượng khách hàng','Giá bán điện (đồng/kWh)']
    text=TEXT+'\t'.join(header)+'\n'+'\n'.join('\t'.join(r['cells']) for r in rows)+'\n'
    manifest=json.loads((ROOT/'data_pipeline/data/audit/attachment_download_manifest.json').read_text())
    source=next(r for r in manifest if r['label']=='QD_2699_QD_BCT_attachment_1')
    assert hashlib.sha256(PDF.read_bytes()).hexdigest()==source['sha256']
    result={'document_number':'2699/QĐ-BCT','text':text,
            'tables':[{'source_table_id':'tariffs','header':header,'rows':[r['cells'] for r in rows],
                       'row_source_pages':[r['page'] for r in rows]}],
            'source_files':[{'source_url':source['requested_url'],'file':str(PDF.relative_to(ROOT)),
                             'sha256':source['sha256']}],
            'review_method':'Agent visual transcription against all seven nonblank MOIT PDF pages; not independent expert review',
            'omissions':[{'scope':'administrative recipient list and visual signature/stamps','reason':'Non-normative; complete physical PDF retained'},{'scope':'PDF page 8','reason':'blank reverse page'}]}
    BASE.mkdir(exist_ok=True,parents=True)
    (BASE/'verified_transcription.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('QD2699 transcribed:',len(rows),'table rows; 4 original articles; no added tenancy conditions.')


if __name__=='__main__':main()
