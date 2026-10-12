#!/usr/bin/env python3
"""
Module: structure_aware_chunker.py
Task: 4.1 - Cài đặt logic Context Header Injection & Structure-Aware Chunking

Purpose:
  - Cung cấp hàm `inject_context_header(article_metadata, content) -> str`
    nhằm bổ sung Header định danh pháp lý đầy đủ vào từng đoạn chunk trước khi embedding.
  - Bảo toàn tuyệt đối xuất xứ của điều luật (Tên văn bản, Số hiệu, Lĩnh vực, Chương, Mục, Số Điều, Tiêu đề).
  - Đo độ dài token trên chính `chunk_text` hoàn chỉnh (sau khi đã chèn Header) bằng tokenizer BAAI/bge-m3.
  - Thiết lập ngưỡng mục tiêu 800 tokens (soft target) tối ưu cho dense vector biểu diễn ngữ nghĩa,
    phân biệt với giới hạn cứng của mô hình (8.192 tokens của BGE-M3).
  - Cung cấp cơ chế xử lý fallback an toàn tại ranh giới câu/đoạn khi một đơn vị nhỏ nhất (Khoản/Điểm) vượt ngưỡng.
  - Bảo toàn phần dẫn nhập (clause intro / preamble) của Khoản/Điều khi phân mảnh thành nhiều chunk con
    mà không làm sai lệch nội dung hay đánh số lại Điểm.
  - Phân tách rạch ròi giữa Header hiển thị/truy vấn (`chunk_text`) và Payload metadata có cấu trúc
    để lưu trữ và tạo Index lọc cứng trên Vector Database (Qdrant).
"""

import re
from typing import Dict, Any, Optional, List, Tuple

# Regex phát hiện Header đã tồn tại ở đầu văn bản (chống trùng lặp Header)
HEADER_PREFIX_REGEX = re.compile(r"^\[VĂN BẢN:\s*[^\]]+\](?:\n\n|\n)?", re.UNICODE)

# Các hằng số chuẩn hóa về kích thước token
TARGET_CHUNK_TOKENS: int = 800     # Mục tiêu chunk tối ưu cho dense vector (soft target)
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
            _TOKENIZER_INSTANCE = AutoTokenizer.from_pretrained("BAAI/bge-m3")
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
    if article_title and str(article_title).strip():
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

    Args:
        article_metadata: Metadata Điều luật.
        content: Nội dung chunk.
        tokenizer: Tokenizer tùy chọn.

    Returns:
        Tổng số token của chuỗi chunk_text cuối cùng.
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

    Args:
        content: Nội dung của nhóm Điểm hoặc phân đoạn con.
        clause_intro: Đoạn dẫn nhập của Khoản (ví dụ: '12. Sửa đổi, bổ sung Điều 24 như sau:').

    Returns:
        Nội dung đã được ghép phần dẫn nhập ở đầu.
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
      - Giữ nguyên thứ tự tuần tự của văn bản.

    Args:
        text: Văn bản đơn lẻ quá dài.
        max_tokens: Ngưỡng token mục tiêu (mặc định 800).
        tokenizer: Tokenizer tùy chọn.

    Returns:
        Danh sách các đoạn văn bản con hợp lệ.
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

        # Kiểm tra nếu tất cả các chunks con đều nhỏ hơn hoặc đã được phân nhỏ tốt hơn
        if len(chunks) > 1:
            # Đệ quy kiểm tra các chunks con nếu vẫn có chunk vượt ngưỡng
            refined_chunks: List[str] = []
            for c in chunks:
                if count_tokens(c, tokenizer=tokenizer) > max_tokens:
                    refined_chunks.extend(split_text_by_safe_boundaries(c, max_tokens, tokenizer))
                else:
                    refined_chunks.append(c)
            return refined_chunks

    # Bước 2: Phân tách theo ranh giới câu (nếu là một dòng văn bản duy nhất quá dài)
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

    # Trường hợp bất khả kháng (1 câu liên tục không có dấu câu): Giữ nguyên văn bản,
    # không cắt cụt giữa chừng vì BGE-M3 hỗ trợ tối đa tới 8.192 tokens.
    return [stripped]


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

    Cung cấp các trường lọc cứng (hard-filtering):
      - law_id (Keyword)
      - domain (Keyword)
      - article_number (Integer/Keyword)
      - clause_ids (Array[Integer/String])
      - point_ids (Array[String])
      - status (Keyword)
      - is_annex (Boolean)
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
