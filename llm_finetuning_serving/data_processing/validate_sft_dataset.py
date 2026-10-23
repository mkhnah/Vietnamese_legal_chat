#!/usr/bin/env python3
"""Independently reread an exported SFT JSONL and resolve its source citations."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from llm_finetuning_serving.data_processing.create_sft_dataset import (
    DEFAULT_INPUT, DEFAULT_METADATA, DEFAULT_OUTPUT, load_sources, load_metadata, validate_dataset,
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    try:
        records, _ = load_sources(args.input, args.strict)
        result = validate_dataset(args.dataset, {r["record_id"]: r for r in records},
                                  load_metadata(args.metadata), args.strict)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Lỗi: {exc}\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
