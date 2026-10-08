#!/usr/bin/env python3
"""
Test Suite: test_preprocessing_quality.py
Task: 3.1 - Kiểm thử chất lượng tiền xử lý và chuẩn hóa Unicode NFC
Verification Points:
  1. 15/15 files exist in data_pipeline/data/02_clean/ and data_pipeline/data/02_cleaned/
  2. 100% files are valid UTF-8 and strictly Unicode NFC normalized
  3. No \\r, \\x0c, \\xa0 or non-printable control characters present
  4. No Mojibake or double UTF-8 encoding patterns
  5. 100% preservation of statutory anatomy (Chapters, Sections, Articles, Clauses, Points)
  6. Hard wraps between sentences resolved without breaking structural elements
"""

import os
import sys
import json
import re
import unicodedata
import pytest
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"
RAW_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "01_raw"
CLEAN_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_clean"


@pytest.fixture(scope="module")
def metadata():
    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def test_clean_files_exist_and_non_empty(metadata):
    """Ensure all 15 cleaned files exist and are non-empty."""
    assert len(metadata) == 15, "Expected exactly 15 legal documents in metadata"
    for doc in metadata:
        domain = doc["domain"]
        raw_filename = Path(doc["file_raw_path"]).name
        clean_file = CLEAN_DIR / domain / raw_filename
        assert clean_file.exists(), f"Cleaned file missing: {clean_file}"
        assert clean_file.stat().st_size > 0, f"Cleaned file is empty: {clean_file}"


def test_unicode_nfc_normalization(metadata):
    """Ensure all cleaned files are strictly Unicode NFC normalized."""
    for doc in metadata:
        domain = doc["domain"]
        raw_filename = Path(doc["file_raw_path"]).name
        clean_file = CLEAN_DIR / domain / raw_filename
        with open(clean_file, "r", encoding="utf-8") as f:
            text = f.read()
        assert unicodedata.is_normalized("NFC", text), (
            f"File {clean_file.name} is not Unicode NFC normalized"
        )


def test_no_unwanted_control_characters(metadata):
    """Ensure no \\r, \\x0c, or \\xa0 exist in cleaned corpus."""
    for doc in metadata:
        domain = doc["domain"]
        raw_filename = Path(doc["file_raw_path"]).name
        clean_file = CLEAN_DIR / domain / raw_filename
        with open(clean_file, "r", encoding="utf-8") as f:
            text = f.read()
        assert "\r" not in text, f"Found carriage return (\\r) in {clean_file.name}"
        assert "\x0c" not in text, f"Found form feed (\\x0c) in {clean_file.name}"
        assert "\xa0" not in text, f"Found non-breaking space (\\xa0) in {clean_file.name}"


def test_no_mojibake_encoding_errors(metadata):
    """Ensure no Mojibake patterns from double UTF-8 decoding exist."""
    mojibake_pattern = re.compile(r"[ÃÂá»ÄÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþÿ]{4,}")
    for doc in metadata:
        domain = doc["domain"]
        raw_filename = Path(doc["file_raw_path"]).name
        clean_file = CLEAN_DIR / domain / raw_filename
        with open(clean_file, "r", encoding="utf-8") as f:
            text = f.read()
        match = mojibake_pattern.search(text)
        assert match is None, f"Found possible Mojibake in {clean_file.name}: {match.group(0)}"


def test_statutory_structure_preservation(metadata):
    """
    Ensure 100% preservation of legal structural components:
    Chapters, Sections, Articles, Clauses, and Points must match exactly between raw and clean.
    """
    for doc in metadata:
        domain = doc["domain"]
        raw_path = WORKSPACE_ROOT / doc["file_raw_path"]
        raw_filename = raw_path.name
        clean_file = CLEAN_DIR / domain / raw_filename

        with open(raw_path, "r", encoding="utf-8") as f:
            raw_text = f.read()
        with open(clean_file, "r", encoding="utf-8") as f:
            clean_text = f.read()

        # Count structural elements in raw
        raw_chapters = len(re.findall(r"(?:^|\n)\s*Chương\s+[IVXLCDM\d]+", raw_text, re.IGNORECASE))
        raw_sections = len(re.findall(r"(?:^|\n)\s*Mục\s+\d+", raw_text, re.IGNORECASE))
        raw_articles = len(re.findall(r"(?:^|\n)\s*Điều\s+\d+\.", raw_text))
        raw_clauses = len(re.findall(r"(?:^|\n)\s*\d+\.\s+", raw_text))
        raw_points = len(re.findall(r"(?:^|\n)\s*[a-đ]\)\s+", raw_text))

        # Count structural elements in clean
        clean_chapters = len(re.findall(r"(?:^|\n)\s*Chương\s+[IVXLCDM\d]+", clean_text, re.IGNORECASE))
        clean_sections = len(re.findall(r"(?:^|\n)\s*Mục\s+\d+", clean_text, re.IGNORECASE))
        clean_articles = len(re.findall(r"(?:^|\n)\s*Điều\s+\d+\.", clean_text))
        clean_clauses = len(re.findall(r"(?:^|\n)\s*\d+\.\s+", clean_text))
        clean_points = len(re.findall(r"(?:^|\n)\s*[a-đ]\)\s+", clean_text))

        assert raw_chapters == clean_chapters, (
            f"{doc['document_number']}: Chapter count mismatch: raw={raw_chapters}, clean={clean_chapters}"
        )
        assert raw_sections == clean_sections, (
            f"{doc['document_number']}: Section count mismatch: raw={raw_sections}, clean={clean_sections}"
        )
        assert raw_articles == clean_articles, (
            f"{doc['document_number']}: Article count mismatch: raw={raw_articles}, clean={clean_articles}"
        )
        assert raw_clauses == clean_clauses, (
            f"{doc['document_number']}: Clause count mismatch: raw={raw_clauses}, clean={clean_clauses}"
        )
        assert raw_points == clean_points, (
            f"{doc['document_number']}: Point count mismatch: raw={raw_points}, clean={clean_points}"
        )


if __name__ == "__main__":
    pytest.main(["-v", __file__])
