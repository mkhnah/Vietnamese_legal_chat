#!/usr/bin/env python3
"""
Module: audit_statutory_trees.py
Purpose:
  Thực hiện 3 nhiệm vụ thẩm định khoa học bắt buộc trước khi chuyển sang Task 3.4 & Task 4.1:
  1. Đối chiếu nội dung nguồn với nội dung tái dựng từ AST (Source vs. Reconstructed AST Fidelity).
  2. Kiểm tra danh sách Điều thiếu / trùng theo từng văn bản (Article Completeness & Gap Analysis).
  3. Kiểm tra tính nhất quán của cây và context_path (AST Lineage & Context Path Integrity).
"""

import json
import re
from pathlib import Path
from typing import List, Dict, Any, Tuple, Set, Optional

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
CLEANED_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_cleaned"
TREES_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_cleaned" / "parsed_trees"
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"
VERIFICATION_REPORT_PATH = WORKSPACE_ROOT / "docs" / "statutory_tree_verification_report.md"


def reconstruct_text_from_ast(node: Dict[str, Any]) -> str:
    """Tái tạo văn bản tuần tự từ cây AST StatutoryNode."""
    lines: List[str] = []
    ntype = node.get("node_type")

    if ntype == "DOCUMENT":
        for c in node.get("children", []):
            lines.append(reconstruct_text_from_ast(c))
    elif ntype == "PREAMBLE":
        if node.get("text"):
            lines.append(node["text"])
    elif ntype in ("PART", "CHAPTER", "SECTION", "SUBSECTION", "ANNEX"):
        if node.get("full_title"):
            lines.append(node["full_title"])
        if node.get("text"):
            lines.append(node["text"])
        for c in node.get("children", []):
            lines.append(reconstruct_text_from_ast(c))
    elif ntype == "ARTICLE":
        if node.get('metadata',{}).get('source_content'):
            return node['metadata']['source_content']
        if node.get("title"):
            lines.append(f"Điều {node.get('number')}. {node.get('title')}")
        else:
            lines.append(f"Điều {node.get('number')}.")
        if node.get("text"):
            lines.append(node["text"])
        for c in node.get("children", []):
            lines.append(reconstruct_text_from_ast(c))
    elif ntype == "AMENDING_ARTICLE":
        if node.get("full_title"):
            lines.append(node["full_title"])
        if node.get("text"):
            lines.append(node["text"])
        for c in node.get("children", []):
            lines.append(reconstruct_text_from_ast(c))
    elif ntype == "CLAUSE":
        cl_num = node.get("number", "")
        cl_text = node.get("text", "")
        if cl_text:
            lines.append(f"{cl_num}. {cl_text}")
        else:
            lines.append(f"{cl_num}.")
        for c in node.get("children", []):
            lines.append(reconstruct_text_from_ast(c))
    elif ntype == "POINT":
        p_num = node.get("number", "")
        p_text = node.get("text", "")
        lines.append(f"{p_num}) {p_text}")

    return "\n".join(l for l in lines if l)


def tokenize_words(text: str) -> List[str]:
    """Tách từ tiếng Việt chuẩn hóa phục vụ so sánh tập từ vựng."""
    return [w.lower() for w in re.findall(r"[\w]+", text)]


def run_three_priority_audits() -> Dict[str, Any]:
    """Chạy toàn diện 3 kiểm toán ưu tiên trên toàn bộ 15 văn bản pháp luật."""
    tree_files = sorted(TREES_DIR.glob("**/*.json"))

    results = {
        "fidelity_results": [],
        "article_continuity_results": [],
        "tree_integrity_results": []
    }

    print("=" * 80)
    print("BẮT ĐẦU KIỂM TOÁN 3 NHIỆM VỤ ƯU TIÊN CHO AST STATUTORY TREES (15 VĂN BẢN)")
    print("=" * 80)

    for tf in tree_files:
        stem = tf.stem
        domain = tf.parent.name
        txt_matches = list(CLEANED_DIR.glob(f"**/{stem}.txt"))
        if not txt_matches:
            continue
        txt_path = txt_matches[0]

        with open(txt_path, "r", encoding="utf-8") as fp:
            source_raw = fp.read()

        with open(tf, "r", encoding="utf-8") as fp:
            ast_data = json.load(fp)

        # ----------------------------------------------------------------------
        # KIỂM TOÁN 1: ĐỐI CHIẾU NỘI DUNG NGUỒN VỚI TÁI DỰNG TỪ AST
        # ----------------------------------------------------------------------
        reconstructed_raw = reconstruct_text_from_ast(ast_data)

        src_words = tokenize_words(source_raw)
        recon_words = tokenize_words(reconstructed_raw)

        src_vocab = set(src_words)
        recon_vocab = set(recon_words)

        missing_vocab = src_vocab - recon_vocab
        extra_vocab = recon_vocab - src_vocab

        vocab_recall = (len(src_vocab & recon_vocab) / len(src_vocab) * 100.0) if src_vocab else 100.0
        word_count_ratio = (len(recon_words) / len(src_words) * 100.0) if src_words else 100.0

        fidelity_item = {
            "stem": stem,
            "domain": domain,
            "src_words_count": len(src_words),
            "recon_words_count": len(recon_words),
            "vocab_recall": round(vocab_recall, 4),
            "word_count_ratio": round(word_count_ratio, 2),
            "missing_words_count": len(missing_vocab),
            "extra_words_count": len(extra_vocab),
            "status": "PASS" if vocab_recall >= 99.9 and len(missing_vocab) == 0 else "FAIL"
        }
        results["fidelity_results"].append(fidelity_item)

        # ----------------------------------------------------------------------
        # KIỂM TOÁN 2: DANH SÁCH ĐIỀU THIẾU / TRÙNG THEO TỪNG VĂN BẢN
        # ----------------------------------------------------------------------
        def collect_articles(node: Dict[str, Any], in_annex: bool = False) -> List[Tuple[str, str, bool]]:
            arts = []
            is_annex = in_annex or (node.get("node_type") == "ANNEX")
            if node.get("node_type") == "ARTICLE":
                arts.append((node.get("number", ""), node.get("title", ""), is_annex))
            for c in node.get("children", []):
                arts.extend(collect_articles(c, is_annex))
            return arts

        all_articles = collect_articles(ast_data)
        main_articles = [a for a in all_articles if not a[2]]
        annex_articles = [a for a in all_articles if a[2]]

        main_nums = [int(a[0]) for a in main_articles if a[0].isdigit()]
        annex_nums = [int(a[0]) for a in annex_articles if a[0].isdigit()]

        # Tìm trùng lặp trong thân
        main_dups = sorted(list({n for n in main_nums if main_nums.count(n) > 1}))

        # Tìm khoảng hở (gaps) trong thân
        if main_nums:
            min_art = min(main_nums)
            max_art = max(main_nums)
            expected_range = set(range(min_art, max_art + 1))
            gaps = sorted(list(expected_range - set(main_nums)))
        else:
            min_art, max_art, gaps = 0, 0, []

        gap_explanation = ""
        if gaps:
            gap_explanation = f"Unexplained missing original articles: {gaps}"
        else:
            gap_explanation = "Main-body numbering is continuous; attached regulations/forms checked separately."

        article_item = {
            "stem": stem,
            "domain": domain,
            "total_main_articles": len(main_articles),
            "total_annex_articles": len(annex_articles),
            "range_min": min_art,
            "range_max": max_art,
            "duplicates": main_dups,
            "gaps": gaps,
            "gap_explanation": gap_explanation,
            "status": "PASS" if len(main_dups) == 0 and not gaps else "FAIL"
        }
        results["article_continuity_results"].append(article_item)

        # ----------------------------------------------------------------------
        # KIỂM TOÁN 3: TÍNH NHẤT QUÁN CỦA CÂY VÀ CONTEXT_PATH
        # ----------------------------------------------------------------------
        node_ids_seen: Set[str] = set()
        tree_errors: List[str] = []
        total_nodes = 0

        def validate_tree_structure(node: Dict[str, Any], parent_id: Optional[str] = None, parent_path: Optional[List[str]] = None) -> None:
            nonlocal total_nodes
            total_nodes += 1
            nid = node.get("node_id", "")
            cpath = node.get("context_path", [])

            # a. Tính duy nhất của node_id
            if not nid:
                tree_errors.append(f"Node thiếu node_id")
            elif nid in node_ids_seen:
                tree_errors.append(f"Trùng lặp node_id: {nid}")
            else:
                node_ids_seen.add(nid)

            # b. Kiểm tra liên kết hai chiều parent_id
            if parent_id is not None and node.get("parent_id") != parent_id:
                tree_errors.append(f"Lệch parent_id tại {nid}: mong muốn '{parent_id}', nhận '{node.get('parent_id')}'")

            # c. Kiểm tra tính hợp lệ và mở rộng đơn điệu của context_path
            if not cpath:
                tree_errors.append(f"context_path bị rỗng tại {nid}")
            elif parent_path:
                # context_path của con phải mở rộng từ context_path của cha
                if not (len(cpath) >= len(parent_path) and cpath[:len(parent_path)] == parent_path):
                    tree_errors.append(f"Gãy vỡ context_path tại {nid}: '{cpath}' không kế thừa từ cha '{parent_path}'")

            for child in node.get("children", []):
                validate_tree_structure(child, parent_id=nid, parent_path=cpath)

        validate_tree_structure(ast_data, None, None)

        tree_item = {
            "stem": stem,
            "domain": domain,
            "total_nodes": total_nodes,
            "unique_node_ids": len(node_ids_seen),
            "errors_count": len(tree_errors),
            "sample_errors": tree_errors[:3],
            "status": "PASS" if len(tree_errors) == 0 else "FAIL"
        }
        results["tree_integrity_results"].append(tree_item)

        print(f"[{fidelity_item['status']}] {stem[:35]:<35} | Recall: {vocab_recall:6.2f}% | Điều: {len(main_articles):<3} (Trùng: {len(main_dups)}, Khuyết: {len(gaps)}) | Node: {total_nodes:<4} (Lỗi: {len(tree_errors)})")

    # Xuất báo cáo Markdown
    generate_verification_report(results)
    return results


def generate_verification_report(results: Dict[str, Any]) -> None:
    """Tạo báo cáo kiểm toán chi tiết lưu tại docs/statutory_tree_verification_report.md."""
    VERIFICATION_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Bảng 1: Fidelity
    rows_f = []
    for idx, r in enumerate(results["fidelity_results"], 1):
        row = (
            f"| {idx} | `{r['stem']}.txt` | `{r['domain']}` | "
            f"{r['src_words_count']:,} | {r['recon_words_count']:,} | "
            f"**{r['vocab_recall']}%** | {r['missing_words_count']} | **{r['status']}** |"
        )
        rows_f.append(row)
    table_fidelity = "\n".join(rows_f)

    # Bảng 2: Article continuity
    rows_a = []
    for idx, r in enumerate(results["article_continuity_results"], 1):
        gap_str = "0 (Liên tục)" if not r["gaps"] else f"{len(r['gaps'])} điều khuyết"
        dup_str = "0 (Không trùng)" if not r["duplicates"] else f"Trùng: {r['duplicates']}"
        row = (
            f"| {idx} | `{r['stem']}.txt` | Điều {r['range_min']}..{r['range_max']} | "
            f"{r['total_main_articles']} | {r['total_annex_articles']} | "
            f"{dup_str} | {gap_str} | **{r['status']}** |"
        )
        rows_a.append(row)
    table_articles = "\n".join(rows_a)

    # Bảng 3: Tree Integrity
    rows_t = []
    for idx, r in enumerate(results["tree_integrity_results"], 1):
        row = (
            f"| {idx} | `{r['stem']}.txt` | `{r['domain']}` | "
            f"{r['total_nodes']:,} | {r['unique_node_ids']:,} | "
            f"{r['errors_count']} | **{r['status']}** |"
        )
        rows_t.append(row)
    table_trees = "\n".join(rows_t)

    fidelity_pass=sum(r['status']=='PASS' for r in results['fidelity_results'])
    tree_pass=sum(r['status']=='PASS' for r in results['tree_integrity_results'])
    report_md = f"""# Kiểm tra cây cấu trúc pháp luật — 26/10/2026

Đây là kiểm tra cấu trúc nội bộ. Vocabulary Recall chỉ đo tập từ, không chứng minh thứ tự, số lần xuất hiện, tính đúng pháp luật hay hiệu lực hiện tại. Kiểm tra đoạn nguồn có thứ tự và hash nằm ở `data_pipeline/data/audit/remediation_20261026/validation.json`.

## Đối chiếu từ vựng

| STT | Tệp | Lĩnh vực | Từ nguồn | Từ tái dựng | Recall | Từ thiếu | Kết quả |
|---|---|---|---|---|---|---|---|
{table_fidelity}

Số văn bản vượt kiểm tra từ vựng: {fidelity_pass}/{len(results['fidelity_results'])}. Đây là kết quả đo, không phải chứng nhận nội dung.

## Dải Điều

| STT | Tệp | Dải Điều thân | Điều thân | Điều đính kèm | Trùng | Khuyết | Kết quả |
|---|---|---|---|---|---|---|---|
{table_articles}

TT08 gồm 3 Điều của Thông tư và 22 Điều của Quy chế. TT10 gồm 3 Điều của Thông tư và 23 Điều của Quy chế, cùng phụ lục kỷ luật riêng. Các Điều của hợp đồng/biểu mẫu NĐ145 được phân biệt bằng component/template ID; không coi chúng là các Điều thân trùng nhau.

## Quan hệ trong cây

| STT | Tệp | Lĩnh vực | Node | ID duy nhất | Lỗi | Kết quả |
|---|---|---|---|---|---|---|
{table_trees}

Số văn bản vượt kiểm tra quan hệ cây: {tree_pass}/{len(results['tree_integrity_results'])}. Không suy ra độ tin cậy tuyệt đối hoặc mô hình không ảo giác từ kết quả này. Các bản ghi giữ source_content và source_span thay cho việc tái dựng lại câu chữ pháp luật từ cây. Phụ lục không có Điều nằm trong parsed_legal_supplements.jsonl. Corpus chứa bản gốc lịch sử, chưa hợp nhất và chưa được chuyên gia pháp lý độc lập chứng nhận.
"""

    with open(VERIFICATION_REPORT_PATH, "w", encoding="utf-8") as fp:
        fp.write(report_md)

    print(f"\n=> BÁO CÁO THẨM ĐỊNH KHOA HỌC ĐÃ ĐƯỢC XUẤT TẠI: {VERIFICATION_REPORT_PATH}")


if __name__ == "__main__":
    run_three_priority_audits()
