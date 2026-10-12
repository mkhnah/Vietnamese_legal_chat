#!/usr/bin/env python3
"""
Test Suite: test_context_header_injection.py
Task: 4.1 - Cài đặt logic Context Header Injection & Structure-Aware Chunking

Kiểm thử toàn diện:
  1. Định dạng Header chuẩn đầy đủ (law_name, law_id, domain, chapter, section, article_number, article_title).
  2. Định dạng linh hoạt khi khuyết Chương / Mục (Decree 74/2024, Decision 2699).
  3. Định dạng Điều trong Phụ lục / Quy chế (Circular 10/2016, Decree 145/2020).
  4. Định dạng Điều trong Phần (Civil Code 2015).
  5. Định dạng khi khuyết Tiêu đề Điều (chỉ có ĐIỀU {article_number}).
  6. Kiểm tra ràng buộc bắt buộc (Fail-fast validation):
     - Thiếu law_name -> ValueError.
     - Thiếu law_id -> ValueError.
     - Thiếu article_number -> ValueError.
     - Content rỗng hoặc khoảng trắng -> ValueError.
     - Metadata không phải dict -> ValueError.
  7. Kiểm tra tính lũy đẳng (Idempotency): Gọi hàm 2 lần không chèn trùng lặp Header.
  8. Bảo toàn nguyên văn nội dung chunk (không cắt xén, không thay đổi từ ngữ).
  9. Đo token trên chính chunk_text cuối cùng (sau khi thêm Header) bằng BAAI/bge-m3.
  10. Thiết lập ngưỡng mục tiêu 800 tokens (soft target) so với giới hạn cứng 8.192 tokens của BGE-M3.
  11. Cơ chế fallback an toàn tại ranh giới đoạn/câu khi nội dung quá dài (không cắt cụt giữa câu).
  12. Bảo toàn phần dẫn nhập (clause intro) của Khoản khi tái lặp trong nhiều chunk con.
  13. Phân tách rạch ròi giữa Header hiển thị và Payload metadata lưu trữ (Vector DB Qdrant).
  14. Tính tương thích giữa data_pipeline và backend/src/splitter.py.
"""

import sys
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.structure_aware_chunker import (
    TARGET_CHUNK_TOKENS,
    MAX_MODEL_TOKENS,
    count_tokens,
    measure_chunk_tokens,
    inject_context_header,
    extract_context_header,
    format_content_with_intro,
    split_text_by_safe_boundaries,
    build_chunk_payload
)
from backend.src.splitter import (
    inject_context_header as backend_inject,
    measure_chunk_tokens as backend_measure
)


def test_standard_full_context_header():
    """Kiểm tra Header đầy đủ các tầng phân cấp."""
    meta = {
        "law_name": "Bộ luật Lao động 2019",
        "law_id": "45/2019/QH14",
        "domain": "labor",
        "chapter": "Chương III: Hợp đồng lao động",
        "section": "Mục 1: Giao kết hợp đồng lao động",
        "article_number": 13,
        "article_title": "Hợp đồng lao động"
    }
    content = "1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động..."

    result = inject_context_header(meta, content)
    expected_header = (
        "[VĂN BẢN: Bộ luật Lao động 2019 (45/2019/QH14) | LĨNH VỰC: labor | "
        "Chương III: Hợp đồng lao động | Mục 1: Giao kết hợp đồng lao động | "
        "ĐIỀU 13: Hợp đồng lao động]"
    )

    assert result.startswith(expected_header)
    assert f"{expected_header}\n\n{content}" == result


def test_header_without_chapter_and_section():
    """Kiểm tra khi văn bản không có Chương và không có Mục (NĐ 74/2024, QĐ 2699)."""
    meta = {
        "law_name": "Nghị định 74/2024/NĐ-CP",
        "law_id": "74/2024/NĐ-CP",
        "domain": "labor",
        "chapter": None,
        "section": None,
        "article_number": 1,
        "article_title": "Phạm vi điều chỉnh"
    }
    content = "Nghị định này quy định mức lương tối thiểu tháng và mức lương tối thiểu giờ..."

    result = inject_context_header(meta, content)
    expected_header = (
        "[VĂN BẢN: Nghị định 74/2024/NĐ-CP (74/2024/NĐ-CP) | LĨNH VỰC: labor | "
        "ĐIỀU 1: Phạm vi điều chỉnh]"
    )

    assert result.startswith(expected_header)
    assert "Chương" not in result
    assert "Mục" not in result
    assert "None" not in result
    assert f"{expected_header}\n\n{content}" == result


def test_header_with_annex():
    """Kiểm tra Điều trong Phụ lục / Quy chế đính kèm (TT 10/2016)."""
    meta = {
        "law_name": "Thông tư 10/2016/TT-BGDĐT",
        "law_id": "10/2016/TT-BGDĐT",
        "domain": "education",
        "is_annex": True,
        "annex_title": "Quy chế công tác học sinh, sinh viên",
        "chapter": "Chương I: Quy định chung",
        "article_number": 1,
        "article_title": "Phạm vi điều chỉnh"
    }
    content = "Quy chế này quy định về công tác học sinh, sinh viên..."

    result = inject_context_header(meta, content)
    expected_header = (
        "[VĂN BẢN: Thông tư 10/2016/TT-BGDĐT (10/2016/TT-BGDĐT) | LĨNH VỰC: education | "
        "Quy chế công tác học sinh, sinh viên | Chương I: Quy định chung | "
        "ĐIỀU 1: Phạm vi điều chỉnh]"
    )

    assert result.startswith(expected_header)
    assert "Quy chế công tác học sinh, sinh viên" in result


def test_header_with_part():
    """Kiểm tra Điều trong Phần (BLDS 2015)."""
    meta = {
        "law_name": "Bộ luật Dân sự 2015",
        "law_id": "91/2015/QH13",
        "domain": "housing",
        "part": "Phần thứ ba: NGHĨA VỤ VÀ HỢP ĐỒNG",
        "chapter": "Chương XVI: MỘT SỐ HỢP ĐỒNG THÔNG DỤNG",
        "section": "Mục 4: HỢP ĐỒNG THUÊ TÀI SẢN",
        "article_number": 472,
        "article_title": "Hợp đồng thuê tài sản"
    }
    content = "Hợp đồng thuê tài sản là sự thỏa thuận giữa các bên..."

    result = inject_context_header(meta, content)
    assert "Phần thứ ba: NGHĨA VỤ VÀ HỢP ĐỒNG" in result
    assert "Chương XVI: MỘT SỐ HỢP ĐỒNG THÔNG DỤNG" in result
    assert "ĐIỀU 472: Hợp đồng thuê tài sản" in result


def test_header_without_article_title():
    """Kiểm tra khi Điều không có tiêu đề (article_title is None hoặc rỗng)."""
    meta = {
        "law_name": "Quyết định 2699/QĐ-BCT",
        "law_id": "2699/QĐ-BCT",
        "domain": "housing",
        "article_number": 2,
        "article_title": None
    }
    content = "1. Quyết định này có hiệu lực thi hành từ ngày 11 tháng 10 năm 2024."

    result = inject_context_header(meta, content)
    expected_header = "[VĂN BẢN: Quyết định 2699/QĐ-BCT (2699/QĐ-BCT) | LĨNH VỰC: housing | ĐIỀU 2]"
    assert result.startswith(expected_header)
    assert f"{expected_header}\n\n{content}" == result


def test_fail_fast_validation():
    """Kiểm tra cơ chế bắt lỗi khi thiếu metadata bắt buộc hoặc content rỗng."""
    valid_meta = {
        "law_name": "Luật Giáo dục 2019",
        "law_id": "43/2019/QH14",
        "article_number": 1
    }
    valid_content = "Nội dung quy định..."

    # 1. Content rỗng
    with pytest.raises(ValueError, match="không được rỗng"):
        inject_context_header(valid_meta, "")
    with pytest.raises(ValueError, match="không được rỗng"):
        inject_context_header(valid_meta, "   \n\t  ")

    # 2. Metadata không phải dict
    with pytest.raises(ValueError, match="phải là một dictionary"):
        inject_context_header(None, valid_content)

    # 3. Thiếu law_name
    meta_no_name = {"law_id": "43/2019/QH14", "article_number": 1}
    with pytest.raises(ValueError, match="law_name"):
        inject_context_header(meta_no_name, valid_content)

    # 4. Thiếu law_id
    meta_no_id = {"law_name": "Luật Giáo dục 2019", "article_number": 1}
    with pytest.raises(ValueError, match="law_id"):
        inject_context_header(meta_no_id, valid_content)

    # 5. Thiếu article_number
    meta_no_num = {"law_name": "Luật Giáo dục 2019", "law_id": "43/2019/QH14"}
    with pytest.raises(ValueError, match="article_number"):
        inject_context_header(meta_no_num, valid_content)


def test_idempotency_prevents_duplicate_headers():
    """Kiểm tra tính lũy đẳng: Gọi hàm nhiều lần không làm trùng lặp Header."""
    meta = {
        "law_name": "Bộ luật Lao động 2019",
        "law_id": "45/2019/QH14",
        "domain": "labor",
        "article_number": 13,
        "article_title": "Hợp đồng lao động"
    }
    content = "1. Hợp đồng lao động là sự thỏa thuận..."

    # Lần 1: Tạo chunk có Header
    chunk_with_header = inject_context_header(meta, content)

    # Lần 2: Gọi tiếp trên chunk đã có Header
    re_injected = inject_context_header(meta, chunk_with_header)

    # Phải bằng nhau tuyệt đối, không có 2 lần [VĂN BẢN: ... ]
    assert re_injected == chunk_with_header
    assert re_injected.count("[VĂN BẢN:") == 1


def test_content_verbatim_preservation():
    """Kiểm tra nội dung chunk được bảo toàn nguyên vẹn từng ký tự."""
    meta = {
        "law_name": "Nghị định 145/2020/NĐ-CP",
        "law_id": "145/2020/NĐ-CP",
        "article_number": 53
    }
    raw_content = "4.\nNội dung Khoản có số hiệu đứng riêng dòng và ký tự đặc biệt % & # @."
    result = inject_context_header(meta, raw_content)

    # Tách Header và Body
    parts = result.split("\n\n", 1)
    assert len(parts) == 2
    assert parts[1] == raw_content


def test_extract_context_header():
    """Kiểm tra hàm tiện ích trích xuất Header."""
    text_with_header = "[VĂN BẢN: BLLD 2019 (45/2019/QH14) | ĐIỀU 1]\n\nNội dung..."
    extracted = extract_context_header(text_with_header)
    assert extracted == "[VĂN BẢN: BLLD 2019 (45/2019/QH14) | ĐIỀU 1]"

    text_no_header = "Chỉ có nội dung văn bản thuần túy..."
    assert extract_context_header(text_no_header) is None


# ==============================================================================
# CÁC TEST CASES NÂNG CAO THEO 4 NGUYÊN TẮC CỐT LÕI
# ==============================================================================

def test_measure_chunk_tokens_after_header_injection():
    """
    Nguyên tắc 1: Đo token trên chính chunk_text cuối cùng sau khi đã tiêm Header.
    Số token của chunk_text bắt buộc phải lớn hơn số token của raw_content.
    """
    meta = {
        "law_name": "Bộ luật Lao động 2019",
        "law_id": "45/2019/QH14",
        "domain": "labor",
        "chapter": "Chương III: Hợp đồng lao động",
        "article_number": 13,
        "article_title": "Hợp đồng lao động"
    }
    raw_content = "1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động."

    raw_tokens = count_tokens(raw_content)
    total_chunk_tokens = measure_chunk_tokens(meta, raw_content)

    assert total_chunk_tokens > raw_tokens
    # Header chiếm thêm khoảng 40 - 150 tokens
    diff = total_chunk_tokens - raw_tokens
    assert 30 <= diff <= 200

    # Kiểm tra tính tương thích qua backend
    backend_tokens = backend_measure(meta, raw_content)
    assert backend_tokens == total_chunk_tokens


def test_soft_target_vs_model_capacity_constants():
    """Kiểm tra các hằng số quy chuẩn về kích thước token."""
    assert TARGET_CHUNK_TOKENS == 800
    assert MAX_MODEL_TOKENS == 8192
    assert TARGET_CHUNK_TOKENS < MAX_MODEL_TOKENS


def test_safe_boundary_splitting_no_sentence_breaking():
    """
    Nguyên tắc 2: Cơ chế fallback chia nhỏ tại ranh giới đoạn/câu an toàn
    khi một đơn vị nhỏ nhất (Khoản/Điểm) vượt ngưỡng, không cắt cụt giữa câu.
    """
    # Tạo văn bản dài gồm 3 câu rõ ràng
    s1 = "Câu thứ nhất quy định về nguyên tắc bảo đảm quyền lợi người lao động."
    s2 = "Câu thứ hai quy định về nghĩa vụ thực hiện hợp đồng lao động đã giao kết."
    s3 = "Câu thứ ba quy định về trách nhiệm bồi thường thiệt hại khi vi phạm cam kết."
    long_text = f"{s1}\n{s2}\n{s3}"

    # Đặt max_tokens nhỏ để kích hoạt chia tách an toàn
    chunks = split_text_by_safe_boundaries(long_text, max_tokens=25)
    assert len(chunks) >= 2

    # Không chunk nào bị cắt cụt giữa từ
    reconstructed = "\n".join(chunks)
    for sent in [s1, s2, s3]:
        assert sent in reconstructed


def test_format_content_with_intro_preservation():
    """
    Nguyên tắc 3: Bảo toàn phần dẫn nhập của Khoản khi phân tách các Điểm con.
    Không đánh số lại Điểm, giữ nguyên các từ điều kiện 'sau đây', 'bao gồm'.
    """
    intro = "12. Sửa đổi, bổ sung Điều 24 như sau: Quy chế trường đại học bao gồm nội dung sau đây:"
    point_group = "a) Số lượng và cơ cấu thành viên;\nb) Tiêu chuẩn hiệu trưởng trường đại học."

    formatted = format_content_with_intro(point_group, intro)
    assert formatted.startswith(intro)
    assert "sau đây:" in formatted
    assert "a) Số lượng" in formatted
    assert "b) Tiêu chuẩn" in formatted

    # Nếu văn bản đã chứa intro, không chèn lặp lại
    re_formatted = format_content_with_intro(formatted, intro)
    assert re_formatted == formatted
    assert re_formatted.count("12. Sửa đổi") == 1


def test_rich_payload_separation_for_qdrant():
    """
    Nguyên tắc 4: Tách biệt hoàn toàn Header văn bản và Payload có cấu trúc cho Qdrant.
    Payload phải chứa đầy đủ clause_ids, point_ids, chunk_index, status để filter cứng.
    """
    meta = {
        "law_id": "34/2018/QH14",
        "law_name": "Luật Giáo dục đại học sửa đổi 2018",
        "domain": "education",
        "chapter": "Chương II: TỔ CHỨC CƠ SỞ GIÁO DỤC ĐẠI HỌC",
        "article_number": 1,
        "article_title": "Sửa đổi, bổ sung một số điều của Luật Giáo dục đại học",
        "status": "Còn hiệu lực"
    }

    payload = build_chunk_payload(
        article_metadata=meta,
        clause_ids=[12],
        point_ids=["a", "b", "c"],
        chunk_index=2,
        total_chunks=5,
        clause_intro="12. Sửa đổi, bổ sung Điều 24 như sau:",
        is_intro_replicated=True,
        extra_payload={"source_file": "34_2018_QH14.txt"}
    )

    # Kiểm tra payload
    assert payload["law_id"] == "34/2018/QH14"
    assert payload["clause_ids"] == [12]
    assert payload["point_ids"] == ["a", "b", "c"]
    assert payload["chunk_index"] == 2
    assert payload["total_chunks"] == 5
    assert payload["is_intro_replicated"] is True
    assert payload["clause_intro"] == "12. Sửa đổi, bổ sung Điều 24 như sau:"
    assert payload["source_file"] == "34_2018_QH14.txt"


def test_backend_splitter_compatibility():
    """Kiểm tra tính tương thích khi import qua backend/src/splitter.py."""
    meta = {
        "law_name": "Bộ luật Dân sự 2015",
        "law_id": "91/2015/QH13",
        "article_number": 328,
        "article_title": "Đặt cọc"
    }
    res = backend_inject(meta, "Đặt cọc là việc...")
    assert res.startswith("[VĂN BẢN: Bộ luật Dân sự 2015 (91/2015/QH13)")


if __name__ == "__main__":
    pytest.main(["-v", __file__])
