#!/usr/bin/env python3
"""
Test Suite: test_sub_article_splitter.py
Task: 4.2 - Cài đặt logic Sub-article Splitter (Structure-Aware Chunking)

Kiểm thử toàn diện:
  1. Điều luật ngắn (<= 800 tokens) được giữ nguyên thành 1 chunk duy nhất (cấp 'article').
  2. Điều luật dài (> 800 tokens) có các Khoản được gom nhóm liền kề hợp lý (cấp 'clause_group').
  3. Khoản đơn lẻ dài (> 800 tokens) có Điểm được tách thành các nhóm Điểm (cấp 'point_group') và bảo toàn câu dẫn nhập.
  4. Điểm đơn lẻ hoặc khối văn bản quá dài kích hoạt cơ chế ngắt an toàn (cấp 'sentence_fallback').
  5. Điều luật không có Khoản (liền khối) được chia theo fallback tại ranh giới đoạn/câu an toàn.
  6. Phần dẫn nhập của Điều (preamble trước Khoản 1) được bảo toàn ở chunk đầu tiên.
  7. Điều thuộc Phụ lục/Quy chế sinh chunk_id và metadata 'is_annex' chuẩn xác.
  8. Kiểm tra tính đầy đủ của schema đầu ra trên từng chunk.
  9. Kiểm tra tính tương thích khi gọi từ backend/src/splitter.py.
"""

import sys
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.structure_aware_chunker import (
    TARGET_CHUNK_TOKENS,
    TARGET_GROUP_TOKENS,
    count_tokens,
    inject_context_header,
    split_article_to_chunks,
    split_all_articles_to_chunks
)
from backend.src.splitter import split_article_to_chunks as backend_split


def test_short_article_kept_as_single_chunk():
    """Điều luật <= 800 tokens được giữ nguyên 1 chunk duy nhất ở cấp 'article'."""
    record = {
        "law_id": "45/2019/QH14",
        "law_name": "Bộ luật Lao động 2019",
        "domain": "labor",
        "chapter": "Chương III: Hợp đồng lao động",
        "section": "Mục 1: Giao kết hợp đồng lao động",
        "article_number": 13,
        "article_title": "Hợp đồng lao động",
        "full_content": (
            "Điều 13. Hợp đồng lao động\n"
            "1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động.\n"
            "2. Trước khi nhận người lao động vào làm việc thì người sử dụng lao động phải giao kết hợp đồng lao động."
        ),
        "clauses": [
            {
                "clause_number": 1,
                "content": "Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động.",
                "points": []
            },
            {
                "clause_number": 2,
                "content": "Trước khi nhận người lao động vào làm việc thì người sử dụng lao động phải giao kết hợp đồng lao động.",
                "points": []
            }
        ],
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record)

    assert len(chunks) == 1
    chunk = chunks[0]
    assert chunk["chunk_level"] == "article"
    assert chunk["chunk_index"] == 1
    assert chunk["total_chunks"] == 1
    assert chunk["clause_ids"] == [1, 2]
    assert chunk["token_count"] <= TARGET_CHUNK_TOKENS
    assert chunk["chunk_id"] == "labor_45_2019_qh14_art13"
    assert "Hợp đồng lao động là sự thỏa thuận" in chunk["chunk_text"]


def test_long_article_split_into_clause_groups():
    """Điều luật dài có nhiều Khoản được chia thành các nhóm Khoản cấp 'clause_group'."""
    # Tạo 1 Điều luật giả lập gồm 6 Khoản dài
    long_clause_text = (
        "Quy định chi tiết về quyền và nghĩa vụ của các bên tham gia quan hệ pháp luật, "
        "bao gồm trách nhiệm bảo đảm an toàn, vệ sinh lao động và thực hiện đầy đủ các cam kết "
        "đã được ghi nhận trong thỏa ước lao động tập thể và hợp đồng lao động đã ký kết. " * 8
    )
    clauses = [
        {"clause_number": i, "content": f"Nội dung khoản {i}: {long_clause_text}", "points": []}
        for i in range(1, 7)
    ]
    full_content = "Điều 100. Quy định tổng hợp\n" + "\n".join(f"{c['clause_number']}. {c['content']}" for c in clauses)

    record = {
        "law_id": "45/2019/QH14",
        "law_name": "Bộ luật Lao động 2019",
        "domain": "labor",
        "chapter": "Chương VII",
        "article_number": 100,
        "article_title": "Quy định tổng hợp",
        "full_content": full_content,
        "clauses": clauses,
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record, max_article_tokens=800, target_group_tokens=600)

    assert len(chunks) > 1
    # Kiểm tra tất cả các Khoản được bao phủ
    covered_clauses = []
    for ch in chunks:
        assert ch["chunk_level"] in ("clause_group", "sentence_fallback")
        assert ch["token_count"] <= 850
        covered_clauses.extend(ch["clause_ids"])

    # Không mất Khoản nào
    assert set(covered_clauses) == {1, 2, 3, 4, 5, 6}


def test_long_clause_split_into_point_groups_with_intro():
    """Khoản dài (> 800 tokens) được tách thành các nhóm Điểm cấp 'point_group' và giữ câu dẫn nhập."""
    intro_sentence = "12. Sửa đổi, bổ sung Điều 24 như sau: Quy chế trường đại học công lập bao gồm nội dung sau đây:"
    point_text = "Nội dung quy định chi tiết về cơ cấu tổ chức và nhân sự của hội đồng trường đại học theo luật định. " * 12

    points = [
        {"point_number": "a", "content": f"Điểm a: {point_text}"},
        {"point_number": "b", "content": f"Điểm b: {point_text}"},
        {"point_number": "c", "content": f"Điểm c: {point_text}"},
        {"point_number": "d", "content": f"Điểm d: {point_text}"}
    ]
    clause_content = intro_sentence + "\n" + "\n".join(f"{p['point_number']}) {p['content']}" for p in points)

    record = {
        "law_id": "34/2018/QH14",
        "law_name": "Luật Giáo dục đại học sửa đổi 2018",
        "domain": "education",
        "chapter": "Chương II",
        "article_number": 1,
        "article_title": "Sửa đổi, bổ sung",
        "full_content": f"Điều 1. Sửa đổi, bổ sung\n{clause_content}",
        "clauses": [
            {
                "clause_number": 12,
                "content": clause_content,
                "points": points
            }
        ],
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record, max_article_tokens=800, target_group_tokens=600)

    assert len(chunks) > 1
    all_points_covered = []
    for ch in chunks:
        assert ch["chunk_level"] == "point_group"
        # Câu dẫn nhập phải có mặt ở mọi chunk con của Khoản 12
        assert "Quy chế trường đại học công lập bao gồm nội dung sau đây:" in ch["chunk_text"]
        assert ch.get("is_intro_replicated") is True
        all_points_covered.extend(ch["point_ids"])

    assert set(all_points_covered) == {"a", "b", "c", "d"}


def test_single_point_exceeding_threshold_triggers_sentence_fallback():
    """Điểm đơn lẻ vượt quá ngưỡng tokens kích hoạt fallback cấp 'sentence_fallback' tại ranh giới an toàn."""
    intro_sentence = "1. Tiêu chuẩn áp dụng bao gồm:"
    giant_point_sentence1 = "Câu thứ nhất quy định về điều kiện tiên quyết và tiêu chuẩn cơ sở vật chất bắt buộc. " * 20
    giant_point_sentence2 = "Câu thứ hai quy định về thủ tục thẩm định hồ sơ và trách nhiệm pháp lý của cơ quan xét duyệt. " * 20
    giant_point = f"{giant_point_sentence1}\n{giant_point_sentence2}"

    record = {
        "law_id": "81/2021/NĐ-CP",
        "law_name": "Nghị định 81/2021/NĐ-CP",
        "domain": "education",
        "article_number": 19,
        "article_title": "Thủ tục",
        "full_content": f"Điều 19. Thủ tục\n{intro_sentence}\na) {giant_point}",
        "clauses": [
            {
                "clause_number": 1,
                "content": f"{intro_sentence}\na) {giant_point}",
                "points": [{"point_number": "a", "content": giant_point}]
            }
        ],
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record, max_article_tokens=300, target_group_tokens=250, max_chunk_tokens=350)

    assert len(chunks) >= 2
    # Phải có ít nhất 1 chunk ở cấp sentence_fallback
    fallback_chunks = [ch for ch in chunks if ch["chunk_level"] == "sentence_fallback"]
    assert len(fallback_chunks) > 0
    # Câu dẫn nhập vẫn phải được bảo toàn
    for ch in chunks:
        assert "Tiêu chuẩn áp dụng bao gồm:" in ch["chunk_text"]


def test_article_without_clauses_fallback():
    """Điều luật dài không có Khoản (văn bản liền khối) được chia theo sentence_fallback."""
    long_para1 = "Đoạn văn thứ nhất quy định về chính sách ưu đãi đầu tư trong lĩnh vực giáo dục đại học. " * 15
    long_para2 = "Đoạn văn thứ hai quy định về nghĩa vụ tài chính và kiểm toán độc lập định kỳ hàng năm. " * 15
    full_text = f"Điều 50. Chính sách chung\n{long_para1}\n\n{long_para2}"

    record = {
        "law_id": "43/2019/QH14",
        "law_name": "Luật Giáo dục 2019",
        "domain": "education",
        "article_number": 50,
        "article_title": "Chính sách chung",
        "full_content": full_text,
        "clauses": [],
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record, max_article_tokens=300, target_group_tokens=250)

    assert len(chunks) >= 2
    for ch in chunks:
        assert ch["chunk_level"] == "sentence_fallback"
        assert ch["clause_ids"] == []


def test_article_preamble_preserved_in_first_chunk():
    """Phần văn bản mở đầu giữa tiêu đề Điều và Khoản 1 được bảo toàn ở chunk đầu tiên."""
    preamble = "Người sử dụng lao động có các quyền và nghĩa vụ sau đây theo luật định:"
    clause1 = "1. Yêu cầu người lao động chấp hành nội quy lao động."
    clause2 = "2. Thành lập tổ chức đối thoại tại nơi làm việc."

    record = {
        "law_id": "45/2019/QH14",
        "law_name": "Bộ luật Lao động 2019",
        "domain": "labor",
        "article_number": 6,
        "article_title": "Quyền và nghĩa vụ của người sử dụng lao động",
        "full_content": f"Điều 6. Quyền và nghĩa vụ\n{preamble}\n{clause1}\n{clause2}",
        "clauses": [
            {"clause_number": 1, "content": "Yêu cầu người lao động chấp hành nội quy lao động.", "points": []},
            {"clause_number": 2, "content": "Thành lập tổ chức đối thoại tại nơi làm việc.", "points": []}
        ],
        "status": "Còn hiệu lực"
    }

    # Đặt max_article_tokens nhỏ để kích hoạt chia tách
    chunks = split_article_to_chunks(record, max_article_tokens=40, target_group_tokens=30)

    assert len(chunks) >= 2
    # Chunk đầu tiên phải chứa phần dẫn nhập của Điều
    assert preamble in chunks[0]["chunk_text"]


def test_annex_article_chunk_id_and_metadata():
    """Điều trong Phụ lục sinh chunk_id có tiền tố annex và metadata is_annex = True."""
    record = {
        "law_id": "145/2020/NĐ-CP",
        "law_name": "Nghị định 145/2020/NĐ-CP",
        "domain": "labor",
        "is_annex": True,
        "annex_title": "Phụ lục III: Mẫu biểu cho thuê lại lao động",
        "article_number": 3,
        "article_title": "Thời hạn hiệu lực",
        "full_content": "Điều 3. Thời hạn hiệu lực\n1. Giấy phép có thời hạn tối đa 60 tháng.",
        "clauses": [
            {"clause_number": 1, "content": "Giấy phép có thời hạn tối đa 60 tháng.", "points": []}
        ],
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record)

    assert len(chunks) == 1
    chunk = chunks[0]
    assert chunk["is_annex"] is True
    assert chunk["annex_title"] == "Phụ lục III: Mẫu biểu cho thuê lại lao động"
    assert "annex" in chunk["chunk_id"]
    assert chunk["chunk_id"] == "labor_145_2020_n_cp_annex_art3"


def test_schema_completeness():
    """Mọi chunk sinh ra bắt buộc có đủ tất cả các trường theo schema Task 4.2."""
    record = {
        "law_id": "45/2019/QH14",
        "law_name": "Bộ luật Lao động 2019",
        "domain": "labor",
        "article_number": 1,
        "article_title": "Phạm vi điều chỉnh",
        "full_content": "Điều 1. Phạm vi điều chỉnh\nBộ luật này quy định tiêu chuẩn lao động.",
        "clauses": [],
        "status": "Còn hiệu lực"
    }

    chunks = split_article_to_chunks(record)
    assert len(chunks) == 1
    ch = chunks[0]

    required_fields = [
        "chunk_id", "law_id", "law_name", "domain",
        "article_number", "article_title", "chunk_index", "total_chunks",
        "chunk_level", "chunk_header", "chunk_text", "token_count",
        "clause_ids", "point_ids", "status"
    ]
    for field in required_fields:
        assert field in ch, f"Thiếu trường {field} trong chunk"


def test_backend_splitter_compatibility():
    """Kiểm tra re-export trong backend/src/splitter.py."""
    record = {
        "law_id": "91/2015/QH13",
        "law_name": "Bộ luật Dân sự 2015",
        "domain": "housing",
        "article_number": 328,
        "article_title": "Đặt cọc",
        "full_content": "Điều 328. Đặt cọc\n1. Đặt cọc là việc một bên giao cho bên kia.",
        "clauses": [{"clause_number": 1, "content": "Đặt cọc là việc một bên giao cho bên kia.", "points": []}],
        "status": "Còn hiệu lực"
    }

    res = backend_split(record)
    assert len(res) == 1
    assert res[0]["chunk_level"] == "article"


if __name__ == "__main__":
    pytest.main(["-v", __file__])
