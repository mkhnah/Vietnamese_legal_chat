#!/usr/bin/env python3
"""
Test Suite: test_statutory_tree_integrity.py
Priority Validation:
  1. Đối chiếu nội dung nguồn với nội dung tái dựng từ AST (Vocabulary Recall = 100%).
  2. Kiểm tra danh sách Điều thiếu/trùng theo từng văn bản (0 duplicates, strictly continuous).
  3. Kiểm tra tính nhất quán của cây và context_path (0 structural errors, non-broken lineage).
"""

import sys
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.audit_statutory_trees import (
    run_three_priority_audits,
    VERIFICATION_REPORT_PATH
)


@pytest.fixture(scope="module")
def audit_results():
    return run_three_priority_audits()


def test_source_vs_ast_content_fidelity(audit_results):
    """Nhiệm vụ 1: 15/15 văn bản đạt Vocabulary Recall = 100% (Zero Information Loss)."""
    fidelity = audit_results["fidelity_results"]
    assert len(fidelity) == 15
    for item in fidelity:
        assert item["status"] == "PASS", f"Fidelity failed on {item['stem']}"
        assert item["vocab_recall"] == 100.0, f"Vocabulary loss on {item['stem']}: recall = {item['vocab_recall']}%"
        assert item["missing_words_count"] == 0, f"Missing {item['missing_words_count']} words in {item['stem']}"


def test_article_completeness_and_zero_duplicates(audit_results):
    """Nhiệm vụ 2: Không có bất kỳ Điều luật nào bị trùng lặp trong cả 15 văn bản."""
    articles = audit_results["article_continuity_results"]
    assert len(articles) == 15
    for item in articles:
        assert item["status"] == "PASS", f"Article continuity failed on {item['stem']}"
        assert len(item["duplicates"]) == 0, f"Duplicate articles in {item['stem']}: {item['duplicates']}"

        # Kiểm tra tính liên tục đối với các văn bản toàn văn
        if item["stem"] != "08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH":
            assert len(item["gaps"]) == 0, f"Unexpected gaps in {item['stem']}: {item['gaps']}"


def test_tree_and_context_path_consistency(audit_results):
    """Nhiệm vụ 3: Cây AST và context_path đạt tính nhất quán 100% (0 lỗi cấu trúc)."""
    trees = audit_results["tree_integrity_results"]
    assert len(trees) == 15
    for item in trees:
        assert item["status"] == "PASS", f"Tree integrity failed on {item['stem']}"
        assert item["errors_count"] == 0, f"Structure errors on {item['stem']}: {item['sample_errors']}"
        assert item["total_nodes"] == item["unique_node_ids"], f"ID collisions on {item['stem']}"


def test_verification_report_generated():
    """Báo cáo khoa học statutory_tree_verification_report.md tồn tại và không rỗng."""
    assert VERIFICATION_REPORT_PATH.exists()
    assert VERIFICATION_REPORT_PATH.stat().st_size > 2000
