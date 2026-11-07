#!/usr/bin/env bash
# Resolve repository root regardless of the caller's current directory.
set -euo pipefail
task62_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$task62_root"
exec "${PYTHON_BIN:-python}" -m backend.import_data "$@"
