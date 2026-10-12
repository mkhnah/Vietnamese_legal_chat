#!/usr/bin/env python3
"""
Module: splitter.py (Backend)
Task: 4.1 - Phục vụ logic Context Header Injection và Splitter cho Backend RAG Pipeline.

Re-exports and extends utilities from data_pipeline.utils.structure_aware_chunker.
"""

import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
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

__all__ = [
    "TARGET_CHUNK_TOKENS",
    "MAX_MODEL_TOKENS",
    "count_tokens",
    "measure_chunk_tokens",
    "inject_context_header",
    "extract_context_header",
    "format_content_with_intro",
    "split_text_by_safe_boundaries",
    "build_chunk_payload"
]
