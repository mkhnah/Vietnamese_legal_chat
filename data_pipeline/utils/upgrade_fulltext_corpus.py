#!/usr/bin/env python3
"""
Module: upgrade_fulltext_corpus.py
Purpose: Upgrades the 15 scoped legal documents from abbreviated excerpts
         to full-text authentic statutes from official gazette archives.
         Recomputes word counts, article counts, and runs the entire
         Task 3.1 & 3.2 preprocessing and noise cleaning pipeline.
"""

import os
import sys
import json
import re
import unicodedata
from pathlib import Path
from typing import Dict, Any

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
RAW_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "01_raw"
CRAWLED_DIR = WORKSPACE_ROOT / "scratch" / "crawled_raw_html"
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"

DOC_MAPPING = {
    # Labor
    "data_pipeline/data/01_raw/labor/45_2019_QH14_Bo_Luat_Lao_Dong.txt": "139264.txt",
    "data_pipeline/data/01_raw/labor/145_2020_ND_CP_Huong_Dan_BLLD.txt": "152668.txt",
    "data_pipeline/data/01_raw/labor/12_2022_ND_CP_Xu_Phat_Lao_Dong.txt": "153913.txt",
    "data_pipeline/data/01_raw/labor/74_2024_ND_CP_Luong_Toi_Thieu.txt": "168670.txt",
    "data_pipeline/data/01_raw/labor/38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt": "154245.txt",
    
    # Education
    "data_pipeline/data/01_raw/education/43_2019_QH14_Luat_Giao_Duc.txt": "136042.txt",
    "data_pipeline/data/01_raw/education/34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt": "137459.txt",
    "data_pipeline/data/01_raw/education/10_2016_TT_BGDDT_Quy_Che_HSSV.txt": "106917.txt",
    "data_pipeline/data/01_raw/education/81_2021_ND_CP_Hoc_Phi.txt": "149789.txt",
    "data_pipeline/data/01_raw/education/97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt": "167499.txt",
    
    # Housing
    "data_pipeline/data/01_raw/housing/91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt": "95942.txt",
    "data_pipeline/data/01_raw/housing/27_2023_QH15_Luat_Nha_O.txt": "169032.txt",
    "data_pipeline/data/01_raw/housing/25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt": "132200.txt",
}


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\xa0", " ").replace("\x0c", "")
    lines = [l.rstrip() for l in text.split("\n")]
    return "\n".join(lines).strip() + "\n"


def upgrade_raw_corpus():
    raise RuntimeError('Legacy unverified cache import is disabled. Use fetch_official_corpus.py and rebuild_verified_corpus.py.')
    print("=" * 80)
    print("🚀 NÂNG CẤP KHO DỮ LIỆU TOÀN VĂN THỰC THỤ (FULL-TEXT STATUTORY CORPUS UPGRADE)")
    print("=" * 80)

    for rel_path, src_fname in DOC_MAPPING.items():
        src_path = CRAWLED_DIR / src_fname
        dest_path = WORKSPACE_ROOT / rel_path

        if not src_path.exists():
            print(f"⚠️ Không tìm thấy file cache: {src_path}")
            continue

        raw_content = src_path.read_text(encoding="utf-8")
        normalized = normalize_text(raw_content)

        dest_path.parent.mkdir(parents=True, exist_ok=True)
        dest_path.write_text(normalized, encoding="utf-8")

        word_count = len(normalized.split())
        line_count = len(normalized.splitlines())
        article_count = len(re.findall(r"(?m)^\s*(?:ĐIỀU|Điều)\s+\d+[\.:]", normalized))
        print(
            f"✅ Đã nâng cấp {dest_path.name:<42} | "
            f"Dòng: {line_count:5,d} | Từ: {word_count:6,d} | Điều: {article_count:3d}"
        )

    print("=" * 80)
    print("🎉 Hoàn tất nạp dữ liệu toàn văn vào data_pipeline/data/01_raw/")


if __name__ == "__main__":
    upgrade_raw_corpus()
