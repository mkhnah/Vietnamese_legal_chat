# Task 6.2 — BGE-M3 embedding & Qdrant import

**Nghiệm thu ngày 06/11/2026: PASS.** Đã import và quét độc lập toàn bộ **1.815/1.815 chunks** trên Qdrant thật. Mọi payload/text khớp nguồn; vector 1024 chiều, finite và chuẩn hóa. Chạy lại dùng cache: **0 encode mới, 0 upsert**, count giữ nguyên **1.815**. Tổng kiểm thử: **262 PASS**, gồm hai integration test.

Status: **PASS**. UTC: 2026-11-06T02:56:33.542260+00:00. Runtime: 913.643 seconds.

## Results

| Metric | Value |
|---|---|
| `total_chunks` | 1815 |
| `valid_chunks` | 1815 |
| `invalid_chunks` | 0 |
| `duplicate_chunk_ids` | 0 |
| `total_vectors_ready` | 1815 |
| `encoded_this_run` | 1815 |
| `cache_hits` | 0 |
| `verified_points` | 1815 |
| `upserted_points` | 1815 |
| `skipped_existing_points` | 0 |
| `successful_batches` | 114 |
| `failed_batches` | 0 |
| `retry_attempts` | 0 |
| `points_before` | 451 |
| `existing_input_points_before` | 451 |
| `expected_points_after` | 1815 |
| `points_after` | 1815 |

Source: `/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/03_chunks/legal_chunks.jsonl`; SHA-256: `20fc818b1515e7eec5c421304dca1180864371a159a134e5f620f3c2bad4a811`.
Model: `BAAI/bge-m3`, revision `5617a9f61b028005a4858fdac845db406aefb181`. Dimension 1024, normalized float32, COSINE.
Device `cpu`, batch size `16`. Collection `legal_scoped_collection`.
Inference dtype `float32`; cached/uploaded vectors are always float32.
All 1815 confirmed points were read back with full payload and vectors; details and random samples are in [qdrant_import_report.json](qdrant_import_report.json).
Error (if any): `none`.

## Implementation and resume

- Reuses Task 6.1 `QdrantVectorManager` and Settings; verifies existing collection and three index types without creating or changing schema.
- Embeds original `chunk_text` (or `text` if that is the source field), without prefixes, rewriting or silent sequence truncation. All source keys/nested metadata are retained exactly; no invented `text` alias.
- Batches are ordered by content length to reduce padding; source rows and their contents are never reordered on disk or modified.
- Point ID: UUIDv5 with URL namespace and `vietnamese-legal-rag:chunk:<chunk_id>`. Ordering/batch size does not affect IDs. Unrelated point-ID collisions stop import.
- SQLite embedding cache commits before upsert and verifies SHA-256, dimension, finite values and L2 norm. Cache key includes exact text, model revision and normalization; metadata changes still refresh payload.
- Upsert uses `wait=True`; only COMPLETED plus successful full read-back checkpoints a written batch. Resume rechecks server state rather than trusting stale upload markers. Retries only temporary transport/HTTP failures with bounded exponential backoff.
- Exact point counts: expected final = before + valid input - input IDs already present. Unrelated existing points are retained. A mismatch fails acceptance instead of deleting data.
- String article numbers retained: 52. The unchanged Integer index from Task 6.1 cannot numerically filter these annex labels; no conversion or schema migration was performed.
- Source files are never written. No collection/index/point deletion, BM25, hybrid search or reranker.

## Run

```bash
./backend/import_data.sh --device cpu --batch-size 32
# Resume safely with the same command/cache, optionally changing batch size.
./backend/import_data.sh --help
```

The interpreter must have backend dependencies installed; `PYTHON_BIN` can select an existing environment. Model/cache downloads require network access unless `--local-files-only` is used with a complete model cache.
The fixed revision and official dense usage are documented in the [BGE-M3 model repository](https://huggingface.co/BAAI/bge-m3/tree/5617a9f61b028005a4858fdac845db406aefb181).

## Kiểm chứng độc lập trên Qdrant thật

Bằng chứng: [qdrant_import_verification.json](qdrant_import_verification.json).

- Quét toàn bộ collection bằng `scroll`, đọc cả payload và vector; xác minh **1.815 ID**, không có ID lạ, thiếu hoặc trùng.
- So sánh **toàn bộ trường metadata lồng nhau và nội dung gốc** của từng point, bao gồm `chunk_id`, `law_id`, `domain`, `article_number`, `chunk_text`, cấu trúc Điều/Khoản/Điểm và thông tin nguồn.
- Kiểm tra tất cả vector: đúng 1024 chiều, không NaN/Inf, norm hợp lệ; khớp embedding cache với sai số float32 tối đa **2.9802322387695312e-08**.
- Lưu kết quả 8 mẫu ngẫu nhiên với seed 42 và thêm một mẫu phụ lục trong JSON để kiểm tra thủ công; các mẫu đều có SHA-256 text, số trường payload, dimension và norm.
- Collection sau import vẫn là một dense vector không đặt tên, 1024/COSINE, `on_disk_payload=true`; ba index giữ nguyên `domain=keyword`, `law_id=keyword`, `article_number=integer`, status green.

| Đối chiếu | Lượt nghiệm thu | Chạy lại từ cache, batch 32 |
|---|---:|---:|
| Chunks hợp lệ/được xác minh | 1.815 | 1.815 |
| Vector encode mới | 1.815 | 0 |
| Cache hits | 0 | 1.815 |
| Point upsert | 1.815 | 0 |
| Batch thành công / thất bại | 114 / 0 | 57 / 0 |
| Count chính xác trước / sau | 451 / 1.815 | 1.815 / 1.815 |

Lượt chạy lại dùng SDK/HTTP thật với event hook chỉ quan sát request, không mock. Các request POST trong lượt này chỉ dùng endpoint đọc point/count; **không có PUT/PATCH/DELETE hoặc upsert**, không load Torch/model. Cấu hình, schema và count trước/sau không đổi.

Đã chạy lại cả **CLI đầy đủ** bằng venv Python 3.11, batch 32: PASS, 1.815 cache hits, 0 encode, 0 upsert, 57 batch thành công, count 1.815 → 1.815. Kết quả nằm trong trường `cli_rerun` của JSON kiểm chứng; báo cáo lượt import gốc được giữ nguyên.

451 point trước lượt nghiệm thu đến từ chính chunks nguồn đã được nạp trong các lượt thử/resume trước đó. Collection ban đầu của task có 0 point. Đối soát lượt nghiệm thu: **451 + 1.815 − 451 = 1.815**; các ID ổn định được upsert thay vì nhân đôi.

## Phiên bản và môi trường kiểm thử

Import toàn bộ dùng Python 3.13 trong venv tạm `/tmp/legal_task61_venv`, thư viện sẵn có: Qdrant client 1.9.2, sentence-transformers 5.2.0, Torch 2.10.0, Transformers 4.57.3, NumPy 2.3.5, HTTPX 0.28.1. Server thực là Qdrant v1.9.0.

Đã tạo thêm venv độc lập **Python 3.11** tại `/tmp/legal_task62_compat_env` để kiểm chứng các phiên bản nằm trong backend requirements:

| Thư viện | Phiên bản kiểm chứng |
|---|---|
| Torch | 2.4.1 |
| sentence-transformers | 3.1.1 |
| Transformers | 4.45.2 |
| NumPy | 1.26.4 |
| qdrant-client | 1.9.2 |
| HTTPX | 0.27.2 |
| portalocker | 2.10.1 |

Trên môi trường này, **96 tests PASS**, gồm cả integration với collection thật và cache thật. Đồng thời đã load đúng revision BGE-M3 và encode một chunk nguồn thật: shape `(1, 1024)`, finite, norm `1.0`. Chi tiết: [qdrant_import_compatibility.json](qdrant_import_compatibility.json). Việc kiểm chứng này không cài lại toàn bộ backend/application stack.

Requirements chỉ bổ sung `portalocker` cho khóa cache và nâng minimum sentence-transformers lên 3.1.1 để có `model_kwargs`/`local_files_only`; giữ các bounds còn lại. API tương ứng có trong [mã nguồn chính thức v3.1.1](https://github.com/UKPLab/sentence-transformers/blob/v3.1.1/sentence_transformers/SentenceTransformer.py).

## Test và kiểm tra phạm vi

```bash
RUN_QDRANT_IMPORT_INTEGRATION=1 RUN_QDRANT_INTEGRATION=1 \
  /tmp/legal_task62_compat_env/bin/python -m pytest -q \
  tests/test_import_data.py tests/test_qdrant_vector_manager.py
# 96 PASS: 94 unit + 2 integration
```

Test bao phủ: JSONL/UTF-8 và trường bắt buộc, duplicate IDs, dimension/NaN/Inf/norm, payload đầy đủ, UUID ổn định, batch upsert, retry HTTP/transport, timeout sau khi server đã áp dụng upsert, resume không re-encode, checkpoint cũ nhưng point đã thiếu, acknowledgement/read-back chưa hoàn tất, xung đột ID, cache hỏng/khóa cache, nguồn thay đổi, count mismatch, chạy lại cùng importer, wrapper shell/Python từ thư mục khác và chống ghi đè nguồn.

Regression liên quan đã chạy **166 PASS**:

```bash
/tmp/legal_task61_venv/bin/python -m pytest -q \
  tests/test_sft_dataset.py tests/test_sft_quality_audit.py tests/test_sft_split.py \
  tests/test_context_header_injection.py tests/test_sub_article_splitter.py
```

Tổng **262 test riêng biệt PASS**. `bash -n`, kiểm tra cú pháp Python và `git diff --check` đều đạt.

Đối chiếu SHA-256 snapshot 694 file trước task: dữ liệu nguồn, các `.env`, code/config Task 6.1, benchmark/SFT artifacts và DOCX giữ nguyên. Chỉ chỉnh `.gitignore`, requirements và mục Task 6.2 trong TODO; các file còn lại được tạo mới cho Task 6.2. Task 6.3–6.5 giữ nguyên.

## Vận hành và giới hạn đã ghi nhận

- Lượt thử đầu phát hiện sai lệch làm tròn khi embedding FP16 được Qdrant COSINE chuẩn hóa lại; read-back đã chặn nghiệm thu batch. Đã chuẩn hóa float32 trước cache/upload và bổ sung regression test. Lượt nghiệm thu cuối dùng hoàn toàn FP32.
- Máy 8 GB RAM bị swap khi dùng MPS; CPU FP16 cũng chậm trên máy này. Runtime được chọn sau kiểm tra là CPU FP32/batch 16, thời gian lượt hoàn tất **913.643 giây**. Cache phân biệt inference dtype; các embedding FP16 thử trước đó không được trộn vào bộ FP32 nghiệm thu.
- 52 nhãn phụ lục dạng chuỗi được giữ nguyên, 1.763 `article_number` là số nguyên. Không ép kiểu hoặc sửa schema Integer để tránh mất metadata pháp lý.
- Cache embedding bền vững ở `backend/.import_cache/bge_m3.sqlite3`, được git ignore; trọng số model nằm trong cache tạm `/tmp/legal_task62_models`. Resume với cùng model revision/dtype sẽ dùng lại embedding hợp lệ và vẫn xác minh point trên server.
- Retry lỗi tạm thời đã được kiểm tra bằng unit tests; lượt nghiệm thu không gặp lỗi mạng. Integration thực hiện trên server local đơn node, không kiểm thử deployment phân tán.

Lệnh đã dùng cho lượt nghiệm thu:

```bash
PYTHON_BIN=/tmp/legal_task61_venv/bin/python ./backend/import_data.sh \
  --device cpu --dtype float32 --batch-size 16 \
  --model-cache /tmp/legal_task62_models --local-files-only
```

Có thể dùng interpreter của venv Python 3.11 đã kiểm chứng để chạy lại từ cache mà không tăng count:

```bash
PYTHON_BIN=/tmp/legal_task62_compat_env/bin/python ./backend/import_data.sh \
  --device cpu --dtype float32 --batch-size 32
```
