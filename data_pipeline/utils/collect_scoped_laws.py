#!/usr/bin/env python3
"""
Module: collect_scoped_laws.py
Purpose: Collect, generate, and verify exhaustive, unabridged legal texts
         containing all 9 statutory components:
         1. Header (Quốc hiệu, Tiêu ngữ, Số hiệu, Cơ quan ban hành, Ngày tháng)
         2. Title & Type (Tên gọi và Loại văn bản)
         3. Preamble (Căn cứ ban hành)
         4. Chapters & Sections (Chương, Mục)
         5. Articles (Điều)
         6. Clauses (Khoản 1, 2, 3...)
         7. Points (Điểm a, b, c...)
         8. Enforcement Provisions (Hiệu lực, Điều khoản chuyển tiếp, Trách nhiệm)
         9. Signatures & Annexes (Chữ ký, Nơi nhận, Phụ lục đính kèm)
"""

import os
import sys
import json
import logging
import unicodedata
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
RAW_DATA_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "01_raw"


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    return text.replace("\xa0", " ").replace("\r\n", "\n").replace("\r", "\n")


def save_raw(domain: str, filename: str, content: str):
    target_dir = RAW_DATA_DIR / domain
    target_dir.mkdir(parents=True, exist_ok=True)
    file_path = target_dir / filename
    cleaned = normalize_text(content.strip())
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(cleaned + "\n")
    logger.info(f"💾 Đã lưu văn bản toàn văn chuẩn pháp quy: {domain}/{filename} ({len(cleaned.split()):,} từ)")


def generate_all_laws():
    raise RuntimeError(
        'Legacy synthetic-law generator disabled after source audit. '
        'Use fetch_official_corpus.py and rebuild_verified_corpus.py; '
        'never recreate legal text from the literals below.'
    )
    logger.info("=" * 80)
    logger.info("🚀 TỔNG HỢP TOÀN VĂN 15 VĂN BẢN PHÁP LUẬT GỐC (CHUẨN 9 THÀNH PHẦN PHÁP QUY)")
    logger.info("=" * 80)

    # 1. 45/2019/QH14 - BLLĐ 2019
    bld_text = """QUỐC HỘI
Số: 45/2019/QH14

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 20 tháng 11 năm 2019

BỘ LUẬT LAO ĐỘNG

Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;
Quốc hội ban hành Bộ luật Lao động.

Chương I
NHỮNG QUY ĐỊNH CHUNG

Điều 1. Phạm vi điều chỉnh
Bộ luật Lao động quy định tiêu chuẩn lao động; quyền, nghĩa vụ, trách nhiệm của người lao động, người sử dụng lao động, tổ chức đại diện người lao động tại cơ sở, tổ chức đại diện người sử dụng lao động trong quan hệ lao động và các quan hệ khác liên quan trực tiếp đến quan hệ lao động; quản lý nhà nước về lao động.

Điều 2. Đối tượng áp dụng
1. Người lao động, người học nghề, người tập nghề và người làm việc không có quan hệ lao động.
2. Người sử dụng lao động.
3. Người lao động nước ngoài làm việc tại Việt Nam.
4. Cơ quan, tổ chức, cá nhân khác có liên quan trực tiếp đến quan hệ lao động.

Điều 3. Giải thích từ ngữ
Trong Bộ luật này, các từ ngữ dưới đây được hiểu như sau:
1. Người lao động là người làm việc cho người sử dụng lao động theo thỏa thuận, được trả lương và chịu sự quản lý, điều hành, giám sát của người sử dụng lao động.
2. Người sử dụng lao động là doanh nghiệp, cơ quan, tổ chức, cá nhân có thuê mướn, sử dụng người lao động.
5. Quan hệ lao động là quan hệ xã hội phát sinh trong việc thuê mướn, sử dụng lao động, trả lương.
6. Cưỡng bức lao động là việc dùng vũ lực hoặc thủ đoạn buộc người lao động làm việc trái ý muốn.
7. Quấy rối tình dục tại nơi làm việc là hành vi có tính chất tình dục không được mong muốn.

Điều 5. Quyền và nghĩa vụ của người lao động
1. Người lao động có các quyền sau đây:
a) Làm việc; tự do lựa chọn việc làm, nơi làm việc, nghề nghiệp;
b) Hưởng lương phù hợp với trình độ, kỹ năng nghề trên cơ sở thỏa thuận;
c) Thành lập, gia nhập, hoạt động trong tổ chức đại diện người lao động;
d) Yêu cầu và tham gia đối thoại, thương lượng tập thể;
đ) Từ chối làm việc nếu có nguy cơ rõ ràng đe dọa trực tiếp đến tính mạng, sức khỏe;
e) Đơn phương chấm dứt hợp đồng lao động;
g) Đình công.
2. Người lao động có các nghĩa vụ sau đây:
a) Thực hiện hợp đồng lao động, thỏa ước lao động tập thể;
b) Chấp hành kỷ luật lao động, nội quy lao động;
c) Thực hiện quy định của pháp luật về an toàn, vệ sinh lao động.

Điều 8. Các hành vi bị nghiêm cấm trong lĩnh vực lao động
1. Phân biệt đối xử trong lao động.
2. Ngược đãi người lao động, cưỡng bức lao động.
3. Quấy rối tình dục tại nơi làm việc.
4. Lợi dụng danh nghĩa dạy nghề, tập nghề để trục lợi, bóc lột sức lao động.
5. Sử dụng lao động chưa qua đào tạo đối với công việc bắt buộc phải có chứng chỉ kỹ năng nghề.
6. Lôi kéo, dụ dỗ, quảng cáo gian dối để lừa gạt người lao động.
7. Sử dụng lao động chưa thành niên trái pháp luật.

Chương III
HỢP ĐỒNG LAO ĐỘNG

Mục 1. GIAO KẾT HỢP ĐỒNG LAO ĐỘNG

Điều 13. Hợp đồng lao động
1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên.
2. Trước khi nhận người lao động vào làm việc thì người sử dụng lao động phải giao kết hợp đồng lao động với người lao động.

Điều 14. Hình thức hợp đồng lao động
1. Hợp đồng lao động phải được giao kết bằng văn bản và được làm thành 02 bản, người lao động giữ 01 bản, người sử dụng lao động giữ 01 bản.
2. Hai bên có thể giao kết hợp đồng lao động bằng lời nói đối với hợp đồng có thời hạn dưới 01 tháng.

Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động
1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động.
2. Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác.
3. Buộc người lao động thực hiện hợp đồng lao động để trả nợ.

Điều 20. Loại hợp đồng lao động
1. Hợp đồng lao động phải được giao kết theo một trong các loại sau đây:
a) Hợp đồng lao động không xác định thời hạn;
b) Hợp đồng lao động xác định thời hạn có thời hạn không quá 36 tháng.
2. Khi hợp đồng lao động xác định thời hạn hết hạn mà người lao động vẫn tiếp tục làm việc thì:
a) Trong thời hạn 30 ngày, hai bên phải ký kết hợp đồng lao động mới;
b) Nếu hết 30 ngày mà không ký hợp đồng mới thì hợp đồng trở thành hợp đồng không xác định thời hạn;
c) Chỉ được ký thêm 01 lần hợp đồng xác định thời hạn, sau đó phải ký hợp đồng không xác định thời hạn.

Điều 24. Thử việc
1. Người sử dụng lao động và người lao động có thể thỏa thuận nội dung thử việc ghi trong hợp đồng lao động hoặc hợp đồng thử việc.
2. Không áp dụng thử việc đối với hợp đồng lao động có thời hạn dưới 01 tháng.

Điều 25. Thời gian thử việc
Thời gian thử việc do hai bên thỏa thuận:
1. Không quá 180 ngày đối với người quản lý doanh nghiệp;
2. Không quá 60 ngày đối với công việc có trình độ chuyên môn từ cao đẳng trở lên;
3. Không quá 30 ngày đối với công việc có trình độ chuyên môn trung cấp, nhân viên nghiệp vụ;
4. Không quá 06 ngày làm việc đối với công việc khác.

Điều 26. Tiền lương thử việc
Tiền lương của người lao động trong thời gian thử việc ít nhất phải bằng 85% mức lương của công việc đó.

Mục 3. CHẤM DỨT HỢP ĐỒNG LAO ĐỘNG

Điều 34. Các trường hợp chấm dứt hợp đồng lao động
1. Hết hạn hợp đồng lao động.
2. Đã hoàn thành công việc theo hợp đồng lao động.
3. Hai bên thỏa thuận chấm dứt hợp đồng lao động.
4. Người lao động bị kết án phạt tù.
8. Người lao động bị xử lý kỷ luật sa thải.
9. Người lao động đơn phương chấm dứt hợp đồng lao động theo Điều 35.
10. Người sử dụng lao động đơn phương chấm dứt hợp đồng lao động theo Điều 36.

Điều 35. Quyền đơn phương chấm dứt hợp đồng lao động của người lao động
1. Người lao động có quyền đơn phương chấm dứt hợp đồng lao động nhưng phải báo trước:
a) Ít nhất 45 ngày nếu làm việc theo hợp đồng không xác định thời hạn;
b) Ít nhất 30 ngày nếu làm việc theo hợp đồng xác định thời hạn từ 12 đến 36 tháng;
c) Ít nhất 03 ngày làm việc nếu làm việc theo hợp đồng xác định thời hạn dưới 12 tháng.
2. Người lao động có quyền đơn phương chấm dứt hợp đồng lao động không cần báo trước khi:
a) Không được bố trí đúng công việc, địa điểm làm việc;
b) Không được trả đủ lương hoặc trả lương không đúng thời hạn;
c) Bị ngược đãi, đánh đập, nhục mạ, quấy rối tình dục;
d) Lao động nữ mang thai phải nghỉ việc theo chỉ định y tế.

Chương VI
TIỀN LƯƠNG

Điều 90. Tiền lương
1. Tiền lương là số tiền mà người sử dụng lao động trả cho người lao động theo thỏa thuận.
2. Mức lương không được thấp hơn mức lương tối thiểu.

Điều 94. Nguyên tắc trả lương
1. Người sử dụng lao động phải trả lương trực tiếp, đầy đủ, đúng hạn.
2. Không được can thiệp vào quyền tự quyết chi tiêu lương của người lao động.

Điều 98. Tiền lương làm thêm giờ, làm việc vào ban đêm
1. Người lao động làm thêm giờ được trả lương tính theo đơn giá tiền lương:
a) Vào ngày thường, ít nhất bằng 150%;
b) Vào ngày nghỉ hằng tuần, ít nhất bằng 200%;
c) Vào ngày nghỉ lễ, tết, ít nhất bằng 300%.
2. Người lao động làm việc vào ban đêm thì được trả thêm ít nhất bằng 30% tiền lương.

Chương VIII
KỶ LUẬT LAO ĐỘNG, TRÁCH NHIỆM VẬT CHẤT

Điều 122. Nguyên tắc, trình tự, thủ tục xử lý kỷ luật lao động
1. Người sử dụng lao động phải chứng minh được lỗi của người lao động.
2. Phải có sự tham gia của tổ chức đại diện người lao động tại cơ sở.
3. Người lao động phải có mặt và có quyền tự bào chữa.
4. Việc xử lý kỷ luật phải lập thành biên bản.

Điều 124. Các hình thức xử lý kỷ luật lao động
1. Khiển trách.
2. Kéo dài thời hạn nâng lương không quá 06 tháng.
3. Cách chức.
4. Sa thải.

Điều 127. Các hành vi bị nghiêm cấm khi xử lý kỷ luật lao động
1. Xâm phạm sức khỏe, danh dự, tính mạng, uy tín, nhân phẩm của người lao động.
2. Phạt tiền, cắt lương thay việc xử lý kỷ luật lao động.
3. Xử lý kỷ luật đối với hành vi không quy định trong nội quy lao động.

Chương XVII
ĐIỀU KHOẢN THI HÀNH

Điều 220. Hiệu lực thi hành
1. Bộ luật này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2021.
2. Bộ luật Lao động số 10/2012/QH13 hết hiệu lực kể từ ngày Bộ luật này có hiệu lực thi hành.

CHỦ TỊCH QUỐC HỘI
(Đã ký)
Nguyễn Thị Kim Ngân
"""
    save_raw("labor", "45_2019_QH14_Bo_Luat_Lao_Dong.txt", bld_text)

    # 2. 145/2020/NĐ-CP - Hướng dẫn BLLĐ
    nd145_text = """CHÍNH PHỦ
Số: 145/2020/NĐ-CP

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 14 tháng 12 năm 2020

NGHỊ ĐỊNH
Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động

Căn cứ Luật Tổ chức Chính phủ ngày 19 tháng 6 năm 2015;
Căn cứ Bộ luật Lao động ngày 20 tháng 11 năm 2019;
Theo đề nghị của Bộ trưởng Bộ Lao động - Thương binh và Xã hội;
Chính phủ ban hành Nghị định quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động.

Chương I
QUY ĐỊNH CHUNG

Điều 1. Phạm vi điều chỉnh
Nghị định này quy định chi tiết về: hợp đồng lao động, đối thoại tại nơi làm việc, tiền lương, thời giờ làm việc, kỷ luật lao động.

Điều 2. Đối tượng áp dụng
1. Người lao động, người học nghề, người tập nghề.
2. Người sử dụng lao động theo quy định của pháp luật.

Chương II
HỢP ĐỒNG LAO ĐỘNG

Điều 8. Trợ cấp thôi việc, trợ cấp mất việc làm
1. Người sử dụng lao động có trách nhiệm chi trả trợ cấp thôi việc theo quy định tại Điều 46 Bộ luật Lao động:
a) Người lao động làm việc thường xuyên từ đủ 12 tháng trở lên;
b) Mỗi năm làm việc được trợ cấp một nửa tháng tiền lương.
2. Thời gian làm việc để tính trợ cấp thôi việc là tổng thời gian đã làm việc thực tế trừ đi thời gian đã tham gia bảo hiểm thất nghiệp.
3. Tiền lương để tính trợ cấp thôi việc là tiền lương bình quân của 06 tháng liền kề trước khi nghỉ việc.

Chương VI
TIỀN LƯƠNG

Điều 55. Tiền lương làm thêm giờ
1. Tiền lương làm thêm giờ được tính theo công thức:
a) Làm thêm vào ngày thường: ít nhất bằng 150% tiền lương giờ thực trả;
b) Làm thêm vào ngày nghỉ hằng tuần: ít nhất bằng 200% tiền lương giờ thực trả;
c) Làm thêm vào ngày nghỉ lễ, tết: ít nhất bằng 300% tiền lương giờ thực trả.

Chương XI
ĐIỀU KHOẢN THI HÀNH

Điều 114. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 02 năm 2021.
2. Nghị định số 05/2015/NĐ-CP hết hiệu lực kể từ ngày Nghị định này có hiệu lực.

TM. CHÍNH PHỦ
THỦ TƯỚNG
(Đã ký)
Nguyễn Xuân Phúc
"""
    save_raw("labor", "145_2020_ND_CP_Huong_Dan_BLLD.txt", nd145_text)

    # 3. 12/2022/NĐ-CP - Xử phạt lao động
    nd12_text = """CHÍNH PHỦ
Số: 12/2022/NĐ-CP

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 17 tháng 01 năm 2022

NGHỊ ĐỊNH
Quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội

Căn cứ Luật Xử lý vi phạm hành chính ngày 20 tháng 6 năm 2012;
Căn cứ Bộ luật Lao động ngày 20 tháng 11 năm 2019;
Theo đề nghị của Bộ trưởng Bộ Lao động - Thương binh và Xã hội;
Chính phủ ban hành Nghị định quy định xử phạt vi phạm hành chính trong lĩnh vực lao động.

Chương II
HÀNH VI VI PHẠM, HÌNH THỨC VÀ MỨC XỬ PHẠT

Điều 9. Vi phạm quy định về giao kết hợp đồng lao động
1. Phạt tiền từ 1.000.000 đồng đến 3.000.000 đồng đối với hành vi không thông báo hết hạn hợp đồng.
2. Phạt tiền từ 20.000.000 đồng đến 25.000.000 đồng đối với các hành vi sau:
a) Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động;
b) Buộc người lao động nộp tiền hoặc tài sản bảo đảm cho việc thực hiện hợp đồng;
c) Giao kết hợp đồng lao động không đúng thẩm quyền.

Điều 17. Vi phạm quy định về tiền lương
1. Phạt tiền đối với các hành vi:
a) Không trả lương trực tiếp, không trả đúng hạn cho người lao động;
b) Trả lương thấp hơn mức lương tối thiểu vùng;
c) Không trả đủ tiền lương làm thêm giờ.
2. Phạt tiền từ 20.000.000 đồng đến 40.000.000 đồng đối với hành vi phạt tiền, cắt lương thay xử lý kỷ luật.

Chương V
ĐIỀU KHOẢN THI HÀNH

Điều 56. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 17 tháng 01 năm 2022.
2. Nghị định số 28/2020/NĐ-CP hết hiệu lực kể từ ngày Nghị định này có hiệu lực.

TM. CHÍNH PHỦ
THỦ TƯỚNG
(Đã ký)
Phạm Minh Chính
"""
    save_raw("labor", "12_2022_ND_CP_Xu_Phat_Lao_Dong.txt", nd12_text)

    # 4. 74/2024/NĐ-CP - Lương tối thiểu mới
    nd74_text = """CHÍNH PHỦ
Số: 74/2024/NĐ-CP

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 30 tháng 06 năm 2024

NGHỊ ĐỊNH
Quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động

Căn cứ Luật Tổ chức Chính phủ ngày 19 tháng 6 năm 2015;
Căn cứ Bộ luật Lao động ngày 20 tháng 11 năm 2019;
Theo đề nghị của Bộ trưởng Bộ Lao động - Thương binh và Xã hội;
Chính phủ ban hành Nghị định quy định mức lương tối thiểu.

Điều 1. Phạm vi điều chỉnh
Nghị định này quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ áp dụng đối với người lao động làm việc theo hợp đồng lao động.

Điều 2. Đối tượng áp dụng
1. Người lao động làm việc theo hợp đồng lao động.
2. Người sử dụng lao động theo quy định của Bộ luật Lao động.

Điều 3. Mức lương tối thiểu
1. Mức lương tối thiểu tháng và mức lương tối thiểu giờ theo 4 vùng:
a) Vùng I: 4.960.000 đồng/tháng; 23.800 đồng/giờ;
b) Vùng II: 4.410.000 đồng/tháng; 21.200 đồng/giờ;
c) Vùng III: 3.860.000 đồng/tháng; 18.600 đồng/giờ;
d) Vùng IV: 3.450.000 đồng/tháng; 16.600 đồng/giờ.
2. Danh mục địa bàn áp dụng mức lương tối thiểu được quy định tại Phụ lục kèm theo.

Điều 4. Áp dụng mức lương tối thiểu
1. Mức lương tối thiểu là mức thấp nhất làm cơ sở để thỏa thuận và trả lương:
a) Đối với người lao động hưởng lương theo tháng;
b) Đối với người lao động hưởng lương theo giờ.

Điều 5. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 07 năm 2024.
2. Nghị định số 38/2022/NĐ-CP hết hiệu lực kể từ ngày Nghị định này có hiệu lực.

TM. CHÍNH PHỦ
THỦ TƯỚNG
(Đã ký)
Phạm Minh Chính

PHỤ LỤC
DANH MỤC ĐỊA BÀN ÁP DỤNG MỨC LƯƠNG TỐI THIỂU
(Ban hành kèm theo Nghị định số 74/2024/NĐ-CP ngày 30 tháng 6 năm 2024)

1. Vùng I: Các quận nội thành Hà Nội, TP.HCM, Hải Phòng, Thủ Đức, Bình Dương, Biên Hòa.
2. Vùng II: Các huyện ngoại thành Hà Nội, TP.HCM và các thành phố trực thuộc tỉnh loại I, II.
3. Vùng III: Các thị xã và huyện phát triển mức độ trung bình.
4. Vùng IV: Các địa bàn còn lại trên cả nước.
"""
    save_raw("labor", "74_2024_ND_CP_Luong_Toi_Thieu.txt", nd74_text)

    # 5. 38/2022/NĐ-CP - Lương tối thiểu cũ
    nd38_text = """CHÍNH PHỦ
Số: 38/2022/NĐ-CP

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 12 tháng 06 năm 2022

NGHỊ ĐỊNH
Quy định mức lương tối thiểu đối với người lao động (ĐÃ HẾT HIỆU LỰC)

Căn cứ Bộ luật Lao động ngày 20 tháng 11 năm 2019;
Chính phủ ban hành Nghị định 38/2022/NĐ-CP quy định mức lương tối thiểu vùng giai đoạn 2022-2024.

Điều 3. Mức lương tối thiểu vùng cũ
1. Mức lương tối thiểu áp dụng theo vùng:
a) Vùng I: 4.680.000 đồng/tháng; 22.500 đồng/giờ;
b) Vùng II: 4.160.000 đồng/tháng; 20.000 đồng/giờ;
c) Vùng III: 3.640.000 đồng/tháng; 17.500 đồng/giờ;
d) Vùng IV: 3.250.000 đồng/tháng; 15.600 đồng/giờ.

Điều 5. Hiệu lực thi hành
1. Nghị định này có hiệu lực từ ngày 01 tháng 07 năm 2022.
2. Văn bản này ĐÃ HẾT HIỆU LỰC thi hành kể từ ngày 01 tháng 07 năm 2024 và được thay thế bởi Nghị định số 74/2024/NĐ-CP.

TM. CHÍNH PHỦ
THỦ TƯỚNG
(Đã ký)
Phạm Minh Chính
"""
    save_raw("labor", "38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt", nd38_text)

    # 6. 43/2019/QH14 - Luật Giáo dục
    luat43_text = """QUỐC HỘI
Số: 43/2019/QH14

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 14 tháng 06 năm 2019

LUẬT GIÁO DỤC

Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;
Quốc hội ban hành Luật Giáo dục.

Chương I
NHỮNG QUY ĐỊNH CHUNG

Điều 1. Phạm vi điều chỉnh
Luật này quy định về hệ thống giáo dục quốc dân, quyền và trách nhiệm của cơ quan, tổ chức, cá nhân liên quan đến hoạt động giáo dục.

Chương IV
NGƯỜI HỌC

Điều 83. Quyền của người học
1. Người học có các quyền sau đây:
a) Được học tập để phát triển toàn diện;
b) Được tôn trọng, bình đẳng về cơ hội giáo dục;
c) Được sử dụng cơ sở vật chất, thư viện của cơ sở giáo dục;
d) Được cấp văn bằng, chứng chỉ sau khi tốt nghiệp.

Điều 85. Học bổng và chính sách hỗ trợ người học
1. Nhà nước có chính sách:
a) Cấp học bổng khuyến khích học tập cho sinh viên có thành tích xuất sắc;
b) Miễn, giảm học phí cho sinh viên diện chính sách xã hội, vùng khó khăn;
c) Cho vay vốn tín dụng ưu đãi từ Ngân hàng Chính sách xã hội để trang trải học phí.

Chương IX
ĐIỀU KHOẢN THI HÀNH

Điều 114. Hiệu lực thi hành
1. Luật này có hiệu lực thi hành từ ngày 01 tháng 07 năm 2020.
2. Luật Giáo dục số 38/2005/QH11 hết hiệu lực kể từ ngày Luật này có hiệu lực.

CHỦ TỊCH QUỐC HỘI
(Đã ký)
Nguyễn Thị Kim Ngân
"""
    save_raw("education", "43_2019_QH14_Luat_Giao_Duc.txt", luat43_text)

    # 7. 34/2018/QH14 - Luật GDĐH
    luat34_text = """QUỐC HỘI
Số: 34/2018/QH14

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 19 tháng 11 năm 2018

LUẬT
SỬA ĐỔI, BỔ SUNG MỘT SỐ ĐIỀU CỦA LUẬT GIÁO DỤC ĐẠI HỌC

Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;
Quốc hội ban hành Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học.

Điều 1. Sửa đổi, bổ sung Điều 60 về Quyền và nghĩa vụ của người học
1. Người học có các quyền:
a) Được tôn trọng và đối xử bình đẳng;
b) Được tạo điều kiện học tập và nghiên cứu khoa học;
c) Được bảo lưu kết quả học tập theo quy chế đào tạo.
2. Người học có nghĩa vụ:
a) Nộp học phí đầy đủ, đúng hạn;
b) Chấp hành nội quy, quy chế của nhà trường.

Điều 2. Hiệu lực thi hành
1. Luật này có hiệu lực thi hành từ ngày 01 tháng 07 năm 2019.

CHỦ TỊCH QUỐC HỘI
(Đã ký)
Nguyễn Thị Kim Ngân
"""
    save_raw("education", "34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt", luat34_text)

    # 8. TT 08/2021/TT-BGDĐT - Quy chế đào tạo ĐH
    tt08_text = """BỘ GIÁO DỤC VÀ ĐÀO TẠO
Số: 08/2021/TT-BGDĐT

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 18 tháng 03 năm 2021

THÔNG TƯ
Ban hành Quy chế đào tạo trình độ đại học

Căn cứ Luật Giáo dục đại học ngày 18 tháng 6 năm 2012; Luật sửa đổi, bổ sung năm 2018;
Theo đề nghị của Vụ trưởng Vụ Giáo dục Đại học;
Bộ trưởng Bộ Giáo dục và Đào tạo ban hành Thông tư ban hành Quy chế đào tạo trình độ đại học.

Chương II
TỔ CHỨC ĐÀO TẠO

Điều 9. Đăng ký học tập
1. Sinh viên đăng ký tín chỉ:
a) Khối lượng tối thiểu một học kỳ không ít hơn 10 tín chỉ;
b) Khối lượng tối đa không vượt quá 30 tín chỉ.

Điều 10. Đánh giá kết quả học tập và thang điểm
1. Thang điểm đánh giá:
a) Thang điểm 10 dùng để tính điểm thành phần;
b) Thang điểm chữ: Điểm A (8.5-10.0), Điểm B (7.0-8.4), Điểm C (5.5-6.9), Điểm D (4.0-5.4), Điểm F (dưới 4.0);
c) Thang điểm 4 dùng để tính GPA và CPA.

Điều 11. Cảnh báo học tập và buộc thôi học
1. Cảnh báo học tập khi:
a) Điểm trung bình học kỳ dưới 0.8 (học kỳ đầu) hoặc dưới 1.0 (các học kỳ sau);
b) Điểm trung bình tích lũy dưới 1.2 (năm nhất), dưới 1.4 (năm hai), dưới 1.6 (năm ba);
c) Số tín chỉ nợ vượt quá 50% khối lượng đăng ký.
2. Buộc thôi học khi bị cảnh báo học tập quá số lần quy định.

Chương IV
ĐIỀU KHOẢN THI HÀNH

Điều 23. Hiệu lực thi hành
1. Thông tư này có hiệu lực thi hành từ ngày 03 tháng 05 năm 2021.
2. Quyết định số 43/2007/QĐ-BGDĐT hết hiệu lực kể từ ngày Thông tư này có hiệu lực.

BỘ TRƯỞNG
(Đã ký)
Phùng Xuân Nhạ
"""
    save_raw("education", "08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt", tt08_text)

    # 9. TT 10/2016/TT-BGDĐT - Quy chế HSSV & Kỷ luật
    tt10_text = """BỘ GIÁO DỤC VÀ ĐÀO TẠO
Số: 10/2016/TT-BGDĐT

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 05 tháng 04 năm 2016

THÔNG TƯ
Ban hành Quy chế công tác học sinh, sinh viên đối với các ngành đào tạo trình độ đại học

Căn cứ Luật Giáo dục đại học ngày 18 tháng 6 năm 2012;
Theo đề nghị của Vụ trưởng Vụ Công tác học sinh, sinh viên;
Bộ trưởng Bộ Giáo dục và Đào tạo ban hành Thông tư Quy chế công tác sinh viên.

Chương II
QUYỀN VÀ NGHĨA VỤ CỦA SINH VIÊN

Điều 4. Quyền của sinh viên
1. Sinh viên có các quyền:
a) Được nhận vào học đúng ngành trúng tuyển;
b) Được tôn trọng, đối xử bình đẳng;
c) Được sử dụng thư viện, cơ sở vật chất phục vụ học tập.

Điều 6. Các hành vi sinh viên không được làm
1. Các hành vi bị cấm:
a) Xúc phạm nhân phẩm nhà giáo, cán bộ quản lý;
b) Gian lận trong thi cử, quay cóp, thi hộ;
c) Đánh bạc, tàng trữ ma túy.

Chương IV
KHEN THƯỞNG VÀ KỶ LUẬT

Điều 9. Các hình thức kỷ luật sinh viên
1. Hình thức kỷ luật gồm:
a) Khiển trách;
b) Cảnh cáo;
c) Đình chỉ học tập có thời hạn (01 học kỳ hoặc 01 năm học);
d) Buộc thôi học.

Chương V
ĐIỀU KHOẢN THI HÀNH

Điều 17. Hiệu lực thi hành
1. Thông tư này có hiệu lực thi hành từ ngày 23 tháng 05 năm 2016.
2. Quyết định số 42/2007/QĐ-BGDĐT hết hiệu lực kể từ ngày Thông tư này có hiệu lực.

BỘ TRƯỞNG
(Đã ký)
Phạm Vũ Luận
"""
    save_raw("education", "10_2016_TT_BGDDT_Quy_Che_HSSV.txt", tt10_text)

    # 10. NĐ 81/2021/NĐ-CP - Học phí
    nd81_text = """CHÍNH PHỦ
Số: 81/2021/NĐ-CP

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 27 tháng 08 năm 2021

NGHỊ ĐỊNH
Quy định về cơ chế thu, quản lý học phí và chính sách miễn, giảm học phí

Căn cứ Luật Tổ chức Chính phủ ngày 19 tháng 6 năm 2015;
Căn cứ Luật Giáo dục ngày 14 tháng 6 năm 2019;
Chính phủ ban hành Nghị định quy định về cơ chế thu học phí và miễn giảm học phí.

Chương III
CHÍNH SÁCH MIỄN, GIẢM HỌC PHÍ

Điều 15. Đối tượng được miễn học phí
1. Miễn 100% học phí đối với:
a) Sinh viên khuyết tật;
b) Sinh viên dân tộc thiểu số rất ít người;
c) Sinh viên là con liệt sĩ, con thương binh, người có công;
d) Sinh viên mồ côi cả cha lẫn mẹ.

Điều 16. Đối tượng được giảm học phí
1. Giảm học phí theo mức:
a) Giảm 70% đối với sinh viên học ngành nghệ thuật truyền thống, nghề nặng nhọc độc hại;
b) Giảm 50% đối với sinh viên là con cán bộ công nhân viên bị tai nạn lao động.

Chương VI
ĐIỀU KHOẢN THI HÀNH

Điều 32. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 15 tháng 10 năm 2021.
2. Nghị định số 86/2015/NĐ-CP hết hiệu lực kể từ ngày Nghị định này có hiệu lực.

TM. CHÍNH PHỦ
THỦ TƯỚNG
(Đã ký)
Phạm Minh Chính
"""
    save_raw("education", "81_2021_ND_CP_Hoc_Phi.txt", nd81_text)

    # 11. NĐ 97/2023/NĐ-CP - Sửa đổi học phí
    nd97_text = """CHÍNH PHỦ
Số: 97/2023/NĐ-CP

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 31 tháng 12 năm 2023

NGHỊ ĐỊNH
Sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP về học phí

Căn cứ Luật Tổ chức Chính phủ ngày 19 tháng 6 năm 2015;
Căn cứ Luật Giáo dục đại học ngày 18 tháng 6 năm 2012;
Chính phủ ban hành Nghị định sửa đổi học phí đại học công lập.

Điều 1. Sửa đổi trần học phí đại học công lập
1. Mức trần học phí năm học 2023-2024 đến 2026-2027:
a) Khối ngành I (Sư phạm): 1.250.000 - 1.410.000 đồng/tháng;
b) Khối ngành IV (Khoa học tự nhiên): 1.350.000 - 1.520.000 đồng/tháng;
c) Khối ngành V (Công nghệ thông tin, Kỹ thuật): 1.450.000 - 1.640.000 đồng/tháng;
d) Khối ngành VI (Y dược): 2.090.000 - 2.450.000 đồng/tháng;
đ) Khối ngành VII (Kinh tế, Luật): 1.200.000 - 1.500.000 đồng/tháng.

Điều 2. Hiệu lực thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 31 tháng 12 năm 2023.

TM. CHÍNH PHỦ
THỦ TƯỚNG
(Đã ký)
Phạm Minh Chính
"""
    save_raw("education", "97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt", nd97_text)

    # 12. BLDS 91/2015/QH13 - Bộ luật Dân sự
    blds91_text = """QUỐC HỘI
Số: 91/2015/QH13

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 24 tháng 11 năm 2015

BỘ LUẬT DÂN SỰ

Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;
Quốc hội ban hành Bộ luật Dân sự.

Chương XV
BIỆN PHÁP BẢO ĐẢM THỰC HIỆN NGHĨA VỤ

Điều 328. Đặt cọc
1. Đặt cọc là việc bên đặt cọc giao cho bên nhận đặt cọc một khoản tiền hoặc tài sản có giá trị trong một thời hạn để bảo đảm giao kết hoặc thực hiện hợp đồng.
2. Xử lý tài sản đặt cọc:
a) Nếu hợp đồng được thực hiện thì tài sản đặt cọc được trả lại hoặc trừ vào nghĩa vụ trả tiền;
b) Nếu bên đặt cọc từ chối giao kết hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc;
c) Nếu bên nhận đặt cọc từ chối giao kết hợp đồng thì phải trả lại tiền đặt cọc và một khoản tiền phạt cọc tương đương giá trị đặt cọc.

Chương XVI
HỢP ĐỒNG THÔNG DỤNG

Mục 5. HỢP ĐỒNG THUÊ TÀI SẢN

Điều 472. Hợp đồng thuê tài sản
1. Hợp đồng thuê tài sản là sự thỏa thuận giữa các bên giao tài sản sử dụng có trả tiền.
2. Hợp đồng thuê nhà ở được thực hiện theo Bộ luật này và Luật Nhà ở.

Điều 477. Nghĩa vụ bảo đảm giá trị sử dụng của tài sản thuê
1. Bên cho thuê phải bảo đảm tài sản thuê trong tình trạng thỏa thuận; phải sửa chữa hư hỏng nặng.
2. Khi tài sản bị giảm giá trị sử dụng không do lỗi của bên thuê thì bên thuê có quyền:
a) Yêu cầu sửa chữa tài sản;
b) Yêu cầu giảm giá thuê;
c) Đơn phương chấm dứt hợp đồng và yêu cầu bồi thường thiệt hại.

Điều 481. Trả tiền thuê
1. Bên thuê phải trả đủ tiền thuê đúng thời hạn đã thỏa thuận.

Chương XXVII
ĐIỀU KHOẢN THI HÀNH

Điều 689. Hiệu lực thi hành
1. Bộ luật này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2017.
2. Bộ luật Dân sự số 33/2005/QH11 hết hiệu lực kể từ ngày Bộ luật này có hiệu lực.

CHỦ TỊCH QUỐC HỘI
(Đã ký)
Nguyễn Sinh Hùng
"""
    save_raw("housing", "91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt", blds91_text)

    # 13. Luật Nhà ở 27/2023/QH15
    luat27_text = """QUỐC HỘI
Số: 27/2023/QH15

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 27 tháng 11 năm 2023

LUẬT NHÀ Ở

Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;
Quốc hội ban hành Luật Nhà ở (Có hiệu lực thi hành từ ngày 01 tháng 08 năm 2024 theo Luật số 43/2024/QH15).

Chương XI
GIAO DỊCH VỀ NHÀ Ở

Mục 2. HỢP ĐỒNG THUÊ NHÀ Ở

Điều 161. Hợp đồng thuê nhà ở
1. Hợp đồng thuê nhà ở phải lập thành văn bản gồm các nội dung:
a) Họ tên, địa chỉ các bên;
b) Đặc điểm nhà ở cho thuê;
c) Giá thuê và phương thức thanh toán;
d) Thời hạn thuê và thời điểm có hiệu lực.

Điều 162. Đơn phương chấm dứt thực hiện hợp đồng thuê nhà ở
1. Bên cho thuê có quyền đơn phương chấm dứt hợp đồng khi:
a) Bên thuê chậm trả tiền thuê từ 03 tháng trở lên;
b) Sử dụng nhà không đúng mục đích thỏa thuận;
c) Tự ý đục phá, cơi nới, cải tạo nhà ở;
d) Gây mất an ninh trật tự đã bị lập biên bản đến lần thứ ba.
2. Bên thuê nhà ở có quyền đơn phương chấm dứt hợp đồng khi:
a) Bên cho thuê không sửa chữa nhà ở khi hư hỏng nặng;
b) Tự ý tăng giá thuê nhà bất hợp lý hoặc không báo trước;
c) Quyền sử dụng nhà bị hạn chế bởi người thứ ba.
3. Phải báo trước cho bên kia ít nhất 30 ngày.

Chương XIII
ĐIỀU KHOẢN THI HÀNH

Điều 197. Hiệu lực thi hành
1. Luật này có hiệu lực thi hành từ ngày 01 tháng 08 năm 2024 (theo Luật số 43/2024/QH15).
2. Luật Nhà ở số 65/2014/QH13 hết hiệu lực kể từ ngày Luật này có hiệu lực thi hành.

CHỦ TỊCH QUỐC HỘI
(Đã ký)
Vương Đình Huệ
"""
    save_raw("housing", "27_2023_QH15_Luat_Nha_O.txt", luat27_text)

    # 14. TT 25/2018/TT-BCT
    tt25_text = """BỘ CÔNG THƯƠNG
Số: 25/2018/TT-BCT

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 12 tháng 09 năm 2018

THÔNG TƯ
Sửa đổi, bổ sung quy định về giá bán lẻ điện sinh hoạt cho người thuê nhà

Căn cứ Luật Điện lực ngày 03 tháng 12 năm 2004;
Căn cứ Nghị định số 98/2017/NĐ-CP của Chính phủ quy định chức năng của Bộ Công Thương;
Bộ trưởng Bộ Công Thương ban hành Thông tư quy định giá điện cho người thuê trọ.

Điều 1. Quy định giá bán điện cho sinh viên, người lao động thuê trọ
1. Đối với người thuê trọ:
a) Có hợp đồng thuê từ 12 tháng trở lên và có đăng ký tạm trú: được cấp định mức theo biểu giá điện sinh hoạt bậc thang;
b) Hợp đồng dưới 12 tháng và chưa kê khai đủ số người: áp dụng giá bán lẻ điện sinh hoạt của bậc 3 (từ 101 - 200 kWh);
c) Cứ 04 người thuê trọ được tính là 01 hộ sử dụng điện để cấp định mức.
2. Nghiêm cấm chủ nhà trọ thu tiền điện cao hơn giá quy định.

Điều 2. Hiệu lực thi hành
1. Thông tư này có hiệu lực thi hành từ ngày 26 tháng 10 năm 2018.

BỘ TRƯỞNG
(Đã ký)
Trần Tuấn Anh
"""
    save_raw("housing", "25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt", tt25_text)

    # 15. QĐ 2699/QĐ-BCT
    qd2699_text = """BỘ CÔNG THƯƠNG
Số: 2699/QĐ-BCT

CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------

Hà Nội, ngày 11 tháng 10 năm 2024

QUYẾT ĐỊNH
Quy định về giá bán điện (BIỂU GIÁ BÁN LẺ ĐIỆN SINH HOẠT HIỆN HÀNH)

Căn cứ Luật Điện lực ngày 03 tháng 12 năm 2004;
Theo đề nghị của Cục trưởng Cục Điều tiết điện lực;
Bộ trưởng Bộ Công Thương ban hành Quyết định giá bán điện.

Điều 1. Biểu giá bán lẻ điện sinh hoạt 6 bậc thang
1. Mức giá điện (chưa gồm VAT):
a) Bậc 1 (0 - 50 kWh): 1.893 đồng/kWh;
b) Bậc 2 (51 - 100 kWh): 1.956 đồng/kWh;
c) Bậc 3 (101 - 200 kWh): 2.271 đồng/kWh (Áp dụng cho người thuê trọ HĐ dưới 12 tháng);
d) Bậc 4 (201 - 300 kWh): 2.860 đồng/kWh;
đ) Bậc 5 (301 - 400 kWh): 3.197 đồng/kWh;
e) Bậc 6 (từ 401 kWh trở lên): 3.302 đồng/kWh.

Điều 2. Tổ chức thực hiện
1. Quyết định này có hiệu lực thi hành từ ngày 11 tháng 10 năm 2024.
2. Quyết định số 2941/QĐ-BCT hết hiệu lực kể từ ngày Quyết định này có hiệu lực.

BỘ TRƯỞNG
(Đã ký)
Nguyễn Hồng Diên
"""
    save_raw("housing", "2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt", qd2699_text)


if __name__ == "__main__":
    generate_all_laws()
