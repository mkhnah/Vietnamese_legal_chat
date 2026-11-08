# Task 6.3 — BM25 lexical search tiếng Việt

**Trạng thái: DONE — nghiệm thu ngày 08/11/2026.** Đã build index thật trên toàn bộ **1.815 chunks**, kiểm tra bảy truy vấn bắt buộc bằng nội dung/metadata nguồn và chạy regression Task 6.1–6.2. Nhánh lexical không kết nối Qdrant hay chạy embedding.

## 1. Khảo sát và phạm vi thay đổi

- Nguồn thực tế: `data_pipeline/data/03_chunks/legal_chunks.jsonl`; nội dung nằm trong **`chunk_text`**, không phải `text`.
- Đã đọc `backend/import_data.py`, `backend/src/config.py`, `backend/src/vectorize.py`, `backend/src/splitter.py`, requirements và các tests Task 6.1–6.2. Repository chưa có `SearchResult` hoặc BM25 engine trước task này.
- `rank-bm25` và `pyvi` đã được khai báo trong `backend/requirements.txt`; không bổ sung dependency. Dùng đường dẫn từ repository root giống importer, không thêm hệ thống Settings/kết nối Qdrant thứ hai.
- Tạo `backend/src/search.py`, `tests/test_bm25_search.py`, báo cáo này và `docs/bm25_search_verification.json`. Cập nhật `.gitignore` cho artifact và phần Task 6.3 trong `TODO.md`.
- Artifact đã tạo ở `backend/data/bm25_index.json.gz`, được Git bỏ qua; đây là JSON nén có checksum, thay cho gợi ý pickle.

## 2. Corpus và bảo toàn metadata

| Tiêu chí | Kết quả |
|---|---:|
| Tổng dòng/chunks nguồn | 1.815 |
| Chunks hợp lệ được index | 1.815 |
| Dòng không hợp lệ | 0 |
| `chunk_id` trùng | 0 |
| Ánh xạ document → chunk đối chiếu toàn bộ | 1.815/1.815 khớp |
| Token sau xử lý | 635.399 |
| Vocabulary | 8.401 |

SHA-256 nguồn: `20fc818b1515e7eec5c421304dca1180864371a159a134e5f620f3c2bad4a811`.

Reader kiểm tra UTF-8, từng dòng JSONL, duplicate JSON key, JSON non-finite, trường bắt buộc, kiểu dữ liệu, nội dung rỗng, cấu trúc danh sách clause/point và ID trùng. Nếu có lỗi, build thất bại kèm số dòng; không âm thầm bỏ một phần dữ liệu để tạo index thiếu. Chỉ tách dòng theo LF, giữ nguyên ký tự U+2028 bên trong nội dung JSON.

Mỗi document lưu **toàn bộ row nguồn**, bao gồm hierarchy, spans, provenance, verification, status và temporal metadata. Giữ nguyên 52 `article_number` dạng nhãn phụ lục; không ép thành số. Kết quả trả về có bản sao metadata, nên sửa kết quả không làm thay đổi corpus trong engine. Đã đối chiếu toàn bộ metadata với nguồn sau khi load artifact.

## 3. Tokenizer và cách truy xuất

Sử dụng `pyvi.ViTokenizer.tokenize`, tokenizer version **`legal-pyvi-1`**:

1. NFC, casefold, chuẩn hóa khoảng trắng và dấu gạch trong số hiệu; giữ dấu tiếng Việt. Không xóa stopwords hoặc các từ phủ định `không`, `chưa`, `trừ`.
2. Bảo vệ số hiệu trước khi gọi PyVi: giữ token đầy đủ như `45/2019/qh14`, `145/2020/nđ-cp`, `91/2015/qh13`, cả số hiệu không có năm như `2699/qđ-bct`; giữ thêm các thành phần số/năm/cơ quan một lần cho mỗi lần xuất hiện.
3. Dùng một luồng PyVi; token ghép đi kèm từng âm tiết đúng một lần theo vị trí. Ví dụ `học_phí`, `học`, `phí`, `đại_học`, `đại`, `học`: hai `học` là hai lần xuất hiện thực trong câu, không phải tokenize hai bản toàn văn. Số tiền như `1.000.000` được giữ lại.
4. Thêm feature cấu trúc dạng `điều:115`, `khoản:2`, `điểm:a`, `khoản:2@điều:20`. Mỗi feature có tối đa một lần trong một document; metadata chỉ bổ sung anchor còn thiếu. Quan hệ khoản → điều lấy từ metadata của chính chunk hoặc cụm trích dẫn tường minh. **Không tạo quan hệ điểm → khoản bằng tích chéo** `point_ids` và `clause_ids`.
5. Query dùng cùng tokenizer, loại token query lặp để tránh tăng trọng số do lặp từ. TF trong document vẫn giữ số lần xuất hiện thực.

Candidate phải có giao token với query. Khi query chứa số hiệu hoặc anchor cấu trúc, candidate phải khớp anchor chính xác; OR trong cùng loại anchor, AND giữa các loại. Vì vậy `Điều 20` không khớp `Điều 200` hoặc số `20` đứng riêng.

**Query chỉ gồm căn cứ** như `Điều 115`, `Khoản 2 Điều 20`, `45/2019/QH14` còn được lọc theo metadata của chính điều/văn bản. Query có nội dung tự nhiên vẫn có thể tìm chunk trích dẫn điều đó. Các bước này lọc candidate, không cộng điểm hoặc rerank. Tất cả candidate còn lại được xếp theo **điểm BM25Okapi gốc**, giảm dần; bằng điểm thì `chunk_id` tăng dần. Điểm NaN/Inf bị loại. Với corpus rất nhỏ, điểm BM25 có thể bằng 0 hoặc âm; vẫn giữ lexical match hợp lệ và không thêm document không khớp chỉ vì có điểm 0.

API công khai:

```python
from backend.src.search import SearchResult, bm25_search

results: list[SearchResult] = bm25_search("Khoản 2 Điều 20", top_k=15)
```

`SearchResult` gồm `chunk_id`, `chunk_text`, `score`, toàn bộ `metadata`, `source="bm25"`; có alias đọc `text` và `to_dict()`. Đây là contract duy nhất được thêm vì trước đó chưa có schema kết quả tìm kiếm. Query rỗng hoặc `top_k <= 0` trả `[]` mà không cần load index. Task 6.4 có thể dùng cùng contract; chưa triển khai Hybrid Search hay Reranker.

## 4. Artifact, serialization và phát hiện index cũ

BM25: **`BM25Okapi(k1=1.5, b=0.75, epsilon=0.25)`**.

Artifact chứa schema version, SHA-256 nguồn, thời điểm UTC, params, tokenizer version, PyVi version và hash tokenizer/CRF/lexicon, rank-bm25 version, toàn bộ documents, tokenized corpus, TF/IDF và trạng thái BM25 đầy đủ. Payload có SHA-256 riêng; gzip có kiểm tra toàn vẹn.

Load kiểm tra checksum/schema, compatibility, fingerprint nguồn, ánh xạ metadata, chiều dài corpus, kiểu số đếm, TF và IDF. Sau đó khôi phục `BM25Okapi` từ trạng thái; **không gọi lại tokenizer cho corpus hoặc constructor BM25 để fit lại**. Tests khóa hai đường này và xác nhận kết quả trước/sau load giống nhau.

Nguồn được kiểm tra hash khi build xong, trước save, khi load và mỗi search có nội dung. Nguồn thay đổi hoặc index thiếu/hỏng sẽ báo lỗi yêu cầu rebuild, không sử dụng index cũ hoặc âm thầm rebuild. Khi cập nhật nguồn: build lại rồi khởi động lại process backend đang cache engine mặc định.

Save dùng file tạm cùng thư mục, `flush`, `fsync`, `os.replace`; lỗi trước replace giữ nguyên artifact cũ và dọn file tạm. Từ chối đường dẫn output trùng file corpus nguồn.

| Số đo trên máy hiện tại | Kết quả |
|---|---:|
| Kích thước artifact | 1.899.119 bytes, khoảng 1,81 MiB |
| Build/tokenize/BM25 | 2,948 giây |
| Serialize/save | 1,139 giây |
| Build + save | 4,086 giây |
| Load và validate | 0,673 giây |
| Search trên engine đã load, bảy query | khoảng 7,4–10,9 ms/query |

Số đo trong cùng process sau khi đã import thư viện, có OS cache; không bao gồm khởi động Python/import PyVi và không phải cam kết latency production. SHA-256 artifact cùng số đo đầy đủ nằm trong `bm25_search_verification.json`.

## 5. Kết quả bảy query trên corpus thật

Chạy `top_k=15`; so sánh kết quả build trực tiếp, load artifact và API `bm25_search`: **giống nhau**, metadata/text của từng kết quả khớp nguồn.

| Query | Số trả về | Top 1 thực tế | Score |
|---|---:|---|---:|
| `Điều 115` | 6 | `housing_91_2015_qh13_art115` — Quyền tài sản, 91/2015/QH13 | 19,639664 |
| `Điều 20` | 12 | `education_43_2019_qh14_art20` — Không truyền bá tôn giáo trong cơ sở giáo dục | 15,066702 |
| `học phí đại học` | 15 | `education_81_2021_n_cp_art11_part6` — Học phí đối với giáo dục đại học | 20,521268 |
| `tiền đặt cọc` | 15 | `housing_91_2015_qh13_art328` — Đặt cọc, 91/2015/QH13 | 5,305215 |
| `hợp đồng lao động` | 15 | `labor_45_2019_qh14_art22` — Phụ lục hợp đồng lao động | 13,267682 |
| `45/2019/QH14` | 15 | `labor_45_2019_qh14_art110` — Nghỉ chuyển ca; toàn bộ top 15 thuộc đúng số hiệu | 10,556181 |
| `Khoản 2 Điều 20` | 8 | `housing_91_2015_qh13_art20` — Người thành niên; toàn bộ kết quả có article 20, clause 2 | 26,159037 |

`Điều 115` có 6 chunks thuộc 5 văn bản, bao gồm Điều 115 Bộ luật Lao động về nghỉ việc riêng. `Điều 20` có 12 chunks thuộc 9 văn bản. `Khoản 2 Điều 20` có 8 chunks thuộc 8 văn bản. Không có số hiệu trong query thì không thể suy ra người dùng muốn văn bản nào; engine trả kèm số hiệu và metadata để phân biệt. Các chunk nối tiếp có thể chỉ có `ĐIỀU` viết hoa trong header nguồn, vẫn là đúng căn cứ.

Tests kiểm tra article, clause, số hiệu, domain, nội dung và metadata nguồn; query đặt cọc phải tìm được Điều 328, query học phí phải có nội dung học phí/đại học trong lĩnh vực giáo dục. Danh sách đầy đủ thứ hạng, scores, identifiers và hash text/metadata của các kết quả được lưu trong `bm25_search_verification.json`.

## 6. Kiểm thử và bảo toàn Task 6.1–6.2

Môi trường kiểm chứng tách biệt: Python **3.11.15**, rank-bm25 **0.2.2**, PyVi **0.1.1**, NumPy **1.26.4**, pytest **8.4.2**, qdrant-client **1.9.2**, HTTPX **0.27.2**. Interpreter dùng thực tế: `/tmp/legal_task63_venv/bin/python`. Đây là môi trường tạm; CLI có thể chạy bằng interpreter khác đã cài requirements của backend.

```bash
/tmp/legal_task63_venv/bin/python -m pytest tests/test_bm25_search.py tests/test_qdrant_vector_manager.py tests/test_import_data.py -q
```

**171 PASS, 2 SKIPPED**, 3,72 giây:

- **77 tests BM25 PASS**, gồm bảy query với corpus thật. Bao phủ tokenizer/negation, compounds/TF, số hiệu, numeric boundaries, Điều/Khoản/Điểm, JSONL lỗi/rỗng/thiếu trường/ID trùng, metadata phụ lục, BM25/ranking/score/ties, top-k, query rỗng, NaN/Inf scores, metadata không bị sửa, lưu/load không retokenize/refit, params tùy chọn, fingerprint thay đổi cả sau load, index thiếu/hỏng/không tương thích và atomic failure.
- **94 regression tests Task 6.1–6.2 PASS**.
- Hai tests live Qdrant theo cờ `RUN_QDRANT_INTEGRATION` và `RUN_QDRANT_IMPORT_INTEGRATION` không bật. Không báo chúng là integration PASS; Task 6.3 không gọi Qdrant hay encode lại dữ liệu.

Đối chiếu SHA-256 với snapshot **703 file** trước task: chỉ `.gitignore` và phần Task 6.3 của `TODO.md` thay đổi; **701 file cũ còn lại giữ nguyên**, không file cũ nào bị mất. Bao gồm code/config/report của Task 6.1–6.2, nguồn chunks, `.env`, benchmark và dữ liệu SFT. Không thay đổi collection/index/point Qdrant. Kiểm tra Git diff và whitespace hoàn tất.

## 7. Chạy lại

Từ repository root, dùng Python đã cài `backend/requirements.txt`:

```bash
python -m backend.src.search build
python -m backend.src.search query 'Khoản 2 Điều 20' --top-k 5
python -m backend.src.search query 'Điều 115 45/2019/QH14' --top-k 5
```

Build hỗ trợ `--source`, `--index`, `--k1`, `--b`, `--epsilon`, `--no-progress`. Query hỗ trợ `--source`, `--index`, `--top-k`. API dùng artifact mặc định; class `BM25SearchEngine` hỗ trợ load đường dẫn riêng. Artifact sinh tự động không commit; khi clone repository cần có corpus thật và build lại.

## 8. Giới hạn và nghiệm thu

- Đây là lexical retrieval, không phải đánh giá ngữ nghĩa hoặc kết luận pháp lý. Giữ từ phủ định không đồng nghĩa hiểu quan hệ phủ định.
- Không áp dụng lọc hiệu lực/current-law mới; giữ nguyên metadata nguồn. BM25 không tự xác nhận hiệu lực pháp luật tại thời điểm hỏi.
- Với query tự nhiên, BM25 có thể khớp một phần từ. Ví dụ `tiền đặt cọc` có Điều 328 ở top 1 nhưng các vị trí sau có cả quy định chung về tiền; chưa có reranker hoặc đánh giá Recall@k trên benchmark gán nhãn.
- Các mảng `clause_ids`/`point_ids` không đủ chứng minh mọi quan hệ điểm → khoản trong chunk có nhiều khoản. Engine không tự tạo quan hệ này; cần schema chi tiết hơn nếu muốn lọc chắc chắn một điểm thuộc một khoản cụ thể.
- Thuật toán phụ thuộc vào phân đoạn PyVi và metadata nguồn; số điều đơn lẻ vẫn có thể tương ứng nhiều văn bản. Giới hạn đọc artifact đã giải nén là 256 MiB cho corpus hiện tại.
- Hoàn thành đủ tiêu chí Task 6.3: toàn bộ corpus, tokenizer pháp lý, API, serialization/load, fingerprint, tests và bảo toàn Task 6.1–6.2. **Chưa triển khai Task 6.4/6.5.**

Tham chiếu thư viện: [rank-bm25](https://github.com/dorianbrown/rank_bm25), [PyVi](https://github.com/trungtv/pyvi). Hành vi cụ thể được kiểm chứng bằng phiên bản đã cài và tests trong repository.
