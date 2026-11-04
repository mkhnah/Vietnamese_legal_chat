# Task 6.1 — Qdrant Vector Collection

Ngày nghiệm thu: **2026-11-04**. Kết quả: **PASS**, đã xác minh trên server thật.

## 1. Repository và kiến trúc kết nối

- `backend/src/` trước task có `config.py`, `splitter.py`, `__init__.py`; chưa có client Qdrant dùng chung.
- `backend/src/config.py` đã có central `Settings` từ `pydantic-settings`, cấu hình HOST/PORT/API_KEY/COLLECTION_NAME. Module mới tái sử dụng cấu hình này.
- `database/docker-compose.yml`: image `qdrant/qdrant:v1.9.0`, container `legal_qdrant`, REST 6333, gRPC 6334, volume `legal_qdrant_storage`. Không sửa compose hoặc volume.
- `backend/requirements.txt` đã khai báo `qdrant-client>=1.8.0,<1.12.0`; không cần thay dependencies.
- Repo dùng `.env.template` và `backend/.env.template`; cập nhật hai template có sẵn, không thêm `.env.example` trùng chức năng.
- Dùng logging chuẩn Python, không thêm framework hoặc connection manager khác.

`QdrantVectorManager` dùng SDK chính thức, REST đồng bộ (`prefer_grpc=False`), timeout mặc định 10 giây. Có thể inject client và Settings. Manager chỉ đóng client tự khởi tạo; client được inject do caller quản lý.

API công khai:

| Phương thức | Kết quả/hành vi |
|---|---|
| `check_connection()` | Đọc danh sách collections, kiểm tra API phản hồi hợp lệ |
| `create_collection()` | Tạo nếu thiếu; xác minh vector nếu đã tồn tại; trả bool vừa tạo |
| `create_payload_indexes()` | Kiểm tra toàn bộ index hiện có trước khi ghi, chỉ bổ sung index thiếu; trả danh sách vừa tạo |
| `ensure_collection()` | Kiểm tra kết nối, collection, indexes và health cuối cùng; trả snapshot kèm kết quả tạo |
| `get_collection_info()` | Chỉ đọc cấu hình, số points/vectors, schema và status |
| `close()` / context manager | Giải phóng client do manager sở hữu |

## 2. Phiên bản và cấu hình thực tế

SDK kiểm thử: **qdrant-client 1.9.2**. Server trả về **1.9.0**, commit `b99d507496a40b0895fff76eb2fa7a5cfdb701a9` qua `GET /`. Image thực tế khớp compose.

Client 1.9.2 có `create_collection(..., on_disk_payload=True)` và `create_payload_index(..., wait=True)`; không dùng `recreate_collection`. API server 1.9 hỗ trợ `on_disk_payload` ở cấp collection và trả về `payload_schema` trong thông tin collection. Tham chiếu: [SDK v1.9.2](https://github.com/qdrant/qdrant-client/blob/v1.9.2/qdrant_client/qdrant_client.py), [Create collection v1.9](https://api.qdrant.tech/v-1-9-x/api-reference/collections/create-collection), [Get collection v1.9](https://api.qdrant.tech/v-1-9-x/api-reference/collections/get-collection).

| Thuộc tính | Kết quả trên server |
|---|---|
| Collection | `legal_scoped_collection` |
| Vector | Một dense vector không đặt tên |
| Size | `1024` |
| Distance | `Cosine` |
| `on_disk_payload` | `true` |
| Index `domain` | `keyword` |
| Index `law_id` | `keyword` |
| Index `article_number` | `integer` |
| Status / optimizer | `green` / `ok` |
| Points count | `0` |
| Indexed vectors count | `0` |

Không thêm sparse/named vectors, quantization hoặc tuning. Số indexed vectors bằng 0 phù hợp collection rỗng; chưa thực hiện Task 6.2.

## 3. Environment và cách chạy

```dotenv
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=
QDRANT_COLLECTION=legal_scoped_collection
QDRANT_TIMEOUT=10
```

- `QDRANT_URL` ưu tiên hơn HOST/REST PORT; nếu không đặt URL, dùng `QDRANT_HOST=localhost`, `QDRANT_PORT=6333`. gRPC port vẫn được đọc từ cấu hình chung.
- `QDRANT_COLLECTION` ưu tiên hơn alias cũ `QDRANT_COLLECTION_NAME`; default mới là `legal_scoped_collection` nếu cả hai chưa được đặt.
- **Hai file `.env` hiện tại giữ nguyên**, đang đặt tên legacy `vietnamese_legal_chunks`. Để chạy đúng collection Task 6.1 trên checkout hiện tại, dùng `--collection legal_scoped_collection` như dưới đây hoặc export `QDRANT_COLLECTION`. Không tự đổi tên/migrate collection legacy.
- URL phải dùng HTTP(S), không chứa credentials, query hoặc fragment. URL không có port dùng port HTTP(S) chuẩn; hỗ trợ path prefix của reverse proxy qua tham số SDK tương ứng.
- API key không nằm trong source, log hoặc báo cáo. Thông báo lỗi không in URL, response body hoặc chuỗi exception gốc.

Từ thư mục gốc repository, trong environment đã cài dependencies backend:

```bash
# Tạo hoặc xác minh collection và indexes
python -m backend.src.vectorize --collection legal_scoped_collection

# Chỉ đọc, không tạo collection/index
python -m backend.src.vectorize --collection legal_scoped_collection --info

# Unit tests; integration mặc định skip
python -m pytest -q tests/test_qdrant_vector_manager.py

# Integration thật, giữ collection sau kiểm thử, không ghi/xóa points
RUN_QDRANT_INTEGRATION=1 python -m pytest -q -s tests/test_qdrant_vector_manager.py
```

Integration dùng `http://localhost:6333` mặc định; có thể đặt `QDRANT_INTEGRATION_URL` cho server kiểm thử được chỉ định. Test chỉ chạy khi opt-in và luôn nhắm `legal_scoped_collection`.

Environment nghiệm thu là venv tạm `/tmp/legal_task61_venv`, Python 3.13. SDK 1.9.2 được cài riêng bằng `python -m pip install 'qdrant-client==1.9.2'`; không cài toàn bộ stack embedding và không sửa environment gốc. Venv dùng system site packages (Pydantic 2.13.5, pydantic-settings 2.12.0, HTTPX 0.28.1, NumPy 2.3.5, pytest 8.4.2). Đây là bằng chứng cho module quản lý collection; chưa xác nhận toàn bộ stack theo lockfile hay toàn bộ dải phiên bản requirements. Đặc biệt HTTPX/NumPy hiện có nằm ngoài giới hạn backend requirements; không mở rộng phạm vi để thay dependencies của các task khác.

## 4. Xử lý lỗi và bảo vệ dữ liệu

- Không kết nối được/timeout/TLS: báo lỗi transport và hướng kiểm tra server, URL, port, network.
- HTTP 401/403: lỗi authentication, yêu cầu kiểm tra API key/access policy.
- URL không hợp lệ: lỗi configuration trước khi kết nối.
- API response không hợp lệ, signature SDK không hỗ trợ, HTTP 405/422: lỗi compatibility. HTTP khác giữ status code trong thông báo và yêu cầu kiểm tra server/API/collection; CLI exit code 1.
- Sai dimension, distance, vector mode, disk payload, sparse/collection quantization: lỗi schema, yêu cầu migration rõ ràng. Không tự sửa cấu hình.
- Index sai kiểu: preflight tất cả trường trước khi thêm bất kỳ index nào. Index ngoài ba trường yêu cầu được giữ nguyên.
- Index thiếu: chỉ tạo phần thiếu với `wait=True`, kiểm tra acknowledgement và đọc lại schema thực tế. Nếu SDK/server không thực sự tạo index, không báo thành công.
- Collection chỉ được báo hoàn tất khi trạng thái `green`, optimizer `ok`, vector và cả ba index đều đã xác minh.
- Tạo collection đồng thời: nếu nhận HTTP 400/409, chỉ chấp nhận sau khi kiểm tra collection đã tồn tại và xác minh schema.
- Nếu một thao tác tạo thất bại giữa chừng, collection/index đã tạo được giữ lại để kiểm tra/chạy lại; không rollback bằng thao tác xóa.

Không có đường gọi API xóa collection/index/points, không upsert, không embedding/import. Không thay payload/vector hiện có. Các lỗi không bị bỏ qua để báo thành công giả.

## 5. Kiểm thử và bằng chứng integration

**43 unit tests + 1 integration test: 44 PASS.**

Unit tests dùng SDK Qdrant thật với `httpx.MockTransport` và server double có trạng thái. Double lưu cấu hình/indexes qua nhiều request, kiểm tra request tạo collection chính xác, từ chối route ghi dữ liệu/xóa ngoài phạm vi. Kiểm tra bao gồm:

- Khởi tạo/settings/client injection, URL ưu tiên, alias legacy/canonical, HTTPS port mặc định và proxy prefix.
- Kết nối; tạo/xác minh unnamed vector 1024/COSINE/disk payload và ba index đúng kiểu.
- Chạy hai lần không thêm writes; giữ point sentinel, số points và index khác.
- Sai size/distance/named/sparse/disk payload; sai từng kiểu payload index không gây ghi bổ sung.
- URL lỗi, HTTP authentication/API/server errors, timeout, response/interface SDK không tương thích.
- False acknowledgement, index không được lưu hoặc chưa hoàn tất, health lỗi không báo thành công.
- Tranh chấp tạo collection; CLI chỉ đọc/exit code lỗi; không in secret; lifecycle injected client.

Integration đã chạy trên container `legal_qdrant` hiện có. Docker Desktop ban đầu chưa chạy; đã bật Docker và chỉ start `legal_qdrant`. Redis/PostgreSQL và các container khác không được start. Snapshot trước thao tác: server 1.9.0, **0 collection**.

| Lần chạy | `created` | `indexes_created` | Points | Status |
|---|---|---|---|---|
| `ensure_collection()` lần 1 | `true` | domain, law_id, article_number | 0 | green |
| `ensure_collection()` lần 2 | `false` | rỗng | 0 | green |

CLI `--info` cũng đã xác minh cấu hình trên server thật. Integration được chạy lại sau thay đổi cuối cùng để xác nhận trạng thái đã tồn tại vẫn an toàn. Không dùng Qdrant `:memory:` làm bằng chứng payload indexing.

Regression: **166 PASS** với:

```bash
python -m pytest -q tests/test_sft_dataset.py tests/test_sft_quality_audit.py \
  tests/test_sft_split.py tests/test_context_header_injection.py \
  tests/test_sub_article_splitter.py
```

Tổng nghiệm thu: **210 PASS**. `git diff --check` không lỗi whitespace. Không chạy script health cũ có thao tác stop/start toàn bộ services và ghi PostgreSQL.

## 6. Kiểm tra phạm vi và giới hạn

- Đối chiếu SHA-256 695 file có sẵn trước task: các thay đổi chủ động chỉ gồm cấu hình/template và TODO đã nêu; pytest cập nhật thêm cache `nodeids` (file bị git ignore). Không mất file. `.env`, dữ liệu gốc, `legal_chunks.jsonl`, benchmark và SFT artifacts giữ nguyên.
- File DOCX đã có thay đổi từ trước được giữ nguyên byte theo snapshot đầu task; không tính là thay đổi của Task 6.1.
- Chỉ cập nhật phần Task 6.1 trong TODO; không sửa Task 6.2–6.5. Không thêm import_data, BM25, hybrid hoặc reranker.
- Server local không bật auth; auth/URL/API lỗi đã kiểm tra bằng HTTP double, chưa xác minh deployment có API key, TLS, cloud hoặc cluster phân tán.
- Integration collection rỗng; bảo toàn points hiện hữu được kiểm tra bằng server double. Chưa kiểm tra retrieval hoặc hiệu năng vì thuộc task sau.
- Snapshot số points/indexed vectors sử dụng trường thống kê do API trả về, không thực hiện scan/count chính xác hay cập nhật dữ liệu.
- Schema mismatch cần migration do người vận hành thiết kế riêng; manager sẽ không tự đổi hoặc xóa cấu trúc hiện có.

## 7. Kiểm chứng trực tiếp theo yêu cầu kiểm tra lại

Thời điểm: **2026-11-04 21:23:24 GMT+7** (14:23:24 UTC). Bằng chứng đầy đủ: [qdrant_live_verification.json](qdrant_live_verification.json).

- Container `legal_qdrant` đang healthy, image `qdrant/qdrant:v1.9.0`; HTTP server thực tại `http://localhost:6333` trả version `1.9.0`.
- Đọc `GET /collections` và `GET /collections/legal_scoped_collection` độc lập trước khi gọi manager: collection đã tồn tại, vector 1024/Cosine, `on_disk_payload=true`, status green.
- Schema thực tế: `domain=keyword`, `law_id=keyword`, `article_number=integer`.
- Gọi `ensure_collection()` **hai lần liên tiếp** bằng SDK thật 1.9.2, dùng transport HTTP mặc định; chỉ thêm event hook quan sát request, không mock và không thay phương thức SDK.

| Lần kiểm chứng | Thành công | `created` | `indexes_created` | HTTP của manager |
|---|---|---|---|---|
| 1, collection đã tồn tại | Có | false | [] | 6 GET |
| 2 | Có | false | [] | 6 GET |

Toàn bộ **12 request của manager đều là GET**, không có PUT/POST/PATCH/DELETE. Danh sách collection, cấu hình, schema index, số point và indexed vectors trước/sau không đổi. Collection có **0 point trước và sau**; lần kiểm chứng này xác nhận không phát sinh thao tác ghi/xóa, chưa kiểm thử bảo toàn dữ liệu trên collection thật có points.

Có thể tự xem trạng thái server (local không bật auth):

```bash
curl --fail --silent --show-error http://localhost:6333/collections/legal_scoped_collection

# SDK đã cài trong venv nghiệm thu; chạy lại lệnh này hai lần để xem kết quả idempotent
/tmp/legal_task61_venv/bin/python -m backend.src.vectorize --collection legal_scoped_collection
```
