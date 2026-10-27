#!/usr/bin/env python3
"""
Module: structure_aware_chunker.py
Task: 4.1 & 4.2 - Cài đặt logic Context Header Injection & Sub-article Splitter (Structure-Aware Chunking)

Purpose:
  - Cung cấp hàm `inject_context_header(article_metadata, content) -> str`
    nhằm bổ sung Header định danh pháp lý đầy đủ vào từng đoạn chunk trước khi embedding.
  - Bảo toàn tuyệt đối xuất xứ của điều luật (Tên văn bản, Số hiệu, Lĩnh vực, Chương, Mục, Số Điều, Tiêu đề).
  - Đo độ dài token trên chính `chunk_text` hoàn chỉnh (sau khi đã chèn Header) bằng tokenizer BAAI/bge-m3.
  - Thiết lập ngưỡng mục tiêu 800 tokens (soft target) tối ưu cho dense vector biểu diễn ngữ nghĩa,
    phân biệt với giới hạn cứng của mô hình (8.192 tokens của BGE-M3).
  - Triển khai thuật toán Sub-article Splitter 4 cấp phân cấp:
    1. Cấp 1 (article): Toàn Điều <= 800 tokens -> Giữ nguyên 1 chunk.
    2. Cấp 2 (clause_group): Điều > 800 tokens -> Gom nhóm các Khoản liền kề <= 600 - 800 tokens.
    3. Cấp 3 (point_group): Khoản > 800 tokens -> Gom nhóm các Điểm liền kề <= 600 - 800 tokens kèm dẫn nhập Khoản.
    4. Cấp 4 (sentence_fallback): Điểm hoặc khối văn bản > 800 tokens -> Tách an toàn tại ranh giới câu/đoạn.
  - Bảo toàn phần dẫn nhập (clause intro / preamble) của Khoản/Điều khi phân mảnh thành nhiều chunk con
    mà không làm sai lệch nội dung hay đánh số lại Điểm.
  - Phân tách rạch ròi giữa Header hiển thị/truy vấn (`chunk_text`) và Payload metadata có cấu trúc
    để lưu trữ và tạo Index lọc cứng trên Vector Database (Qdrant).
"""

import re
from pathlib import Path
from typing import Dict, Any, Optional, List, Tuple

# Regex phát hiện Header đã tồn tại ở đầu văn bản (chống trùng lặp Header)
HEADER_PREFIX_REGEX = re.compile(r"^\[VĂN BẢN:\s*[^\]]+\](?:\n\n|\n)?", re.UNICODE)

# Các hằng số chuẩn hóa về kích thước token
TARGET_CHUNK_TOKENS: int = 800     # Mục tiêu chunk tối đa cho dense vector (soft target)
TARGET_GROUP_TOKENS: int = 600     # Mục tiêu khi gom các Khoản hoặc Điểm liền kề
MAX_MODEL_TOKENS: int = 8192       # Giới hạn context window tối đa công bố của BAAI/bge-m3

_TOKENIZER_INSTANCE = None


def get_bge_m3_tokenizer():
    """
    Tải và lưu cache instance tokenizer BAAI/bge-m3.
    """
    global _TOKENIZER_INSTANCE
    if _TOKENIZER_INSTANCE is None:
        try:
            from transformers import AutoTokenizer
            local = Path(__file__).resolve().parents[1]/'data/tokenizer/BAAI_bge-m3'
            _TOKENIZER_INSTANCE = AutoTokenizer.from_pretrained(str(local) if local.exists() else "BAAI/bge-m3")
        except Exception:
            _TOKENIZER_INSTANCE = None
    return _TOKENIZER_INSTANCE


def count_tokens(text: str, tokenizer=None) -> int:
    """
    Đo chính xác số token của văn bản bằng tokenizer BAAI/bge-m3.
    Nếu không nạp được tokenizer, áp dụng ước lượng tỷ lệ từ tiếng Việt (~1.3 token/từ).

    Args:
        text: Chuỗi văn bản cần đo.
        tokenizer: Tokenizer tùy chọn; nếu None sẽ dùng BAAI/bge-m3 cache.

    Returns:
        Số lượng token (int).
    """
    if not isinstance(text, str) or not text.strip():
        return 0

    tok = tokenizer or get_bge_m3_tokenizer()
    if tok is not None:
        return len(tok.encode(text, add_special_tokens=False))

    # Fallback ước lượng an toàn
    words = len(text.strip().split())
    return max(1, int(words * 1.3))


def make_law_slug(law_id: str) -> str:
    """
    Chuyển đổi số hiệu văn bản thành slug an toàn, ví dụ: '45/2019/QH14' -> '45_2019_qh14'.
    """
    return re.sub(r"[^a-zA-Z0-9]+", "_", str(law_id).lower()).strip("_")


def generate_chunk_id(
    record: Dict[str, Any],
    level: str,
    scope_suffix: str = ""
) -> str:
    """
    Tạo định danh chunk_id chuẩn hóa, duy nhất, ổn định và có thể truy xuất nguồn gốc:
    Format: {domain}_{law_slug}[_annex[_pl]]_art{art_num}[_{scope_suffix}]
    """
    domain = str(record.get("domain", "legal")).lower().strip()
    law_slug = make_law_slug(record.get("law_id", "doc"))
    art_num = re.sub(r'[^a-z0-9_-]+','_',str(record.get("article_number", "0")).lower().strip())
    is_annex = record.get("is_annex", False)

    prefix = f"{domain}_{law_slug}"
    if is_annex:
        annex_title = str(record.get("annex_title") or "")
        rec_id = str(record.get("record_id") or "")
        m_annex = re.search(r"(?:Phụ lục|PHỤ LỤC|ANNEX-)\s*([IVXLCDM\d]+)", f"{annex_title} {rec_id}")
        if m_annex:
            prefix += f"_annex_{m_annex.group(1).lower()}"
        else:
            prefix += "_annex"

        m_inst = re.search(r"#(\d+)", rec_id)
        if m_inst:
            prefix += f"_{m_inst.group(1)}"

    prefix += f"_art{art_num}"

    if scope_suffix:
        return f"{prefix}_{scope_suffix}"
    return prefix


def inject_context_header(article_metadata: Dict[str, Any], content: str) -> str:
    """
    Tiêm Header định danh pháp lý vào đầu nội dung của một chunk.

    Args:
        article_metadata: Metadata của Điều luật (từ AST hoặc JSONL Task 3.4), gồm:
            - law_name (bắt buộc): Tên văn bản pháp luật.
            - law_id (bắt buộc): Số hiệu văn bản (vd: '45/2019/QH14').
            - article_number (bắt buộc): Số thứ tự Điều luật.
            - domain (tùy chọn): Lĩnh vực pháp lý (vd: 'labor', 'education', 'housing').
            - part (tùy chọn): Phần tương ứng (nếu có).
            - chapter (tùy chọn): Chương tương ứng (nếu có).
            - section (tùy chọn): Mục tương ứng (nếu có).
            - is_annex (tùy chọn): Boolean cho biết Điều thuộc Phụ lục/Quy chế.
            - annex_title (tùy chọn): Tiêu đề Phụ lục/Quy chế.
            - article_title (tùy chọn): Tiêu đề của Điều luật.
        content: Nội dung văn bản của chunk (không được rỗng).

    Returns:
        Chuỗi văn bản gồm Header hoàn chỉnh, 1 dòng trống và nội dung chunk nguyên bản.

    Raises:
        ValueError: Nếu thiếu content hoặc thiếu các trường định danh bắt buộc.
    """
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Nội dung chunk ('content') không được rỗng hoặc chỉ chứa khoảng trắng.")

    if not isinstance(article_metadata, dict):
        raise ValueError("Metadata ('article_metadata') phải là một dictionary.")

    # 1. Kiểm tra tính lũy đẳng (Idempotency):
    # Nếu content đã có Header định danh, không chèn lặp lại
    stripped_content = content.strip()
    if HEADER_PREFIX_REGEX.match(stripped_content):
        return stripped_content

    # 2. Kiểm tra các trường bắt buộc (Fail-fast Validation)
    law_name = article_metadata.get("law_name")
    if not law_name or not str(law_name).strip():
        raise ValueError("Thiếu trường bắt buộc 'law_name' trong article_metadata.")

    law_id = article_metadata.get("law_id")
    if not law_id or not str(law_id).strip():
        raise ValueError("Thiếu trường bắt buộc 'law_id' trong article_metadata.")

    article_number = article_metadata.get("article_number")
    if article_number is None or str(article_number).strip() == "":
        raise ValueError("Thiếu trường bắt buộc 'article_number' trong article_metadata.")

    # 3. Xây dựng các phân đoạn Header theo thứ tự phân cấp
    segments: List[str] = []

    # Phân đoạn 1: Định danh văn bản
    segments.append(f"VĂN BẢN: {str(law_name).strip()} ({str(law_id).strip()})")

    # Phân đoạn 2: Lĩnh vực
    domain = article_metadata.get("domain")
    if domain and str(domain).strip():
        segments.append(f"LĨNH VỰC: {str(domain).strip()}")

    # Phân đoạn 3: Phần (nếu có)
    part = article_metadata.get("part")
    if part and str(part).strip():
        segments.append(str(part).strip())

    # Phân đoạn 4: Phụ lục / Quy chế (nếu có)
    is_annex = article_metadata.get("is_annex", False)
    annex_title = article_metadata.get("annex_title")
    if is_annex and annex_title and str(annex_title).strip():
        segments.append(str(annex_title).strip())

    # Phân đoạn 5: Chương (nếu có)
    chapter = article_metadata.get("chapter")
    if chapter and str(chapter).strip():
        segments.append(str(chapter).strip())

    # Phân đoạn 6: Mục (nếu có)
    section = article_metadata.get("section")
    if section and str(section).strip():
        segments.append(str(section).strip())

    # Phân đoạn 7: Điều luật
    article_title = article_metadata.get("article_title")
    art_num_str = str(article_number).strip()
    if article_metadata.get('record_type') in ('annex','table_row'):
        segments.append(f"MỤC PHỤ LỤC: {art_num_str}")
    elif article_title and str(article_title).strip():
        segments.append(f"ĐIỀU {art_num_str}: {str(article_title).strip()}")
    else:
        segments.append(f"ĐIỀU {art_num_str}")

    # 4. Hợp nhất Header
    header = f"[{' | '.join(segments)}]"

    # 5. Ghép nối Header với nội dung chunk nguyên bản (cách nhau bởi 1 dòng trống)
    return f"{header}\n\n{stripped_content}"


def measure_chunk_tokens(article_metadata: Dict[str, Any], content: str, tokenizer=None) -> int:
    """
    Đo số lượng token trên chính `chunk_text` hoàn chỉnh (sau khi đã tiêm Context Header).
    Tuân thủ nguyên tắc 1 của kiểm thử chunking: không đo trên nội dung trần.
    """
    final_chunk_text = inject_context_header(article_metadata, content)
    return count_tokens(final_chunk_text, tokenizer=tokenizer)


def extract_context_header(text: str) -> Optional[str]:
    """
    Trích xuất chuỗi Header định danh từ đoạn text nếu tồn tại.
    """
    if not isinstance(text, str):
        return None
    match = HEADER_PREFIX_REGEX.match(text.strip())
    if match:
        return match.group(0).strip()
    return None


def format_content_with_intro(content: str, clause_intro: Optional[str] = None) -> str:
    """
    Bảo toàn phần dẫn nhập của Khoản/Điều khi phân mảnh thành nhiều chunk con.
    Đảm bảo các Điểm con luôn có đủ ngữ cảnh điều kiện và chủ ngữ pháp lý,
    không cắt bỏ các từ 'sau đây', 'bao gồm', không đánh số lại Điểm.
    """
    if not isinstance(content, str):
        return ""
    body = content.strip()
    if not clause_intro or not str(clause_intro).strip():
        return body

    intro = str(clause_intro).strip()
    if body.startswith(intro):
        return body

    return f"{intro}\n{body}"


def split_text_by_safe_boundaries(
    text: str,
    max_tokens: int = TARGET_CHUNK_TOKENS,
    tokenizer=None
) -> List[str]:
    """
    Cơ chế Fallback xử lý khi một Điểm hoặc một đoạn văn bản đơn lẻ vẫn vượt quá ngưỡng tokens.
    Quy tắc an toàn:
      - Chia nhỏ tại ranh giới đoạn văn bản ('\n\n' hoặc '\n').
      - Nếu một đoạn đơn vẫn vượt ngưỡng, chia tại ranh giới câu (dấu '.', ';', ':\n').
      - Tuyệt đối không bao giờ ngắt ngang giữa câu hoặc giữa từ.
      - Giữ nguyên thứ tự tuần tự của văn bản nguồn.
    """
    if not isinstance(text, str) or not text.strip():
        return []

    stripped = text.strip()
    total_tokens = count_tokens(stripped, tokenizer=tokenizer)
    if total_tokens <= max_tokens:
        return [stripped]

    # Bước 1: Thử phân tách theo dòng / đoạn văn bản
    lines = [line.strip() for line in stripped.split("\n") if line.strip()]
    if len(lines) > 1:
        chunks: List[str] = []
        current_chunk_lines: List[str] = []
        current_tokens = 0

        for line in lines:
            line_tok = count_tokens(line, tokenizer=tokenizer)
            if current_chunk_lines and (current_tokens + line_tok > max_tokens):
                chunks.append("\n".join(current_chunk_lines))
                current_chunk_lines = [line]
                current_tokens = line_tok
            else:
                current_chunk_lines.append(line)
                current_tokens += line_tok

        if current_chunk_lines:
            chunks.append("\n".join(current_chunk_lines))

        if len(chunks) > 1:
            refined_chunks: List[str] = []
            for c in chunks:
                if count_tokens(c, tokenizer=tokenizer) > max_tokens:
                    refined_chunks.extend(split_text_by_safe_boundaries(c, max_tokens, tokenizer))
                else:
                    refined_chunks.append(c)
            return refined_chunks

    # Bước 2: Phân tách theo ranh giới câu
    sentence_delimiters = re.compile(r"(?<=[.;])\s+", re.UNICODE)
    sentences = [s.strip() for s in sentence_delimiters.split(stripped) if s.strip()]
    if len(sentences) > 1:
        chunks = []
        current_sentences: List[str] = []
        current_tokens = 0

        for sent in sentences:
            sent_tok = count_tokens(sent, tokenizer=tokenizer)
            if current_sentences and (current_tokens + sent_tok > max_tokens):
                chunks.append(" ".join(current_sentences))
                current_sentences = [sent]
                current_tokens = sent_tok
            else:
                current_sentences.append(sent)
                current_tokens += sent_tok

        if current_sentences:
            chunks.append(" ".join(current_sentences))
        return chunks

    return [stripped]


def format_clause_body(clause: Dict[str, Any]) -> str:
    """
    Định dạng nội dung hoàn chỉnh của Khoản kèm số hiệu Khoản (nếu chưa có).
    """
    c_num = clause.get("clause_number")
    content = clause.get("content", "").strip()
    if c_num is not None and str(c_num).strip():
        num_str = str(c_num).strip()
        if not re.match(r"^(?:\d+\.|\bKhoản\s+\d+[:\.]?)", content):
            return f"{num_str}. {content}"
    return content


def extract_clause_intro(clause: Dict[str, Any]) -> Tuple[str, List[Dict[str, str]]]:
    """
    Tách đoạn mở đầu/dẫn nhập của Khoản và danh sách các Điểm bên dưới.
    """
    content = clause.get("content", "").strip()
    points = clause.get("points", [])
    c_num = clause.get("clause_number")
    if not points:
        return content, []

    first_p = points[0]
    p_marker = f"{first_p.get('point_number')})"
    if p_marker in content:
        intro_raw = content.split(p_marker, 1)[0].strip()
    else:
        intro_raw = ""

    if c_num is not None and str(c_num).strip():
        num_str = str(c_num).strip()
        if intro_raw and not re.match(r"^(?:\d+\.|\bKhoản\s+\d+[:\.]?)", intro_raw):
            intro = f"{num_str}. {intro_raw}"
        else:
            intro = intro_raw or f"{num_str}."
    else:
        intro = intro_raw

    return intro, points


def extract_article_preamble(record: Dict[str, Any]) -> str:
    """
    Trích xuất văn bản dẫn nhập giữa tiêu đề Điều và Khoản 1 (nếu có).
    """
    full_content = record.get("full_content", "").strip()
    clauses = record.get("clauses", [])
    if not clauses:
        return ""

    first_c = clauses[0]
    first_num = first_c.get("clause_number")
    lines = full_content.split("\n")
    intro_lines = []
    marker_pattern = rf"^(?:{first_num}\.|\bKhoản\s+{first_num}[:\.]?)\s+"

    # Bỏ qua dòng tiêu đề Điều đầu tiên
    for l in lines[1:]:
        if re.match(marker_pattern, l.strip()):
            break
        intro_lines.append(l)

    return "\n".join(intro_lines).strip()


def segment_full_content_into_clauses(full_content: str) -> Tuple[str, List[Dict[str, Any]]]:
    """
    Phân tách nội dung full_content thành câu mở đầu (preamble) và danh sách các Khoản/Điểm.
    Được sử dụng khi cây AST khuyết Khoản hoặc các Khoản trong metadata không bao phủ
    toàn bộ nội dung quy phạm (đặc biệt các Điều sửa đổi như Điều 219 BLLD 2019).

    Args:
        full_content: Chuỗi văn bản toàn văn của Điều luật.

    Returns:
        Tuple (preamble, clauses) trong đó mỗi clause gồm clause_number, content, points.
    """
    if not isinstance(full_content, str) or not full_content.strip():
        return "", []

    lines = full_content.split("\n")
    clause_boundary = re.compile(r"^(?:(\d+)\.|\bKhoản\s+(\d+)[:\.]?)\s+")
    preamble_lines = []
    clauses: List[Dict[str, Any]] = []
    curr_c_num = None
    curr_c_lines: List[str] = []

    # Bỏ qua dòng tiêu đề Điều đầu tiên
    for line in lines[1:]:
        l_str = line.strip()
        if not l_str:
            continue
        m = clause_boundary.match(l_str)
        if m:
            if curr_c_num is not None:
                clauses.append({
                    "clause_number": curr_c_num,
                    "content": "\n".join(curr_c_lines).strip(),
                    "points": []
                })
                curr_c_lines = []
            curr_c_num = int(m.group(1) or m.group(2))
            curr_c_lines.append(l_str)
        else:
            if curr_c_num is None:
                preamble_lines.append(l_str)
            else:
                curr_c_lines.append(l_str)

    if curr_c_num is not None and curr_c_lines:
        clauses.append({
            "clause_number": curr_c_num,
            "content": "\n".join(curr_c_lines).strip(),
            "points": []
        })

    # Bóc tách Điểm bên trong từng Khoản (nếu có)
    point_marker = re.compile(r"^([a-zđ0-9]+)\)\s+(.*)$")
    for c in clauses:
        c_lines = c["content"].split("\n")
        pts = []
        for l in c_lines:
            pm = point_marker.match(l.strip())
            if pm:
                pts.append({"point_number": pm.group(1), "content": pm.group(2).strip()})
        c["points"] = pts

    return "\n".join(preamble_lines).strip(), clauses


def build_chunk_payload(
    article_metadata: Dict[str, Any],
    clause_ids: Optional[List[Any]] = None,
    point_ids: Optional[List[str]] = None,
    chunk_index: int = 1,
    total_chunks: int = 1,
    clause_intro: Optional[str] = None,
    is_intro_replicated: bool = False,
    extra_payload: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Tạo Payload metadata có cấu trúc để lưu trữ trong Vector Database (Qdrant).
    Tách biệt hoàn toàn với Header dạng văn bản hiển thị và chunk_text.
    """
    payload: Dict[str, Any] = {
        "law_id": article_metadata.get("law_id"),
        "law_name": article_metadata.get("law_name"),
        "domain": article_metadata.get("domain"),
        "part": article_metadata.get("part"),
        "chapter": article_metadata.get("chapter"),
        "section": article_metadata.get("section"),
        "is_annex": article_metadata.get("is_annex", False),
        "annex_title": article_metadata.get("annex_title"),
        "article_number": article_metadata.get("article_number"),
        "article_title": article_metadata.get("article_title"),
        "status": article_metadata.get("status"),
        "clause_ids": clause_ids if clause_ids is not None else [],
        "point_ids": point_ids if point_ids is not None else [],
        "chunk_index": chunk_index,
        "total_chunks": total_chunks,
        "is_intro_replicated": is_intro_replicated
    }

    if clause_intro:
        payload["clause_intro"] = clause_intro

    if extra_payload and isinstance(extra_payload, dict):
        payload.update(extra_payload)

    return payload


def split_article_to_chunks(
    article_record: Dict[str, Any],
    max_article_tokens: int = TARGET_CHUNK_TOKENS,
    target_group_tokens: int = TARGET_GROUP_TOKENS,
    max_chunk_tokens: int = TARGET_CHUNK_TOKENS,
    tokenizer=None
) -> List[Dict[str, Any]]:
    """
    Thuật toán Structure-Aware Chunking 4 cấp phân cấp:
      - Cấp 1 (article): Toàn Điều <= max_article_tokens -> Giữ nguyên 1 chunk duy nhất.
      - Cấp 2 (clause_group): Điều > max_article_tokens -> Gom nhóm các Khoản liền kề <= target_group_tokens.
      - Cấp 3 (point_group): Khoản đơn lẻ > max_chunk_tokens -> Gom nhóm các Điểm liền kề <= target_group_tokens kèm dẫn nhập Khoản.
      - Cấp 4 (sentence_fallback): Điểm hoặc khối văn bản > max_chunk_tokens -> Phân tách ranh giới câu/đoạn an toàn.

    Args:
        article_record: Bản ghi Điều luật từ parsed_legal_articles.jsonl.
        max_article_tokens: Ngưỡng tối đa để giữ nguyên toàn Điều (800).
        target_group_tokens: Ngưỡng mục tiêu khi gom nhóm Khoản/Điểm (600).
        max_chunk_tokens: Ngưỡng trần tối đa cho mỗi chunk con (800).
        tokenizer: Tokenizer BAAI/bge-m3 tùy chọn.

    Returns:
        Danh sách các dictionary chunk hoàn chỉnh chuẩn hóa.
    """
    if article_record.get('source_verification',{}).get('status')=='source_compared':
        from data_pipeline.utils.verified_chunking import split_verified_record
        return split_verified_record(article_record,tokenizer or get_bge_m3_tokenizer(),max_chunk_tokens,target_group_tokens)
    full_content = article_record.get("full_content", "").strip()
    full_chunk_text = inject_context_header(article_record, full_content)
    full_tokens = count_tokens(full_chunk_text, tokenizer=tokenizer)

    # -------------------------------------------------------------------------
    # CẤP 1: TOÀN ĐIỀU NHỎ HƠN HOẶC BẰNG 800 TOKENS
    # -------------------------------------------------------------------------
    if full_tokens <= max_article_tokens:
        clause_ids = [
            c.get("clause_number")
            for c in article_record.get("clauses", [])
            if c.get("clause_number") is not None
        ]
        chunk_id = generate_chunk_id(article_record, level="article", scope_suffix="")
        return [{
            "chunk_id": chunk_id,
            "law_id": article_record["law_id"],
            "law_name": article_record["law_name"],
            "domain": article_record["domain"],
            "part": article_record.get("part"),
            "chapter": article_record.get("chapter"),
            "section": article_record.get("section"),
            "is_annex": article_record.get("is_annex", False),
            "annex_title": article_record.get("annex_title"),
            "article_number": article_record["article_number"],
            "article_title": article_record.get("article_title"),
            "chunk_index": 1,
            "total_chunks": 1,
            "chunk_level": "article",
            "chunk_header": extract_context_header(full_chunk_text),
            "chunk_text": full_chunk_text,
            "token_count": full_tokens,
            "clause_ids": clause_ids,
            "point_ids": [],
            "status": article_record.get("status"),
            "source_file": article_record.get("source_file"),
            "source_hash": article_record.get("source_hash")
        }]

    # -------------------------------------------------------------------------
    # CẤP 2 - 4: ĐIỀU LỚN HƠN 800 TOKENS -> PHÂN TÁCH PHÂN CẤP
    # -------------------------------------------------------------------------
    clauses = list(article_record.get("clauses", []))

    # Kiểm tra độ bao phủ nội dung của danh sách clauses hiện có đối với full_content
    # Nếu clauses khuyết hoặc thiếu hụt nhiều nội dung (vd: Điều 219 BLLD 2019 sửa đổi nhiều luật),
    # tự động phân đoạn lại trực tiếp từ full_content để đạt 100% Word Recall.
    article_preamble = extract_article_preamble(article_record)
    sample_header = extract_context_header(full_chunk_text)
    header_tok = count_tokens(sample_header, tokenizer=tokenizer) if sample_header else 0
    preamble_tok = count_tokens(article_preamble, tokenizer=tokenizer) if article_preamble else 0

    if full_content:
        full_words = set(re.findall(r"\b\w+\b", full_content.lower()))
        if full_words:
            c_text = " ".join(c.get("content", "") for c in clauses)
            c_words = set(re.findall(r"\b\w+\b", c_text.lower()))
            cov = len(full_words.intersection(c_words)) / len(full_words) if full_words else 1.0
            if cov < 0.90:
                seg_pre, seg_clauses = segment_full_content_into_clauses(full_content)
                if seg_clauses:
                    clauses = seg_clauses
                    if seg_pre and not article_preamble:
                        article_preamble = seg_pre
                        preamble_tok = count_tokens(article_preamble, tokenizer=tokenizer)

    # Nếu Điều không có Khoản (văn bản liền khối, bảng biểu, quy định chuyển tiếp dài)
    if not clauses:
        avail_article_body = max(200, max_chunk_tokens - header_tok - 20)
        pieces = split_text_by_safe_boundaries(
            full_content,
            max_tokens=min(target_group_tokens, avail_article_body),
            tokenizer=tokenizer
        )
        total_pieces = len(pieces)
        chunks: List[Dict[str, Any]] = []
        for i, piece in enumerate(pieces):
            ctext = inject_context_header(article_record, piece)
            tok_count = count_tokens(ctext, tokenizer=tokenizer)
            chunks.append({
                "chunk_id": generate_chunk_id(article_record, "sentence_fallback", f"part{i+1}"),
                "law_id": article_record["law_id"],
                "law_name": article_record["law_name"],
                "domain": article_record["domain"],
                "part": article_record.get("part"),
                "chapter": article_record.get("chapter"),
                "section": article_record.get("section"),
                "is_annex": article_record.get("is_annex", False),
                "annex_title": article_record.get("annex_title"),
                "article_number": article_record["article_number"],
                "article_title": article_record.get("article_title"),
                "chunk_index": i + 1,
                "total_chunks": total_pieces,
                "chunk_level": "sentence_fallback",
                "chunk_header": extract_context_header(ctext),
                "chunk_text": ctext,
                "token_count": tok_count,
                "clause_ids": [],
                "point_ids": [],
                "status": article_record.get("status"),
                "source_file": article_record.get("source_file"),
                "source_hash": article_record.get("source_hash")
            })
        return chunks

    # Xây dựng danh sách các đơn vị cơ sở (units)
    units: List[Dict[str, Any]] = []

    for c_idx, c in enumerate(clauses):
        c_body = format_clause_body(c)
        c_test_text = inject_context_header(article_record, c_body)
        c_tok = count_tokens(c_test_text, tokenizer=tokenizer)
        c_num = c.get("clause_number")

        # Trường hợp Khoản đơn lẻ <= max_chunk_tokens (800)
        if c_tok <= max_chunk_tokens:
            pts = [p.get("point_number") for p in c.get("points", []) if p.get("point_number")]
            units.append({
                "level": "clause_group",
                "clause_ids": [c_num] if c_num is not None else [],
                "point_ids": pts,
                "text": c_body,
                "is_splittable": True,
                "is_intro_replicated": False
            })
        else:
            # Khoản > 800 tokens -> Cấp 3: Phân tách theo Điểm
            intro, points = extract_clause_intro(c)
            intro_tok = count_tokens(intro, tokenizer=tokenizer) if intro else 0

            # Nếu câu dẫn nhập quá dài (H + I > max_chunk_tokens - 150), tách intro thành chunk riêng
            # và sử dụng anchor ngắn gọn cho các Điểm con để bảo đảm giới hạn 800 tokens tuyệt đối
            if intro and (header_tok + intro_tok > max_chunk_tokens - 150):
                avail_intro = max(50, max_chunk_tokens - header_tok - 20)
                intro_pieces = split_text_by_safe_boundaries(
                    intro, max_tokens=avail_intro, tokenizer=tokenizer
                )
                for ip in intro_pieces:
                    units.append({
                        "level": "sentence_fallback",
                        "clause_ids": [c_num] if c_num is not None else [],
                        "point_ids": [],
                        "text": ip,
                        "is_splittable": False,
                        "is_intro_replicated": False
                    })
                intro = f"Khoản {c_num} (tiếp theo):" if c_num is not None else ""
                intro_tok = count_tokens(intro, tokenizer=tokenizer)

            if points:
                curr_pt_group: List[str] = []
                for p in points:
                    p_line = f"{p.get('point_number')}) {p.get('content', '').strip()}"
                    p_single_body = format_content_with_intro(p_line, intro)
                    p_single_test = inject_context_header(article_record, p_single_body)
                    p_single_tok = count_tokens(p_single_test, tokenizer=tokenizer)

                    # Nếu Điểm đơn lẻ vượt ngưỡng trần max_chunk_tokens (800) -> Fallback ngay lập tức
                    if p_single_tok > max_chunk_tokens:
                        if curr_pt_group:
                            g_body = format_content_with_intro("\n".join(curr_pt_group), intro)
                            g_pids = [
                                m.group(1) for l in curr_pt_group
                                if (m := re.match(r"^([a-zđ0-9]+)\)", l))
                            ]
                            units.append({
                                "level": "point_group",
                                "clause_ids": [c_num] if c_num is not None else [],
                                "point_ids": g_pids,
                                "text": g_body,
                                "is_splittable": False,
                                "clause_intro": intro,
                                "is_intro_replicated": True
                            })
                            curr_pt_group = []

                        avail_p_body = max(50, max_chunk_tokens - header_tok - intro_tok - 20)
                        fb_pieces = split_text_by_safe_boundaries(
                            p_line,
                            max_tokens=avail_p_body,
                            tokenizer=tokenizer
                        )
                        for fb_p in fb_pieces:
                            fb_body = format_content_with_intro(fb_p, intro)
                            units.append({
                                "level": "sentence_fallback",
                                "clause_ids": [c_num] if c_num is not None else [],
                                "point_ids": [p.get("point_number")],
                                "text": fb_body,
                                "is_splittable": False,
                                "clause_intro": intro,
                                "is_intro_replicated": True
                            })
                        continue

                    # Điểm đơn lẻ hợp lệ -> xem xét tích lũy vào nhóm Điểm
                    test_group = curr_pt_group + [p_line]
                    group_body = format_content_with_intro("\n".join(test_group), intro)
                    test_text = inject_context_header(article_record, group_body)
                    test_tok = count_tokens(test_text, tokenizer=tokenizer)

                    if test_tok <= target_group_tokens:
                        curr_pt_group.append(p_line)
                    else:
                        if curr_pt_group:
                            g_body = format_content_with_intro("\n".join(curr_pt_group), intro)
                            g_pids = [
                                m.group(1) for l in curr_pt_group
                                if (m := re.match(r"^([a-zđ0-9]+)\)", l))
                            ]
                            units.append({
                                "level": "point_group",
                                "clause_ids": [c_num] if c_num is not None else [],
                                "point_ids": g_pids,
                                "text": g_body,
                                "is_splittable": False,
                                "clause_intro": intro,
                                "is_intro_replicated": True
                            })
                        curr_pt_group = [p_line]

                if curr_pt_group:
                    g_body = format_content_with_intro("\n".join(curr_pt_group), intro)
                    g_pids = [
                        m.group(1) for l in curr_pt_group
                        if (m := re.match(r"^([a-zđ0-9]+)\)", l))
                    ]
                    units.append({
                        "level": "point_group",
                        "clause_ids": [c_num] if c_num is not None else [],
                        "point_ids": g_pids,
                        "text": g_body,
                        "is_splittable": False,
                        "clause_intro": intro,
                        "is_intro_replicated": True
                    })
            else:
                # Khoản không có Điểm nhưng dài > 800 tokens: Cấp 4 Fallback
                avail_c_body = max(200, max_chunk_tokens - header_tok - preamble_tok - 20)
                fb_pieces = split_text_by_safe_boundaries(
                    c_body,
                    max_tokens=min(target_group_tokens, avail_c_body),
                    tokenizer=tokenizer
                )
                for fb_p in fb_pieces:
                    units.append({
                        "level": "sentence_fallback",
                        "clause_ids": [c_num] if c_num is not None else [],
                        "point_ids": [],
                        "text": fb_p,
                        "is_splittable": False,
                        "is_intro_replicated": False
                    })

    # Gom các Khoản liền kề (splittable units) sao cho tổng tokens <= target_group_tokens
    grouped_units: List[Dict[str, Any]] = []
    curr_group: Optional[Dict[str, Any]] = None

    for u in units:
        if not u["is_splittable"]:
            if curr_group:
                grouped_units.append(curr_group)
                curr_group = None
            grouped_units.append(u)
        else:
            if curr_group is None:
                curr_group = {
                    "level": "clause_group",
                    "clause_ids": list(u["clause_ids"]),
                    "point_ids": list(u["point_ids"]),
                    "text": u["text"],
                    "is_intro_replicated": False
                }
            else:
                test_text = curr_group["text"] + "\n" + u["text"]
                test_chunk = inject_context_header(article_record, test_text)
                if count_tokens(test_chunk, tokenizer=tokenizer) <= target_group_tokens:
                    curr_group["clause_ids"].extend(u["clause_ids"])
                    curr_group["point_ids"].extend(u["point_ids"])
                    curr_group["text"] = test_text
                else:
                    grouped_units.append(curr_group)
                    curr_group = {
                        "level": "clause_group",
                        "clause_ids": list(u["clause_ids"]),
                        "point_ids": list(u["point_ids"]),
                        "text": u["text"],
                        "is_intro_replicated": False
                    }
    if curr_group:
        grouped_units.append(curr_group)

    # Gắn Article preamble vào chunk đầu tiên nếu có
    if article_preamble and grouped_units:
        first_unit = grouped_units[0]
        candidate_text = f"{article_preamble}\n{first_unit['text']}"
        cand_tok = count_tokens(inject_context_header(article_record, candidate_text), tokenizer=tokenizer)
        if cand_tok <= max_chunk_tokens:
            first_unit["text"] = candidate_text
        else:
            preamble_unit = {
                "level": "clause_group",
                "clause_ids": [],
                "point_ids": [],
                "text": article_preamble,
                "is_splittable": False,
                "is_intro_replicated": False
            }
            grouped_units.insert(0, preamble_unit)

    # HARD GUARDRAIL: Đảm bảo bất biến token_count <= max_chunk_tokens trong mọi trường hợp
    validated_units: List[Dict[str, Any]] = []
    for gu in grouped_units:
        test_txt = inject_context_header(article_record, gu["text"])
        test_tok = count_tokens(test_txt, tokenizer=tokenizer)
        if test_tok > max_chunk_tokens:
            avail_safe = max(50, max_chunk_tokens - header_tok - 20)
            sub_pieces = split_text_by_safe_boundaries(
                gu["text"], max_tokens=avail_safe, tokenizer=tokenizer
            )
            for sp in sub_pieces:
                new_u = dict(gu)
                new_u["text"] = sp
                new_u["level"] = "sentence_fallback"
                new_u["is_splittable"] = False
                validated_units.append(new_u)
        else:
            validated_units.append(gu)
    grouped_units = validated_units

    # Hoàn thiện danh sách các chunks cuối cùng
    total_chunks = len(grouped_units)
    chunks: List[Dict[str, Any]] = []
    seen_chunk_ids: Dict[str, int] = {}

    for idx, gu in enumerate(grouped_units):
        chunk_text = inject_context_header(article_record, gu["text"])
        tok_count = count_tokens(chunk_text, tokenizer=tokenizer)

        # Xây dựng hậu tố định danh phân đoạn
        c_list = gu.get("clause_ids", [])
        p_list = gu.get("point_ids", [])

        if gu["level"] == "clause_group":
            if len(c_list) == 1:
                suf = f"c{c_list[0]}"
            elif len(c_list) > 1:
                suf = f"c{c_list[0]}_{c_list[-1]}"
            else:
                suf = f"c{idx+1}"
        elif gu["level"] == "point_group":
            c_str = str(c_list[0]) if c_list else "0"
            if len(p_list) == 1:
                suf = f"c{c_str}_p{p_list[0]}"
            elif len(p_list) > 1:
                suf = f"c{c_str}_p{p_list[0]}_{p_list[-1]}"
            else:
                suf = f"c{c_str}_part{idx+1}"
        else:  # sentence_fallback
            c_str = str(c_list[0]) if c_list else "0"
            suf = f"c{c_str}_part{idx+1}"

        base_chunk_id = generate_chunk_id(article_record, gu["level"], suf)
        if base_chunk_id in seen_chunk_ids:
            seen_chunk_ids[base_chunk_id] += 1
            chunk_id = f"{base_chunk_id}_{seen_chunk_ids[base_chunk_id]}"
        else:
            seen_chunk_ids[base_chunk_id] = 1
            chunk_id = base_chunk_id

        chunk_dict = {
            "chunk_id": chunk_id,
            "law_id": article_record["law_id"],
            "law_name": article_record["law_name"],
            "domain": article_record["domain"],
            "part": article_record.get("part"),
            "chapter": article_record.get("chapter"),
            "section": article_record.get("section"),
            "is_annex": article_record.get("is_annex", False),
            "annex_title": article_record.get("annex_title"),
            "article_number": article_record["article_number"],
            "article_title": article_record.get("article_title"),
            "chunk_index": idx + 1,
            "total_chunks": total_chunks,
            "chunk_level": gu["level"],
            "chunk_header": extract_context_header(chunk_text),
            "chunk_text": chunk_text,
            "token_count": tok_count,
            "clause_ids": c_list,
            "point_ids": p_list,
            "status": article_record.get("status"),
            "source_file": article_record.get("source_file"),
            "source_hash": article_record.get("source_hash")
        }
        if gu.get("is_intro_replicated"):
            chunk_dict["is_intro_replicated"] = True
            chunk_dict["clause_intro"] = gu.get("clause_intro")

        chunks.append(chunk_dict)

    return chunks


def split_all_articles_to_chunks(
    articles: List[Dict[str, Any]],
    max_article_tokens: int = TARGET_CHUNK_TOKENS,
    target_group_tokens: int = TARGET_GROUP_TOKENS,
    max_chunk_tokens: int = TARGET_CHUNK_TOKENS,
    tokenizer=None
) -> List[Dict[str, Any]]:
    """
    Xử lý phân đoạn cho toàn bộ danh sách các Điều luật trong corpus.

    Args:
        articles: Danh sách các bản ghi Điều luật từ parsed_legal_articles.jsonl.

    Returns:
        Danh sách phẳng gồm toàn bộ các chunk được tạo ra.
    """
    all_chunks: List[Dict[str, Any]] = []
    for art in articles:
        chunks = split_article_to_chunks(
            art,
            max_article_tokens=max_article_tokens,
            target_group_tokens=target_group_tokens,
            max_chunk_tokens=max_chunk_tokens,
            tokenizer=tokenizer
        )
        all_chunks.extend(chunks)
    return all_chunks
