# Task 6.4 — Hybrid Search với Reciprocal Rank Fusion

**TASK 6.4 – DONE. Nghiệm thu ngày 10/11/2026.** Đã chạy Qdrant thật, BGE-M3 đúng revision, BM25 index có sẵn và API/CLI Hybrid Search. **226 tests PASS, 2 SKIPPED**. Dữ liệu đo và thứ hạng đầy đủ: [hybrid_search_rrf_verification.json](hybrid_search_rrf_verification.json).

## 1. Audit và các điểm tích hợp

Đã đọc toàn bộ `backend/src/search.py`, `backend/src/vectorize.py`, Settings, `backend/import_data.py`, requirements, schema chunks, tests và các báo cáo Task 6.1–6.3 trước khi chỉnh code.

- Task 6.3 đã có `BM25SearchEngine`, `SearchResult`, tokenizer PyVi và artifact `backend/data/bm25_index.json.gz`. Loader đối chiếu toàn bộ documents với file nguồn và kiểm tra fingerprint. Chưa có domain filter.
- Task 6.1 có `QdrantVectorManager` quản lý kết nối/schema và exception đã che thông tin nhạy cảm; chưa có Dense Search. Task 6.2 có loader BGE-M3, model revision, kiểm tra vector và UUID point ổn định; tái sử dụng các thành phần này.
- Corpus có **1.815 chunks**, trường nội dung là `chunk_text`. Domain thực tế: `education=300`, `housing=944`, `labor=571`. Dùng giá trị thực trong dữ liệu; không tạo mapping hardcode từ các ví dụ `lao_dong`, `giao_duc`, `thue_tro`.
- Schema dùng `clause_ids`, `point_ids`, `chunk_level`, `part/chapter/section`, cùng provenance/verification/temporal metadata. Không giả định có `content`, `document_number`, `clause_number` hoặc `point`; nếu có trường bổ sung thì vẫn giữ nguyên.
- Chưa có HTTP route/module ứng dụng nào gọi search trong repository. Điểm tích hợp của task là API Python hiện tại và CLI trong cùng module; không thêm một hệ thống retrieval/connection khác.

Kế hoạch đã thực hiện: mở rộng BM25 bằng domain filter trước top-k; thêm adapter Dense chỉ đọc qua manager hiện tại; fusion thuần RRF bằng `chunk_id`; lấy metadata từ snapshot BM25 đã được xác minh với nguồn; kiểm thử unit, Qdrant/BGE thật và CLI; đối chiếu hashes trước/sau.

## 2. Kiến trúc và cách sử dụng

```text
query + domain
  ├─ BGE-M3 query embedding → Qdrant domain filter → Dense tối đa 20
  └─ BM25 index hiện có → chọn document đúng domain → BM25 tối đa 20
                  ↓
        đối chiếu metadata với nguồn chuẩn
                  ↓
     merge bằng chunk_id → RRF k=60 → tối đa 15
```

Dense dùng `backend.import_data.load_model`, revision **`5617a9f61b028005a4858fdac845db406aefb181`**, `float32`, normalize và prompt rỗng giống Task 6.2. Chỉ encode query; không gọi importer hoặc encode corpus. Có kiểm tra giới hạn sequence, vector 1024 chiều, finite và norm hợp lệ. Default load model từ cache local; kiểm tra CLS pooling để từ chối fallback mean pooling do cache thiếu file.

Truy vấn Qdrant qua `QdrantVectorManager`, collection **`legal_scoped_collection`**, `with_payload=True`, `with_vectors=False`, `limit=20`, `SearchParams(exact=True)`. Exact là tùy chọn cho request, không thay đổi cấu hình/index trên server. Không gọi `ensure_collection`, tạo/xóa collection/index hoặc ghi point.

BM25 giữ nguyên tokenizer, preprocessing, tokenized corpus, document positions và IDF toàn cục. Khi có domain, chọn đúng indices trước scoring bằng `get_batch_scores`, rồi xếp hạng/lấy top-k. Không lấy top 20 toàn cục rồi mới lọc domain. Không refit hoặc serialize lại index. Không có domain thì thứ hạng và score của **cả bảy query nghiệm thu Task 6.3 giữ nguyên hoàn toàn**, đã so sánh với JSON bằng chứng cũ.

```python
from backend.src.search import hybrid_search

results = hybrid_search("hợp đồng lao động", domain="labor", top_k=15)
for row in results:
    print(row.chunk_id, row.dense_rank, row.bm25_rank, row.rrf_score)
```

`HybridSearchResult` kế thừa `SearchResult`: giữ `chunk_id`, `chunk_text`, metadata đầy đủ và `score` là RRF; thêm `dense_rank`, `bm25_rank`, `dense_score`, `bm25_score`, property `rrf_score`, `source="hybrid"`. `to_dict()` có cả `score` và `rrf_score`. Trường retrieval nằm ngoài metadata pháp lý.

```bash
python -m backend.src.search hybrid 'hợp đồng lao động' --domain labor --top-k 15
python -m backend.src.search query 'học phí đại học' --domain education --top-k 20
```

API BM25 cũ vẫn dùng được; thêm keyword `domain` tùy chọn. CLI `query` mặc định vẫn là BM25. `hybrid` hỗ trợ `--source`/`--index` để load artifact riêng; task này không chạy lệnh build.

## 3. RRF, duplicate và metadata

Với rank bắt đầu từ **1**:

`RRF(d) = (1 / (60 + dense_rank) nếu có) + (1 / (60 + bm25_rank) nếu có)`.

Ví dụ Dense rank 2, BM25 rank 5: **`1/62 + 1/65 = 0.0315136476426799`**. Không cộng, normalize hoặc so sánh trực tiếp cosine score với BM25 score. Unit test xác minh chính xác ví dụ này và trường hợp rank 1.

- Khóa merge duy nhất là `chunk_id`. Hai chunks cùng nội dung, Điều hoặc số hiệu nhưng khác ID vẫn là hai ứng viên.
- Chunk chỉ có ở một nhánh vẫn tham gia fusion với thành phần còn lại bằng 0; có thể nằm ngoài kết quả cuối do giới hạn top 15.
- Nếu một nhánh lặp ID: giữ **rank/score của lần xuất hiện đầu**, chỉ đóng góp một lần, log warning; document khác giữ vị trí gốc, không nén lại rank. Mọi lần lặp vẫn được đối chiếu metadata; trùng ID nhưng khác metadata gây lỗi.
- Sort RRF giảm dần, hòa điểm theo `chunk_id` tăng dần. `top_k > 15` bị giới hạn còn 15; `top_k <= 0` hoặc query trắng trả `[]` trước khi load model/kết nối.
- Nguồn chuẩn là row từ BM25 đã được loader so sánh với JSONL gốc. Fusion bắt buộc nhận mapping canonical; cả Dense/BM25 được so sánh toàn bộ text và JSON metadata, phân biệt cả `true` với `1`. Không ghép hoặc ghi đè các trường khác nhau giữa hai nhánh.
- Unknown chunk, sai UUID–chunk mapping, metadata/text/domain conflict hoặc score không finite đều gây exception, không tự sửa dữ liệu.

## 4. Domain và hành vi khi có lỗi

`domain=None`: Qdrant tìm trên collection hiện có và BM25 tìm trên toàn bộ corpus. Integration xác nhận toàn bộ 1.815 points trong collection đúng tập nguồn.

Khi có domain: Qdrant dùng `Filter/FieldCondition(key="domain", MatchValue(value=domain))` với keyword index; BM25 dùng cùng giá trị để chọn document trước ranking. Không sửa domain/alias tự động. Domain không tồn tại trả rỗng ở cả hai nhánh. Domain rỗng hoặc sai kiểu là lỗi input.

Query được log bằng SHA-256 rút gọn và độ dài thay vì nội dung người dùng, để tránh lưu tên, tình huống pháp lý riêng hoặc credential. Log domain thực khi hợp lệ, số kết quả mỗi nhánh, merged/both/dense-only/BM25-only; DEBUG có top IDs và RRF scores. Không log toàn bộ legal text, URL credential, API key hoặc nội dung exception từ dịch vụ.

Lỗi một nhánh gây `RetrievalError` kèm log branch và loại lỗi; **không trả kết quả một nhánh như thể hybrid thành công**. Rỗng hợp lệ được phân biệt với failure. Source/index cũ cũng dừng truy xuất; không tự rebuild.

## 5. Kết quả integration thật

Chạy trên collection hiện có: **1.815 points**, 1024/COSINE, status green, `on_disk_payload=true`; indexes `domain=keyword`, `law_id=keyword`, `article_number=integer`.

| Query | Domain | Dense | BM25 | Cả hai | Sau merge | Final |
|---|---|---:|---:|---:|---:|---:|
| hợp đồng lao động | None | 20 | 20 | 7 | 33 | 15 |
| hợp đồng lao động | labor | 20 | 20 | 7 | 33 | 15 |
| học phí đại học | education | 20 | 20 | 14 | 26 | 15 |
| tiền đặt cọc | housing | 20 | 20 | 9 | 31 | 15 |
| Điều 115 | None | 20 | 6 | 2 | 24 | 15 |
| Khoản 2 Điều 20 | labor | 20 | 3 | 2 | 21 | 15 |
| hợp đồng lao động | domain_not_in_source | 0 | 0 | 0 | 0 | 0 |

Top 20 là giới hạn, không ép một nhánh phải có đủ 20. Các query căn cứ có ít BM25 matches hoặc domain không tồn tại được trả đúng số lượng, không thêm kết quả giả.

Bảng nghiệm thu sau dùng query `hợp đồng lao động`, domain `labor` cho các số lượng; các tỷ lệ kiểm tra tính trên toàn bộ lượt integration:

| Metric | Expected | Actual | Status |
|---|---|---|---|
| Dense retrieval | Tối đa 20 | 20 | PASS |
| BM25 retrieval | Tối đa 20 | 20 | PASS |
| Final results | Tối đa 15 | 15 | PASS |
| Duplicate chunk_id | 0 trong mỗi final list | 0 qua 7 trường hợp | PASS |
| Metadata preservation | 100% | 299/299 rows truy xuất/fusion; 1.815/1.815 payload nguồn | PASS |
| Domain consistency | 100% | 203/203 rows có domain filter | PASS |
| RRF formula | k=60, rank từ 1 | 90/90 final scores kiểm tra độc lập + unit tests | PASS |

Domain không tồn tại có 0 rows, được kiểm tra riêng cả hai nhánh cùng rỗng, không đưa vào mẫu số tỷ lệ.

## 6. Ví dụ top 15 thực tế

Query `hợp đồng lao động`, domain `labor`. Mỗi kết quả thực tế còn có toàn bộ metadata gốc; bảng chỉ rút gọn identifiers/ranks/scores để đọc. Dấu `—` nghĩa là không thuộc top 20 của nhánh đó.

| # | chunk_id | Dense rank | BM25 rank | RRF |
|---:|---|---:|---:|---:|
| 1 | labor_45_2019_qh14_art20 | 4 | 2 | 0.031754032 |
| 2 | labor_45_2019_qh14_art28 | 7 | 5 | 0.030309989 |
| 3 | labor_45_2019_qh14_art14 | 2 | 11 | 0.030213539 |
| 4 | labor_45_2019_qh14_art22 | 13 | 1 | 0.030092073 |
| 5 | labor_45_2019_qh14_art13 | 1 | 16 | 0.029551337 |
| 6 | labor_45_2019_qh14_art33 | 15 | 3 | 0.029206349 |
| 7 | labor_45_2019_qh14_art23 | 14 | 15 | 0.026846847 |
| 8 | labor_45_2019_qh14_art21 | 3 | — | 0.015873016 |
| 9 | labor_45_2019_qh14_art49 | — | 4 | 0.015625000 |
| 10 | labor_12_2022_n_cp_art9_part1 | 5 | — | 0.015384615 |
| 11 | labor_12_2022_n_cp_art9_part2 | 6 | — | 0.015151515 |
| 12 | labor_145_2020_n_cp_art11 | — | 6 | 0.015151515 |
| 13 | labor_45_2019_qh14_art27 | — | 7 | 0.014925373 |
| 14 | labor_145_2020_n_cp_art10 | — | 8 | 0.014705882 |
| 15 | labor_45_2019_qh14_art18 | 8 | — | 0.014705882 |

CLI chạy bằng process riêng trả **đúng cùng 15 kết quả, metadata/ranks/scores giống API integration**. Thời gian CLI khoảng **11,235 giây**, gồm Python/import/model startup và bước đọc đối soát Qdrant sau chạy; không dùng số này làm latency truy vấn production.

## 7. Kiểm thử và môi trường

Môi trường tạm `/tmp/legal_task64_venv`: Python 3.11.15; Torch 2.4.1; sentence-transformers 3.1.1; Transformers 4.45.2; NumPy 1.26.4; qdrant-client 1.9.2; rank-bm25 0.2.2; PyVi 0.1.1; HTTPX 0.27.2; pytest 8.4.2. Các dependency cần dùng đã có trong requirements nên không sửa dependency khai báo. BGE-M3 chạy CPU/float32, đúng revision Task 6.2.

```bash
RUN_HYBRID_INTEGRATION=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  /tmp/legal_task64_venv/bin/python -m pytest \
  tests/test_hybrid_search.py tests/test_bm25_search.py \
  tests/test_qdrant_vector_manager.py tests/test_import_data.py -q
```

**226 PASS, 2 SKIPPED trong 54,57 giây**:

- 54 unit tests Hybrid/RRF: công thức, rank từ 1, hai nhánh/nhánh đơn, merge bằng ID, duplicate policy, metadata conflict/unknown chunk/type mismatch, top 15/ties/empty, domain trước top-k, Qdrant filter/query-only encode, model revision/pooling guard, vector lỗi, branch failure/log privacy, stale source và API delegation.
- 1 integration test thật chạy 7 trường hợp trong bảng, gọi API `hybrid_search`, so sánh với kết quả hai nhánh độc lập và công thức RRF, đối chiếu source metadata/domain, snapshot trước/sau và chặn BM25 build/corpus retokenize.
- 77 regression tests BM25 Task 6.3 PASS, gồm bảy query trên corpus thật.
- 94 regression tests Task 6.1–6.2 PASS.
- Hai test live cũ theo `RUN_QDRANT_INTEGRATION`/`RUN_QDRANT_IMPORT_INTEGRATION` không bật; chúng đi qua API ensure/import ngoài phạm vi task. Không ghi chúng là PASS. Integration chỉ đọc của Task 6.4 đã chạy thật.

Đã quan sát transport HTTP thật, không mock server hoặc vector query: **15 GET collection**, **14 POST search**, **15 POST scroll**, **1 POST count** trong vùng theo dõi integration. Chỉ cho phép GET và các POST đọc/search kể trên; không có PUT/PATCH/DELETE/upsert.

Đọc toàn bộ **1.815 ID/payload/vector** trước và sau: schema/count, fingerprint từng point giữ nguyên; payload khớp toàn bộ metadata nguồn, vectors 1024 chiều/finite. Sau CLI lại đối chiếu toàn bộ và vẫn khớp snapshot trước integration. Hash nguồn và artifact BM25 giữ nguyên:

- Corpus: `20fc818b1515e7eec5c421304dca1180864371a159a134e5f620f3c2bad4a811`.
- BM25 artifact: `bcbef22ce1cc61e6a45c67821d891e6f48cf133832b3919ecba78fd67bdbb842`.

## 8. Lỗi phát hiện và xử lý tối thiểu

1. Settings/.env hiện chọn collection cũ `vietnamese_legal_chunks`, trả 404; Task 6.2 đã import vào `legal_scoped_collection`. Adapter lấy lại hằng `COLLECTION` của importer thay vì sửa `.env`, Settings hoặc server. Collection thật hiện hữu được xác minh trước khi triển khai.
2. Cache BGE-M3 ban đầu chỉ có tokenizer, thiếu config/trọng số. Integration đầu báo `RetrievalError` thay vì trả BM25-only như hybrid thành công. Đã tải bổ sung đúng revision vào Hugging Face cache, gồm file trọng số 2.271.145.830 bytes; không encode lại corpus hoặc thay model. Integration sau chạy offline thành công.
3. Cache thiếu `modules.json` có nguy cơ thư viện dựng mean-pooling fallback. Thêm guard CLS pooling theo [cấu hình BGE-M3 đúng revision](https://huggingface.co/BAAI/bge-m3/raw/5617a9f61b028005a4858fdac845db406aefb181/1_Pooling/config.json), không chấp nhận fallback sai embedding contract. Không sửa loader/importer Task 6.2.
4. So sánh dict Python coi `true == 1`; fusion so sánh JSON canonical để phát hiện khác kiểu metadata, có test riêng. Không tự sửa bất kỳ metadata nguồn nào.

## 9. File thay đổi và bảo toàn

- Sửa `backend/src/search.py`: domain filter tương thích API cũ, Dense query adapter, RRF, Hybrid result/engine/API, logging/error handling và CLI `hybrid`.
- Tạo `tests/test_hybrid_search.py`, báo cáo này và `docs/hybrid_search_rrf_verification.json`.
- Cập nhật riêng Task 6.4 trong `TODO.md`.

Đối chiếu snapshot **708 file** trước task: chỉ `backend/src/search.py` và `TODO.md` thay đổi trong các file cũ; **706 file còn lại giữ nguyên**, không file cũ bị mất. Tokenizer/preprocessing, reader và state validation BM25 giữ nguyên AST; build/save/load artifact không đổi. Không sửa `import_data.py`, `vectorize.py`, Settings, `.env`, requirements, `.gitignore`, chunks, SFT/benchmark hoặc báo cáo Task 6.1–6.3. Đã kiểm tra Git diff/whitespace. Không triển khai reranker Task 6.5.

## 10. Giới hạn và bước tiếp theo

- RRF hợp nhất ranks, không xác nhận tính đúng pháp lý, hiệu lực văn bản hoặc hiểu đầy đủ phủ định. Metadata gốc được giữ nguyên, không tự áp thêm policy về hiệu lực/current-law.
- Dense chỉ lọc domain, không áp thêm hard filter Điều/Khoản. Vì vậy query `Điều 115` vẫn có thể nhận dense-only chunks ở Điều khác; lượt thật có `housing_91_2015_qh13_art185`. RRF thuần không bảo đảm mọi kết quả khớp số điều; query thiếu số hiệu còn có thể tương ứng nhiều luật. Không thay tokenizer/citation policy Task 6.3 để che giới hạn này.
- Hai nhánh lấy tối đa 20 nên ứng viên ngoài hai danh sách không tham gia fusion. Exact vector search phù hợp corpus 1.815 points hiện tại; latency/scaling lớn hơn chưa được benchmark.
- Chưa đo Recall@k/nDCG trên benchmark gán nhãn; không kết luận hybrid đã cải thiện chất lượng chỉ từ số kết quả. Bước tiếp theo là đánh giá benchmark và triển khai reranker ở Task 6.5 theo scope riêng.
- Khi nguồn/index hoặc dữ liệu Qdrant lệch nhau, hệ thống dừng thay vì bỏ qua xung đột. Cần đồng bộ bằng workflow dữ liệu tương ứng ngoài Task 6.4; task này không tự rebuild/reimport. Process backend cache engine/model, cần restart sau cập nhật corpus/index hợp lệ.

**Nghiệm thu:** đã kiểm chứng cả hai nhánh thật, công thức/rank/merge, nhánh đơn/duplicate/empty/failure, domain nhất quán, metadata nguồn đầy đủ, API/CLI, regression và bảo toàn dữ liệu. Trọng số model được lưu ngoài repository trong cache; BM25 index cũ giữ nguyên.
