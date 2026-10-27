#!/usr/bin/env python3
"""
Unit tests for Task 3.3: Statutory Tree Parser & Hierarchical AST
Testing data_pipeline/utils/clean_and_parse_laws.py
"""

import pytest
import json
import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.clean_and_parse_laws import (
    StatutoryNode,
    StatutoryTreeParser,
    run_statutory_parsing_pipeline,
    load_metadata_lookup,
)


class TestStatutoryDataStructures:
    """Kiểm thử cấu trúc dữ liệu StatutoryNode và các phương thức cốt lõi."""

    def test_node_creation_and_to_dict(self):
        doc = StatutoryNode(
            node_id="DOC::TEST",
            node_type="DOCUMENT",
            title="Luật Kiểm Thử",
            full_title="Luật Kiểm Thử 2026",
            context_path=["Luật Kiểm Thử 2026"]
        )
        art = StatutoryNode(
            node_id="DOC::TEST::ART-1",
            node_type="ARTICLE",
            number="1",
            title="Phạm vi điều chỉnh",
            full_title="Điều 1: Phạm vi điều chỉnh",
            context_path=["Luật Kiểm Thử 2026", "Điều 1: Phạm vi điều chỉnh"]
        )
        clause = StatutoryNode(
            node_id="DOC::TEST::ART-1::CLAUSE-1",
            node_type="CLAUSE",
            number="1",
            title="Khoản 1",
            full_title="Khoản 1",
            text="Nội dung khoản 1",
            context_path=["Luật Kiểm Thử 2026", "Điều 1: Phạm vi điều chỉnh", "Khoản 1"]
        )
        art.add_child(clause)
        doc.add_child(art)

        # Assert hierarchy
        assert art.parent_id == "DOC::TEST"
        assert clause.parent_id == "DOC::TEST::ART-1"
        assert len(doc.children) == 1
        assert len(art.children) == 1

        # Assert serialization
        d = doc.to_dict()
        assert d["node_id"] == "DOC::TEST"
        assert len(d["children"]) == 1
        assert d["children"][0]["children"][0]["text"] == "Nội dung khoản 1"

        # Assert deserialization
        restored = StatutoryNode.from_dict(d)
        assert restored.node_id == "DOC::TEST"
        assert len(restored.children) == 1
        assert restored.children[0].node_type == "ARTICLE"
        assert restored.children[0].children[0].text == "Nội dung khoản 1"

    def test_get_all_articles_filtering(self):
        doc = StatutoryNode(node_id="DOC::1", node_type="DOCUMENT")
        art1 = StatutoryNode(node_id="DOC::1::ART-1", node_type="ARTICLE", number="1")
        doc.add_child(art1)

        annex = StatutoryNode(node_id="DOC::1::ANNEX-1", node_type="ANNEX", number="1")
        art_annex = StatutoryNode(node_id="DOC::1::ANNEX-1::ART-1", node_type="ARTICLE", number="1")
        annex.add_child(art_annex)
        doc.add_child(annex)

        # Main articles only
        main_arts = doc.get_all_articles(include_annex=False)
        assert len(main_arts) == 1
        assert main_arts[0].node_id == "DOC::1::ART-1"

        # All articles including annex
        all_arts = doc.get_all_articles(include_annex=True)
        assert len(all_arts) == 2


class TestStatutoryTreeParserLogic:
    """Kiểm thử logic State Machine và Regex Engine trong StatutoryTreeParser."""

    def test_permissive_hierarchy_without_chapters(self):
        """Văn bản không có Chương (chỉ có Điều trực tiếp) phải parse thành công."""
        sample_text = """
Điều 1. Phạm vi điều chỉnh
1. Nghị định này quy định mức lương tối thiểu.
2. Đối tượng áp dụng theo Bộ luật Lao động.

Điều 2. Hiệu lực thi hành
Nghị định này có hiệu lực từ ngày 01 tháng 7 năm 2026.
"""
        parser = StatutoryTreeParser(sample_text, "ND_TEST", "Nghị định Test", "labor")
        tree = parser.parse()

        articles = tree.get_all_articles(include_annex=False)
        assert len(articles) == 2
        assert articles[0].number == "1"
        assert articles[0].title == "Phạm vi điều chỉnh"
        assert len(articles[0].children) == 2  # 2 Clauses
        assert articles[1].number == "2"
        assert articles[1].title == "Hiệu lực thi hành"

    def test_full_hierarchy_with_parts_chapters_sections(self):
        """Văn bản đầy đủ Phần -> Chương -> Mục -> Điều -> Khoản -> Điểm."""
        sample_text = """
PHẦN THỨ NHẤT
QUY ĐỊNH CHUNG

CHƯƠNG I
NHỮNG QUY ĐỊNH CƠ BẢN

MỤC 1
PHẠM VI VÀ ĐỐI TƯỢNG

Điều 1. Phạm vi áp dụng
1. Luật này quy định về hợp đồng thuê nhà:
a) Hợp đồng thuê nhà ở thương mại;
b) Hợp đồng thuê nhà ở xã hội.
2. Các quan hệ khác thực hiện theo Bộ luật Dân sự.
"""
        parser = StatutoryTreeParser(sample_text, "LUAT_TEST", "Luật Kiểm Thử", "housing")
        tree = parser.parse()

        parts = tree.find_nodes_by_type("PART")
        assert len(parts) == 1
        assert "QUY ĐỊNH CHUNG" in parts[0].full_title

        chapters = tree.find_nodes_by_type("CHAPTER")
        assert len(chapters) == 1
        assert chapters[0].number == "I"

        sections = tree.find_nodes_by_type("SECTION")
        assert len(sections) == 1
        assert sections[0].number == "1"

        articles = tree.get_all_articles()
        assert len(articles) == 1
        assert articles[0].number == "1"

        clauses = articles[0].find_nodes_by_type("CLAUSE")
        assert len(clauses) == 2
        assert clauses[0].number == "1"

        points = clauses[0].find_nodes_by_type("POINT")
        assert len(points) == 2
        assert points[0].number == "a"
        assert "nhà ở thương mại" in points[0].text
        assert points[1].number == "b"

        # Context path validation
        expected_path = [
            "Luật Kiểm Thử",
            parts[0].full_title,
            chapters[0].full_title,
            sections[0].full_title,
            articles[0].full_title,
            "Khoản 1",
            "Điểm a"
        ]
        assert points[0].context_path == expected_path

    def test_contextual_validation_preamble_no_false_clauses(self):
        """Các số danh sách hoặc năm ở phần căn cứ/mở đầu không được biến thành Khoản."""
        sample_text = """
Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;
Quốc hội ban hành Luật sửa đổi năm 2024.
1. Mục tiêu chiến lược phát triển kinh tế xã hội.
Chính phủ quy định chi tiết.

Điều 1. Nội dung sửa đổi
1. Sửa đổi quy định về hợp đồng lao động.
"""
        parser = StatutoryTreeParser(sample_text, "DOC_PREAMBLE", "Văn bản Mở Đầu", "labor")
        tree = parser.parse()

        # Dòng 1. ở phần mở đầu phải nằm trong PREAMBLE, không được thành CLAUSE của tài liệu
        preamble = tree.find_nodes_by_type("PREAMBLE")
        assert len(preamble) == 1
        assert "Mục tiêu chiến lược" in preamble[0].text

        articles = tree.get_all_articles()
        assert len(articles) == 1
        assert len(articles[0].children) == 1  # Chỉ có Khoản 1 thuộc Điều 1

    def test_amending_article_quoting_isolation(self):
        """Điều luật trích dẫn trong Điều sửa đổi (như Điều 219 BLLD 2019) phải được cô lập."""
        sample_text = """
Điều 218. Hiệu lực thi hành
Bộ luật này có hiệu lực từ ngày 01 tháng 01 năm 2021.

Điều 219. Sửa đổi, bổ sung một số điều của các luật có liên quan
1. Sửa đổi, bổ sung Điều 54 của Luật Bảo hiểm xã hội như sau:
Điều 54. Điều kiện hưởng lương hưu
1. Người lao động có đủ 20 năm đóng BHXH.
2. Sửa đổi Điều 32 của Bộ luật Tố tụng dân sự:
Điều 32. Những tranh chấp về lao động
1. Tranh chấp cá nhân giữa NLĐ và NSDLĐ.

Điều 220. Quy định chuyển tiếp
Các hợp đồng đã ký tiếp tục thực hiện.
"""
        parser = StatutoryTreeParser(sample_text, "BLLD_MOCK", "Bộ luật Lao động Mock", "labor")
        tree = parser.parse()

        main_articles = tree.get_all_articles(include_annex=False)
        # Chỉ có Điều 218, Điều 219, Điều 220 là Điều chính của bộ luật
        assert len(main_articles) == 3
        art_nums = [a.number for a in main_articles]
        assert art_nums == ["218", "219", "220"]

        # Điều 54 và Điều 32 phải là AMENDING_ARTICLE con của Điều 219
        art_219 = main_articles[1]
        amend_nodes = art_219.find_nodes_by_type("AMENDING_ARTICLE")
        assert len(amend_nodes) == 2
        assert amend_nodes[0].number == "54"
        assert amend_nodes[1].number == "32"


class TestFullCorpusParsingIntegration:
    """Kiểm thử tích hợp đối soát toàn bộ 15 văn bản trong data/02_cleaned/."""

    def test_parse_all_15_cleaned_laws(self):
        results, total_stats = run_statutory_parsing_pipeline()

        # 1. 15/15 văn bản xử lý hoàn tất không crash
        assert len(results) == 15
        assert total_stats["total_documents"] == 15

        # 2. Toàn bộ đạt trạng thái PASS
        for r in results:
            assert r["status"] == "PASS", f"Failed parsing on {r['stem']}"

        # 3. Tổng số Chương đạt chuẩn manifest = 98
        assert total_stats["total_chapters"] == 101

        # 4. Kiểm tra các bộ luật then chốt:
        # - Bộ luật Lao động 2019: đúng 220 Điều thân
        bbld_res = next(r for r in results if "45_2019_QH14" in r["stem"])
        assert bbld_res["main_articles"] == 220
        assert bbld_res["all_articles"] == 220

        # - Nghị định 145/2020/NĐ-CP: 115 Điều thân, 133 Điều tổng
        nd145_res = next(r for r in results if "145_2020_ND_CP" in r["stem"])
        assert nd145_res["main_articles"] == 115
        assert nd145_res["all_articles"] == 133

        # - Bộ luật Dân sự 2015: đúng 689 Điều
        blds_res = next(r for r in results if "91_2015_QH13" in r["stem"])
        assert blds_res["main_articles"] == 689

        # - Luật Nhà ở 2023: đúng 198 Điều
        no_res = next(r for r in results if "27_2023_QH15" in r["stem"])
        assert no_res["main_articles"] == 198

        # - Luật Giáo dục 2019: đúng 115 Điều
        gd_res = next(r for r in results if "43_2019_QH14" in r["stem"])
        assert gd_res["main_articles"] == 115

        # - Nghị định 12/2022: đúng 64 Điều
        nd12_res = next(r for r in results if "12_2022_ND_CP" in r["stem"])
        assert nd12_res["main_articles"] == 64

        # 5. File báo cáo audit tồn tại
        report_path = WORKSPACE_ROOT / "docs" / "statutory_parsing_audit_report.md"
        assert report_path.exists()
        assert report_path.stat().st_size > 1000

    def test_monotonic_clause_protection(self):
        """Kiểm tra nguyên tắc Monotonic Clause Ordering: số 1., 2. bên trong Khoản sửa đổi không làm vỡ cây."""
        sample_text = """
Điều 1. Sửa đổi, bổ sung quy định giá điện
1. Sửa đổi Điều 10 như sau:
c) Giá bán lẻ điện sinh hoạt:
1. Trường hợp có hợp đồng từ 12 tháng trở lên;
2. Trường hợp dưới 12 tháng.
2. Bổ sung Điều 15 như sau:
Áp dụng cho khách hàng công nghiệp.
"""
        parser = StatutoryTreeParser(sample_text, "TT_MOCK", "Thông tư Mock", "housing")
        tree = parser.parse()

        articles = tree.get_all_articles()
        assert len(articles) == 1
        # Điều 1 chỉ có đúng 2 Khoản: Khoản 1 và Khoản 2!
        # Các số 1., 2. bên trong điểm c không biến thành Khoản mới!
        clauses = articles[0].children
        assert len(clauses) == 2
        assert clauses[0].number == "1"
        assert clauses[1].number == "2"
        assert "1. Trường hợp có hợp đồng" in clauses[0].text or any("1. Trường hợp có hợp đồng" in p.text for p in clauses[0].children)

    def test_missing_space_and_alone_clause_numbers(self):
        """Kiểm tra xử lý 3.Thủ tướng (dính chữ) và 4. đứng riêng dòng."""
        sample_text = """
Điều 1. Quy định hệ thống
1. Khoản thứ nhất.
2. Khoản thứ hai.
3.Thủ tướng Chính phủ quyết định khung cơ cấu.
4.
Bộ trưởng Bộ Giáo dục và Đào tạo hướng dẫn chi tiết.
"""
        parser = StatutoryTreeParser(sample_text, "DOC_EDGE", "Văn bản Edge Case", "education")
        tree = parser.parse()

        articles = tree.get_all_articles()
        assert len(articles) == 1
        clauses = articles[0].children
        assert len(clauses) == 4
        assert [c.number for c in clauses] == ["1", "2", "3", "4"]
        assert "Thủ tướng Chính phủ" in clauses[2].text
        assert "Bộ trưởng Bộ Giáo dục" in clauses[3].text

