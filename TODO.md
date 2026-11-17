> Cập nhật khắc phục nguồn 26/10/2026: 15 bản gốc, 1.525 Điều + 20 khối phụ lục, 1815 chunk; 150 benchmark và 2.500 SFT đã tái sinh. Đối chiếu nguồn kỹ thuật đã thực hiện; chuyên gia/hiệu lực hiện hành còn chờ. Số liệu trước đây được thay thế bởi [báo cáo khắc phục](docs/legal_dataset_remediation_report.md).

# 📋 BẢNG CHECKLIST CHI TIẾT & CHUYÊN SÂU TỪNG THÀNH PHẦN (TODO DEEP-DIVE)
## ĐỀ TÀI NCKH: TRỢ LÝ ẢO TƯ VẤN PHÁP LUẬT VIỆT NAM (LEGAL CHATBOT)
> **Kiến trúc**: *Structure-Aware Hybrid RAG (Dense BGE-M3 + Lexical BM25 + RRF + Cross-Encoder Reranker) kết hợp Small Language Model Fine-tuned (Unsloth QLoRA 3B)*.
> **Phạm vi**: 3 Lĩnh vực hẹp (👔 Luật Lao động | 🎓 Luật Giáo dục ĐH | 🏠 Quyền lợi Người Thuê Trọ).

---

# 🏗️ PHÂN TÍCH KIẾN TRÚC & VAI TRÒ CHI TIẾT CỦA TỪNG THƯ MỤC

```text
legal_chatbot_nckh/
├── 📁 data_pipeline/               # Pipeline xử lý văn bản luật từ thô -> sạch -> chunks
│   ├── data/
│   │   ├── 01_raw/                 # Dữ liệu luật thô phân theo 3 domains (.docx, .html, .txt)
│   │   ├── 02_cleaned/             # JSONL bóc tách phân cấp (Phần -> Chương -> Điều -> Khoản)
│   │   └── 03_chunks/              # Chunks hoàn chỉnh kèm Context Header (legal_chunks.jsonl)
│   └── utils/
│       ├── collect_scoped_laws.py  # Thu thập, giải mã UTF-8, chuẩn hóa văn bản luật
│       ├── clean_and_parse_laws.py # Regex Engine phân tích cú pháp cấu trúc luật
│       └── structure_aware_chunker.py # Thuật toán chia chunk bảo toàn ngữ cảnh & header injection
│
├── 📁 database/                    # Hạ tầng lưu trữ CSDL quan hệ, Cache & Vector DB
│   ├── docker-compose.yml          # Điều phối 3 services: Qdrant (Vector), Postgres, Redis
│   └── init.sql                    # DDL tạo bảng chat_history, user_feedback, evaluation_logs
│
├── 📁 backend/                     # Trọng tâm xử lý logic nghiệp vụ, RAG Engine & REST API
│   ├── src/
│   │   ├── app.py                  # FastAPI server: Định tuyến /chat, /search, /health, /feedback
│   │   ├── agent.py                # ReAct Agent (Thought -> Action -> Observation)
│   │   ├── brain.py                # LLM Controller (kết nối vLLM SFT SLM / OpenAI fallback)
│   │   ├── vectorize.py            # Quản lý Qdrant Vector Collection, Payload Indexing
│   │   ├── search.py               # Hybrid Search: Vector (Dense) + BM25 (Lexical) + RRF
│   │   ├── rerank.py               # Cross-Encoder Reranker (BAAI/bge-reranker-large)
│   │   ├── splitter.py             # Logic tách văn bản và xử lý ngữ cảnh
│   │   ├── query_rewriter.py       # Phân loại Domain & chuyển hóa từ đời thường sang thuật ngữ luật
│   │   ├── legal_tools.py          # Tool tìm kiếm luật & Tool tra cứu hiệu lực văn bản
│   │   ├── models.py               # Pydantic Schemas (Request/Response validation)
│   │   └── utils.py                # Helper functions: logging, time tracker, token counter
│   ├── import_data.py / .sh        # Batch script tính toán Embeddings & nạp dữ liệu vào Qdrant
│   ├── docker-compose.yml          # Container hóa Backend API & Celery Worker
│   └── requirements.txt            # Dependencies: fastapi, uvicorn, qdrant-client, rank-bm25, pyvi...
│
├── 📁 llm_finetuning_serving/      # Module huấn luyện mô hình ngôn ngữ chuyên sâu văn phong tư vấn luật
│   ├── data_processing/
│   │   ├── create_sft_dataset.py   # Script sinh tập Q&A 3 phần (Kết luận -> Căn cứ -> Lời khuyên)
│   │   ├── sft_train.jsonl         # Tập huấn luyện (~2.500 mẫu)
│   │   └── sft_val.jsonl           # Tập kiểm thử (~300 mẫu)
│   ├── finetune/
│   │   └── train_llama.py          # Script Unsloth QLoRA 4-bit fine-tune Llama-3.2-3B / Qwen2.5-3B
│   ├── serving/
│   │   └── serve_model.py          # OpenAI-compatible API serving (vLLM / Ollama / FastAPI)
│   └── requirements.txt            # Dependencies: unsloth, torch, transformers, trl, peft
│
├── 📁 frontend/                    # Giao diện người dùng trực quan & trải nghiệm tra cứu
│   ├── chat_interface.py          # Streamlit App: Giao diện Chat, Lọc domain, Accordion xem trích dẫn
│   ├── config.toml                 # Cấu hình giao diện Streamlit (theme, fonts, layout)
│   ├── docker-compose.yml          # Container hóa frontend
│   └── requirements.txt            # Dependencies: streamlit, httpx, pandas
│
├── 📁 tests/                       # Bộ kiểm thử thực nghiệm khoa học, Benchmark & Metrics
│   ├── benchmarks/
│   │   └── benchmark_150_questions.json # 150 câu hỏi test gán nhãn Ground-Truth chuẩn xác
│   ├── test_retrieval_metrics.py   # Đo lường Hit@k, MRR@k, NDCG@k (Vector vs BM25 vs Hybrid vs Reranker)
│   ├── test_ragas_evaluation.py    # Đánh giá RAGAS (Faithfulness, Answer Relevance, Context Recall/Precision)
│   └── run_ablation_study.py       # Thực nghiệm Ablation Study so sánh 4 cấu hình mô hình (M1 -> M4)
│
└── 📁 docs/                        # Báo cáo học thuật & số liệu nghiên cứu
    ├── research_paper_draft.md     # Bản thảo báo cáo khoa học 6 chương chuẩn NCKH
    └── evaluation_results_summary.md # Biểu đồ, bảng số liệu thực nghiệm phục vụ bảo vệ đề tài
```

---

# 📝 CHI TIẾT 10 GIAI ĐOẠN (45 MICRO-TASKS CỤ THỂ HOÁ TỪNG BƯỚC)

---

## 🟢 GIAI ĐOẠN 1: KHỞI TẠO CẤU TRÚC DỰ ÁN & HẠ TẦNG CƠ SỞ DỮ LIỆU

### Task 1.1: Tạo toàn bộ cấu trúc cây thư mục chuẩn của dự án [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Khởi tạo thư mục gốc và toàn bộ các cây thư mục con như thiết kế kiến trúc.
* **Chi tiết kỹ thuật**:
  - Tạo các thư mục: `data_pipeline/data/{01_raw,02_cleaned,03_chunks}`, `data_pipeline/utils`, `database`, `backend/src`, `llm_finetuning_serving/{data_processing,finetune,serving}`, `frontend`, `tests/benchmarks`, `docs`.
  - Tạo sẵn file `__init__.py` trong các package Python.
* **Output**: Cây thư mục hoàn chỉnh, sẵn sàng nhận mã nguồn.
* **Tiêu chí hoàn thành**: Cây thư mục tồn tại đầy đủ, đã kiểm tra thành công.


### Task 1.2: Thiết lập file cấu hình môi trường `.env.template` và `.env` [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Quản lý biến môi trường tập trung, bảo mật API keys và cấu hình cổng mạng.
* **Chi tiết kỹ thuật**:
  - Khai báo: `QDRANT_HOST=localhost`, `QDRANT_PORT=6333`, `POSTGRES_HOST=localhost`, `POSTGRES_PORT=5432`, `POSTGRES_DB=legal_nckh_db`, `POSTGRES_USER=legal_admin`, `POSTGRES_PASSWORD=secure_legal_password`, `REDIS_URL=redis://localhost:6379/0`.
  - Khai báo model: `EMBEDDING_MODEL_NAME=BAAI/bge-m3`, `RERANKER_MODEL_NAME=BAAI/bge-reranker-large`, `LLM_API_BASE=http://localhost:8000/v1`, `LLM_MODEL_NAME=vietnamese-legal-slm-3b`.
* **Output**: File `.env.template` (đẩy lên git) và `.env` (local) tại root, `backend/`, `database/`, `llm_finetuning_serving/` và module cấu hình `backend/src/config.py`.
* **Tiêu chí hoàn thành**: Các module backend load được config qua `pydantic-settings` hoặc `python-dotenv`. (Đã hoàn thành)

### Task 1.3: Soạn thảo `requirements.txt` chuyên biệt cho từng phân hệ [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Tách biệt dependencies giữa các module để tránh xung đột thư viện (nhất là giữa Unsloth, PyTorch, FastAPI).
* **Chi tiết kỹ thuật**:
  - `backend/requirements.txt`: `fastapi`, `uvicorn`, `pydantic>=2.0`, `qdrant-client`, `rank-bm25`, `pyvi`, `sentence-transformers`, `torch`, `httpx`, `sqlalchemy`, `asyncpg`, `redis`.
  - `data_pipeline/requirements.txt`: `python-docx`, `beautifulsoup4`, `tqdm`, `pyvi`, `pydantic`.
  - `llm_finetuning_serving/requirements.txt`: `unsloth`, `torch`, `transformers`, `trl`, `peft`, `bitsandbytes`, `wandb`.
  - `frontend/requirements.txt`: `streamlit>=1.30.0`, `httpx`, `pandas`.
* **Output**: 4 file `requirements.txt` riêng biệt và `tests/requirements.txt`.
* **Tiêu chí hoàn thành**: Đã tạo đầy đủ và phân tách rõ ràng theo kiến trúc từng module. (Đã hoàn thành)

### Task 1.4: Cấu hình `database/docker-compose.yml` & `database/init.sql` [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Đóng gói và tự động hóa việc khởi chạy Qdrant, Postgres và Redis; xây dựng Schema CSDL phân tách 2 phân hệ chuyên biệt (Application vs Research/Evaluation).
* **Chi tiết kỹ thuật**:
  - `database/docker-compose.yml`:
    + `qdrant`: Image `qdrant/qdrant:v1.9.0`, ports `6333:6333` (REST), `6334:6334` (gRPC), volume `qdrant_storage:/qdrant/storage`.
    + `postgres`: Image `postgres:15-alpine`, ports `5432:5432`, volume `postgres_data:/var/lib/postgresql/data`, tự động mount `./init.sql:/docker-entrypoint-initdb.d/01_init.sql`.
    + `redis`: Image `redis:7-alpine`, ports `6379:6379`, volume `redis_data:/data`, command AOF persistent `redis-server --appendonly yes`.
    + Mạng nội bộ riêng `legal_network` và cơ chế `healthcheck` từng service.
  - `database/init.sql`: Thiết kế 6 bảng phân tách rõ 2 nhóm dữ liệu:
    + 🏛️ **NHÓM A: APPLICATION DATA (Vận hành ứng dụng)**:
      1. `documents`: Quản lý thực thể 15 văn bản luật gốc (`id`, `doc_code`, `title`, `domain`, `doc_type`, `issuer`, `issue_date`, `effective_date`, `status`, `total_articles`, `total_chunks`, `metadata`).
      2. `user_sessions`: Quản lý danh sách các phiên hội thoại (`id`, `title`, `domain`, `total_messages`, `created_at`).
      3. `chat_history`: Lịch sử từng lượt chat & Pipeline execution trace (`id`, `session_id`, `user_query`, `rewritten_query`, `bot_response`, `domain`, `retrieved_sources JSONB`, `pipeline_trace JSONB`, `latency_ms`).
      4. `user_feedback`: Thu thập phản hồi người dùng (`id`, `chat_id`, `session_id`, `rating`, `is_accurate`, `comment`).
    + 📊 **NHÓM B: RESEARCH & EVALUATION DATA (Số liệu thực nghiệm NCKH)**:
      5. `retrieval_logs`: Ghi vết chi tiết từng kỹ thuật tìm kiếm (Dense vs BM25 vs Hybrid RRF vs Reranker, breakdown latency từng bước để vẽ biểu đồ so sánh).
      6. `evaluation_logs`: Lưu kết quả chạy 150 câu hỏi Benchmark & RAGAS Metrics (`hit_at_k`, `mrr_at_k`, `ndcg_at_k`, `faithfulness`, `answer_relevance`, `context_recall`, `context_precision` phục vụ Ablation Study).
* **Output**: File `database/docker-compose.yml` và script SQL khởi tạo `database/init.sql` (6 bảng hoàn chỉnh).
* **Tiêu chí hoàn thành**: Cấu trúc CSDL chuẩn hóa, phân tách rõ ràng giữa Application và Research Data. (Đã hoàn thành)

### Task 1.5: Khởi chạy và kiểm tra Health Check cơ sở dữ liệu [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Xác thực 3 service cơ sở dữ liệu hoạt động ổn định, nạp đúng schema và đảm bảo tính lưu trữ bền vững (Persistence).
* **Chi tiết kỹ thuật & Quy trình 3 bước kiểm thử chuẩn**:
  - **Bước 1: Khởi chạy và kiểm tra Containers**: Chạy `docker compose up -d` trong `database/`, kiểm tra lệnh `docker compose ps` (3 containers `legal_qdrant`, `legal_postgres`, `legal_redis` đều ở trạng thái `healthy / Up`). (Đã pass ✅)
  - **Bước 2: Kiểm tra Schema 6 Bảng CSDL**: Truy vấn PostgreSQL xác thực tồn tại đủ 6 bảng (`documents`, `user_sessions`, `chat_history`, `user_feedback`, `retrieval_logs`, `evaluation_logs`). (Đã pass ✅)
  - **Bước 3: Kiểm tra Data Persistence**: Chèn dữ liệu thử nghiệm vào `documents` và `chat_history`, thực hiện `docker compose down` rồi `docker compose up -d` để xác thực dữ liệu không bị mất sau khi restart. (Đã pass ✅)
* **Output**: Script kiểm tra tự động `tests/test_database_health.py` và kết quả log kiểm thử 3 bước đạt 100%.
* **Tiêu chí hoàn thành**: 100% tiêu chí kiểm thử đạt trạng thái Healthy/Pass. Hoàn thành toàn bộ Giai đoạn 1. (Đã hoàn thành)

---

## 🟢 GIAI ĐOẠN 2: THU THẬP & THẨM ĐỊNH VĂN BẢN PHÁP LUẬT NGUYÊN BẢN (15 VĂN BẢN CỐT LÕI - CHUẨN NCKH)

### Task 2.1: Lập bảng thông tin Metadata chuẩn hóa của 15 văn bản luật [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Xác định chính xác mã số, cơ quan ban hành, ngày ban hành, ngày hiệu lực thực tế (đã thẩm định nguồn), tình trạng hiệu lực, liên kết sửa đổi/thay thế và phân loại theo 3 domain chuẩn hóa tiếng Anh (`labor`, `education`, `housing`).
* **Chi tiết kỹ thuật**:
  - Tách bạch rõ ràng từng số hiệu văn bản thành các đối tượng độc lập (tổng cộng **15 văn bản độc lập**, không gộp số hiệu).
  - Chuẩn hóa 12 trường metadata khoa học bắt buộc: `id`, `document_number`, `title`, `document_type`, `issuing_authority`, `issue_date`, `effective_date`, `status` (`active` / `replaced` / `amended_reference`), `domain`, `description`, `source_url` (Cổng TTĐT Chính phủ `chinhphu.vn` / CSDL Quốc gia `vbpl.vn`), `last_verified_at` (`2026-10-08`).
  - Thiết lập cơ chế theo dõi hiệu lực và quan hệ sửa đổi/thay thế (`supersedes`, `amended_by`, `replaces_id`, `amended_by_id`):
    + `38/2022/NĐ-CP` (Lương tối thiểu cũ, hết hiệu lực) ➔ `74/2024/NĐ-CP` (Lương tối thiểu mới từ 01/07/2024, kèm Phụ lục phân vùng địa bàn).
    + `81/2021/NĐ-CP` (Học phí gốc) ➔ `97/2023/NĐ-CP` (Sửa đổi, bổ sung quy định học phí từ 31/12/2023).
    + `27/2023/QH15` (Luật Nhà ở 2023 - có hiệu lực sớm từ 01/08/2024 theo Luật số 43/2024/QH15).
    + `2699/QĐ-BCT` (Biểu giá điện lịch sử từ 11/10/2024) thay thế `2941/QĐ-BCT`.
  - Phân bổ 15 văn bản theo 3 Domain Slugs chuẩn hóa:
    + **Lao động & Việc làm (`labor` - 5 văn bản)**: `45/2019/QH14` (BLLĐ 2019), `145/2020/NĐ-CP` (HD thi hành BLLĐ), `12/2022/NĐ-CP` (Xử phạt vi phạm HC), `74/2024/NĐ-CP` (Lương tối thiểu vùng hiện hành), `38/2022/NĐ-CP` (Lương tối thiểu vùng cũ - lưu trữ đối soát).
    + **Giáo dục & Sinh viên (`education` - 6 văn bản)**: `43/2019/QH14` (Luật Giáo dục 2019), `34/2018/QH14` (Luật GD Đại học sửa đổi), `08/2021/TT-BGDĐT` (Quy chế đào tạo ĐH), `10/2016/TT-BGDĐT` (Quy chế công tác HSSV & kỷ luật), `81/2021/NĐ-CP` (Quy định cơ chế học phí gốc), `97/2023/NĐ-CP` (Nghị định sửa đổi Nghị định 81 về học phí).
    + **Quyền lợi Người thuê trọ (`housing` - 4 văn bản)**: `91/2015/QH13` (BLDS 2015 - Hợp đồng thuê tài sản & Đặt cọc Đ328), `27/2023/QH15` (Luật Nhà ở 2023 - hiệu lực từ 01/08/2024), `25/2018/TT-BCT` (Thông tư quy định giá bán điện thuê trọ), `2699/QĐ-BCT` (Quyết định biểu giá điện lịch sử 11/10/2024).
* **Output**:
  - File metadata chuẩn: `data_pipeline/data/law_metadata.json`.
  - Tài liệu danh mục tra cứu: `docs/law_metadata_catalog.md`.
  - Script kiểm thử tự động: `tests/test_law_metadata.py` (15/15 văn bản đạt 100% schema và ngày hiệu lực).
* **Tiêu chí hoàn thành**: 15/15 văn bản chuẩn hóa đầy đủ 12 trường metadata, kiểm thử schema đạt 100%. (Đã hoàn thành)

### Task 2.2: Tải và thẩm định toàn văn văn bản gốc từ nguồn chính thống [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Thu thập văn bản quy phạm pháp luật nguyên bản từ các cơ sở dữ liệu pháp luật chính thống (`vbpl.vn`, `chinhphu.vn`), thẩm định 9 yếu tố cấu trúc giải phẫu và đảm bảo không lấy bài viết tóm tắt/diễn giải trên mạng.
* **Chi tiết kỹ thuật & Tiêu chuẩn thẩm định**:
  - **Nguồn dữ liệu**: Tuyệt đối sử dụng văn bản gốc có chữ ký/số hiệu từ `chinhphu.vn` và `vbpl.vn`.
  - **Thẩm định 9 yếu tố giải phẫu văn bản quy phạm pháp luật (Statutory Anatomy Verification)**:
    1. ☑ Tên văn bản (Title)
    2. ☑ Số hiệu văn bản (Document Number)
    3. ☑ Phần mở đầu / Căn cứ ban hành (Preamble)
    4. ☑ Phần / Chương (Parts / Chapters)
    5. ☑ Mục (Sections)
    6. ☑ Điều (Articles)
    7. ☑ Khoản (Clauses)
    8. ☑ Điểm (Points)
    9. ☑ Điều khoản thi hành & Phụ lục đính kèm (Enforcement Articles & Appendices - tuyệt đối không cắt xén).
  - Phân vùng lưu trữ dữ liệu thô:
    + `data_pipeline/data/01_raw/labor/` (5 văn bản)
    + `data_pipeline/data/01_raw/education/` (6 văn bản)
    + `data_pipeline/data/01_raw/housing/` (4 văn bản)
* **Output**: 15 file văn bản nguyên bản chứa toàn văn từ Điều 1 đến Điều khoản thi hành và Phụ lục.
* **Tiêu chí hoàn thành**: Đầy đủ 15/15 văn bản gốc không bị cắt xén nội dung, đạt chuẩn giải phẫu pháp quy. (Đã hoàn thành)

### Task 2.3: Thu thập lại từ nguồn chính thức [x]
* Thay collect_scoped_laws.py và upgrade_fulltext_corpus.py bằng fetch_official_corpus.py + rebuild_verified_corpus.py. Hai đường nhập literal/cache cũ bị chặn.
* Giữ file tải bất biến, SHA-256, URL, timestamp, phương pháp trích xuất, raw và bản sao trước sửa. TXT từ OCR không được tự nhận là nguồn đã xác minh.
* Bản gốc là snapshot; thông tin đính chính/sửa đổi/thay thế được lưu riêng trong metadata.

### Task 2.4: Kiểm toán độ toàn vẹn, tính mã băm SHA-256 và tạo Bảng kiểm kê Corpus (`manifest.csv`) [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Kiểm toán chất lượng toàn diện, bóc tách chỉ số thống kê (Chương/Mục/Điều/Khoản/Điểm), tính mã băm mã hóa SHA-256 phục vụ truy xuất nguồn gốc và đối soát khoa học khi bảo vệ đề tài NCKH.
* **Chi tiết kỹ thuật**:
  - Tự động thống kê chi tiết cho từng file: Số Chương, Số Mục, Số Điều, Số Khoản, Số Điểm, Số Từ tiếng Việt, Dung lượng byte.
  - Tính toán mã băm mật mã học **SHA-256** cho từng file văn bản thô để chứng minh tính nguyên bản và bất biến của dữ liệu.
  - Quét kiểm tra lỗi font (Mojibake, UTF-8 double encoding, ký tự hỏng) ➔ Đạt 0 lỗi.
  - Tạo cấu trúc bảng kiểm kê khoa học gồm 10 cột chuẩn: `file_name`, `document_number`, `title`, `domain`, `source_url`, `issue_date`, `effective_date`, `status`, `sha256`, `validation_status`.
* **Output**:
  - Bảng kiểm kê chính thức: `data_pipeline/data/01_raw/manifest.csv` (15 văn bản, 100% PASS).
  - Báo cáo chi tiết bảo vệ luận văn: `docs/corpus_manifest_report.md`.
  - Module tạo manifest tự động: `data_pipeline/utils/generate_corpus_manifest.py`.
  - Bộ kiểm thử tự động: `tests/test_raw_data_integrity.py` và `tests/test_statutory_anatomy.py` (100% tests PASSED).
* **Tiêu chí hoàn thành**: 15/15 file vượt qua kiểm tra toàn vẹn đạt 100%, mã băm SHA-256 hợp lệ. Hoàn tất toàn bộ Giai đoạn 2. (Đã hoàn thành)

---

## 🟢 GIAI ĐOẠN 3: TIỀN XỬ LÝ, LÀM SẠCH & BÓC TÁCH CẤU TRÚC ĐIỀU LUẬT (PARSER)

### Task 3.1: Chuẩn hóa Unicode NFC và xử lý ngắt dòng văn bản [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Chuẩn hóa toàn bộ corpus văn bản pháp luật về Unicode NFC, làm sạch các ký tự không cần thiết và xử lý hiện tượng ngắt dòng sai vị trí (hard wrap) nhằm tạo ra văn bản liền mạch, đồng thời **bảo toàn cấu trúc pháp lý** gồm Chương, Mục, Điều, Khoản và Điểm.
* **Chi tiết kỹ thuật**:
  - Chuẩn hóa Unicode bằng `unicodedata.normalize("NFC", text)`.
  - Chuẩn hóa ký tự xuống dòng: Chuyển `\r\n` và `\r` về `\n`, loại bỏ ký tự form-feed `\x0c`, thay thế non-breaking space (`\xa0`) bằng khoảng trắng thông thường.
  - Chuẩn hóa khoảng trắng trong từng dòng: Loại bỏ khoảng trắng thừa đầu/cuối dòng, gộp khoảng trắng liên tiếp, không dùng `\s+` trên toàn văn bản để tránh làm vỡ cấu trúc dòng.
  - Phát hiện và xử lý **hard wrap**:
    + Nối các dòng bị ngắt giữa câu thành một dòng hoàn chỉnh.
    + **Không nối** các dòng là thành phần cấu trúc pháp lý mới như: `Điều`, `Khoản`, `Điểm`, `Chương`, `Mục`, `Phần`, `Phụ lục`, `Căn cứ`, `Nơi nhận`, `Chữ ký`.
    + Bảo toàn ranh giới đoạn văn và cấu trúc pháp lý cho bước parsing/chunking tiếp theo.
  - Không tự ý sửa nội dung, số hiệu, số Điều, số Khoản hoặc nội dung ngữ nghĩa pháp lý.
  - **Nguyên tắc bảo toàn dữ liệu**: Thư mục `01_raw/` được xem là **immutable corpus** (không chỉnh sửa trực tiếp). Mọi kết quả preprocessing được ghi sang `data_pipeline/data/02_clean/` và `data_pipeline/data/02_cleaned/`.
* **Cơ chế kiểm tra chất lượng sau chuẩn hóa**:
  - 100% văn bản đạt Unicode NFC và UTF-8.
  - Không còn ký tự `\r`, `\x0c`, `\xa0` ngoài phạm vi cho phép.
  - Không còn lỗi Mojibake hoặc UTF-8 double encoding.
  - Đối chiếu cấu trúc trước và sau preprocessing: Số Chương, Số Mục, Số Điều, Số Khoản, Số Điểm khớp 100% (tỷ lệ hao hụt = 0%).
* **5 NGUYÊN TẮC CỐT LÕI BẮT BUỘC GHI NHỚ (5 GOLDEN RULES)**:
  1. 🚫 **Không bao giờ sửa `01_raw/`**: Thư mục `01_raw/` là immutable corpus phục vụ đối chiếu và truy vết dữ liệu.
  2. 🔤 **NFC phải PASS 100%**: Tất cả văn bản bắt buộc chuẩn hóa qua `unicodedata.normalize('NFC')`.
  3. ⚠️ **Không được dùng `\s+` để xóa toàn bộ whitespace**: Chỉ chuẩn hóa khoảng trắng nội bộ từng dòng để bảo toàn cấu trúc ngắt dòng.
  4. 🛡️ **Hard-wrap được sửa nhưng tuyệt đối không làm mất Chương/Mục/Điều/Khoản/Điểm**: Không nối các dòng cấu trúc pháp lý.
  5. 🔍 **Sau preprocessing phải đối chiếu cấu trúc Raw vs Clean**: Đảm bảo 100% tỷ lệ bảo toàn cấu trúc giải phẫu (0% hao hụt Điều, Khoản, Điểm).
* **Output**:
  - Module tiền xử lý: `data_pipeline/utils/clean_and_preprocess.py`.
  - Corpus sau chuẩn hóa: `data_pipeline/data/02_clean/{labor,education,housing}/` và `02_cleaned/`.
  - Báo cáo kiểm toán chất lượng: `docs/preprocessing_quality_report.md`.
  - Bộ kiểm thử tự động: `tests/test_preprocessing_quality.py` (5/5 tests PASSED).
* **Tiêu chí hoàn thành**: 15/15 văn bản đạt trạng thái PASS, bảo toàn 100% cấu trúc pháp lý. (Đã hoàn thành)

### Task 3.2: Viết bộ lọc loại bỏ rác văn bản (Noise Cleaner) [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Tự động loại bỏ các đoạn văn bản hành chính không chứa nội dung quy phạm pháp luật.
* **Chi tiết kỹ thuật**:
  - Loại bỏ phần đầu: *CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM*, *Độc lập - Tự do - Hạnh phúc*, số hiệu văn bản lặp lại ở header, phần "Căn cứ Hiến pháp...", "Căn cứ Luật...".
  - Loại bỏ phần đuôi: *Nơi nhận*, *Chữ ký*, *Chủ tịch Quốc hội*, *Thủ tướng*, *Bộ trưởng ký*.
  - Giữ lại chính xác từ: `Điều 1` (hoặc `Phần thứ nhất / Chương I`) cho tới hết `Điều cuối cùng` và các Phụ lục quy định kèm theo.
* **Output**: Hàm `clean_legal_noise(raw_text) -> str`.
* **Tiêu chí hoàn thành**: 100% các đoạn header/footer hành chính được làm sạch. (Đã hoàn thành)

### Task 3.3: Xây dựng bộ Regex Engine bóc tách phân cấp (`clean_and_parse_laws.py`) [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Xây dựng máy phân tích cú pháp (Parser) bóc tách toàn bộ cây cấu trúc của từng văn bản luật.
* **Chi tiết kỹ thuật**:
  - Regex nhận diện Phần: `^(PHẦN\s+[A-ZÀ-Ỹ0-9]+[:\.]?.*)`
  - Regex nhận diện Chương: `^(Chương\s+[IVXLCDM\d]+[:\.]?\s*.*)`
  - Regex nhận diện Mục: `^(Mục\s+\d+[:\.]?\s*.*)`
  - Regex nhận diện Điều: `^(Điều\s+\d+[\.:]\s*([^\n\r]+))`
  - Regex nhận diện Khoản: `^(\d+)\.\s+` hoặc `^(Khoản\s+\d+[:\.]?\s*)`
  - Regex nhận diện Điểm: `^([a-zđ])\)\s+`
* **Output**: Script `clean_and_parse_laws.py` bóc tách cấu trúc thành dạng cây (Tree object).
* **Tiêu chí hoàn thành**: Parser chạy qua toàn bộ 15 văn bản mà không bị crash hoặc sót điều luật. (Đã hoàn thành)

### Task 3.4: Xuất file cấu trúc JSONL (`parsed_legal_articles.jsonl`) [x] (ĐÃ HOÀN THÀNH)
* **1. Mục tiêu**:
  - Xây dựng module xuất dữ liệu pháp luật đã được làm sạch và bóc tách cấu trúc ở Task 3.1–3.3 sang định dạng JSON Lines (JSONL).
  - **Đầu vào**: AST Statutory Trees được tạo bởi `clean_and_parse_laws.py` (tại `data_pipeline/data/02_cleaned/parsed_trees/`) và metadata pháp luật tương ứng (`law_metadata.json`, `manifest.csv`).
  - **Đầu ra**: `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`.
  - **Nguyên tắc**: Mỗi dòng là một JSON object hợp lệ, đại diện cho một Điều luật hoàn chỉnh. Không tự ý viết lại, tóm tắt hoặc loại bỏ nội dung pháp luật.
* **2. Schema mỗi bản ghi**:
  Mỗi record bắt buộc có các trường:
  - `record_id`: Định danh toàn cục duy nhất của Điều (kế thừa `node_id` của AST, ví dụ: `DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13`).
  - `law_id`: Số hiệu văn bản (ví dụ: `45/2019/QH14`).
  - `law_name`: Tên văn bản pháp luật.
  - `domain`: Lĩnh vực pháp luật (`labor`, `education`, `housing`).
  - `source_file`: Tên file văn bản nguồn (ví dụ: `45_2019_QH14_Bo_Luat_Lao_Dong.txt`).
  - `source_hash`: Mã băm SHA-256 của file nguồn lấy từ manifest.
  - `part`: Phần tương ứng; nếu không có thì `null`.
  - `chapter`: Chương tương ứng; nếu không có thì `null`.
  - `section`: Mục tương ứng; nếu không có thì `null`.
  - `is_annex`: Boolean, `true` nếu Điều nằm trong Phụ lục hoặc Quy chế ban hành kèm theo, ngược lại `false`.
  - `annex_title`: Tiêu đề Phụ lục/Quy chế nếu có, ngược lại `null`.
  - `article_number`: Số Điều dưới dạng integer nếu xác định được; nếu không thì xử lý theo quy tắc riêng cho cấu trúc đặc biệt, không tự suy đoán.
  - `article_title`: Tiêu đề Điều; nếu không có thì `null`.
  - `full_content`: Toàn bộ nội dung Điều theo thứ tự xuất hiện trong văn bản gốc đã chuẩn hóa (bao gồm tiêu đề Điều, các Khoản, Điểm, và văn bản dẫn nhập).
  - `clauses`: Danh sách các Khoản theo đúng thứ tự. Mỗi Khoản gồm `clause_number` (int hoặc str), `content` (str), và danh sách `points` (danh sách `{point_number, content}`). Nếu không có Khoản, dùng danh sách rỗng `[]` và bảo toàn nội dung trong `full_content`.
  - `context_path`: Danh sách các cấp phân cấp tổ tiên kế thừa từ AST để phục vụ tiêm Context Header ở Task 4.1.
  - `status`: Trạng thái pháp lý lấy từ metadata đáng tin cậy (`Còn hiệu lực` / `active`, `Hết hiệu lực` / `expired`), không tự mặc định active khi chưa xác minh.
* **3. Quy tắc xuất dữ liệu**:
  - Duyệt các node ARTICLE từ AST, giữ nguyên thứ tự xuất hiện trong từng văn bản.
  - Kế thừa `law_id`, `law_name`, `domain` và thông tin phân cấp từ metadata và `context_path` của AST.
  - Ghép nội dung tiêu đề, Khoản, Điểm và phần văn bản liên quan đúng thứ tự để tạo `full_content`. Tránh lặp nội dung khi AST lưu cùng một đoạn ở cả node cha và node con.
  - Xuất danh sách clauses theo thứ tự tăng dần khi số Khoản được nhận diện rõ ràng; nếu văn bản có cấu trúc bất thường, ưu tiên thứ tự nguồn và ghi nhận cảnh báo thay vì tự sửa.
  - Bảo toàn các Điều chuyển tiếp, Điều thi hành, Điều sửa đổi/bổ sung (`AMENDING_ARTICLE`) và các Điều nằm trong cấu trúc phụ lục nếu AST nhận diện được. Không gộp các Điều khác nhau thành một record.
  - Với nội dung chưa phân tích được, giữ nguyên trong `full_content` và ghi cảnh báo vào báo cáo kiểm toán.
  - Sử dụng UTF-8, giữ nguyên tiếng Việt có dấu, thiết lập `ensure_ascii=False`.
  - Ghi file theo cách an toàn: xuất ra file tạm `.tmp`, kiểm tra thành công rồi mới thay thế nguyên tử (atomic replace) vào file đích. Không ghi đè dữ liệu nguồn hoặc AST đầu vào.
* **4. Kiểm định JSONL**:
  - Script xuất dữ liệu `data_pipeline/utils/export_jsonl.py` kèm bộ kiểm định:
    + Mỗi dòng không rỗng phải được parse độc lập bằng `json.loads()`.
    + Mỗi dòng phải là một JSON object, không phải array hoặc chuỗi JSON lồng.
    + Các trường bắt buộc phải tồn tại và đúng kiểu dữ liệu.
    + Không có `NaN`, `Infinity` hoặc `-Infinity` không hợp lệ theo chuẩn JSON.
    + Không có `law_id` hoặc `article_number` bị tự ý suy đoán.
    + Không có hai record trùng định danh Điều (`record_id`) trong cùng văn bản.
    + Số record được xuất phải khớp chính xác với số node ARTICLE đủ điều kiện trong AST (1.525 Điều trên toàn bộ 15 văn bản); mọi chênh lệch phải được giải thích.
* **5. Kiểm tra bảo toàn dữ liệu**:
  - Đối chiếu số lượng Điều theo từng văn bản giữa AST và JSONL.
  - Kiểm tra các Điều đầu tiên, cuối cùng, Điều có nhiều Khoản/Điểm và các trường hợp ngoại lệ đã phát hiện ở Task 3.3.
  - Kiểm tra Điều chuyển tiếp, Điều thi hành và các Điều nằm trong phụ lục.
  - So sánh `full_content` với nội dung được tái dựng từ AST theo đúng thứ tự nguồn (Word Recall = 100.0%).
  - Báo cáo các node thiếu tiêu đề, thiếu số Điều, thiếu metadata hoặc có nội dung chưa phân tích được.
* **Output**:
  - Script xuất dữ liệu: `data_pipeline/utils/export_jsonl.py`.
  - File JSONL chính thức: `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`.
  - Script & Test kiểm thử tự động: `tests/test_jsonl_export.py`.
  - Báo cáo kiểm định: `docs/jsonl_export_audit_report.md`.
* **Tiêu chí hoàn thành**: 100% records hợp lệ, không lỗi schema, bảo toàn 1.525 Điều luật (1.462 Điều thân + 63 Điều Phụ lục/Quy chế), Word Recall = 100.0%.

### Task 3.5: Validation & Coverage Check — Đối soát độ bao phủ Điều luật [x] (ĐÃ HOÀN THÀNH)
* **1. Mục tiêu**:
  - Xây dựng script tự động đối soát danh sách Điều luật kỳ vọng từ nguồn pháp luật gốc với dữ liệu đã parse trong `parsed_legal_articles.jsonl`.
  - Mục tiêu phát hiện:
    + Điều luật bị thiếu (`missing_articles`).
    + Điều luật bị trùng lặp (`duplicate_articles`).
    + Điều luật xuất hiện ngoài danh sách kỳ vọng (`unexpected_articles`).
    + Điều luật có số hiệu không hợp lệ hoặc chưa xác định.
    + Sai lệch giữa số lượng Điều trong nguồn gốc, cây AST và JSONL xuyên suốt pipeline.
  - **Nguyên tắc**: Không tự động thêm Điều, sửa số Điều hoặc kết luận đạt 100% khi chưa có danh sách đối chiếu đáng tin cậy. Mục tiêu 100% là mục tiêu nghiệm thu, không phải con số được điền sẵn trong báo cáo; nếu thiếu dữ liệu kỳ vọng của bất kỳ văn bản nào, bắt buộc ghi nhận trạng thái `NOT_VERIFIED` thay vì tuyên bố đạt 100%.
* **2. Đầu vào**:
  - `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`
  - `data_pipeline/data/law_metadata.json`
  - `data_pipeline/data/01_raw/manifest.csv`
  - Tệp danh sách chuẩn Ground-Truth: `data_pipeline/data/validation/expected_articles.json` gồm:
    + `law_id`: Số hiệu văn bản (ví dụ: `45/2019/QH14`).
    + `law_name`: Tên văn bản.
    + `expected_articles`: Danh sách định danh Điều kỳ vọng (chi tiết từng số hiệu Điều theo phạm vi thân và phụ lục).
    + `source_reference`: Nguồn dùng để xác định danh sách Điều (CSDL Quốc gia VBPL, Cổng TTĐT Chính phủ).
    + `scope`: Phạm vi kiểm tra (toàn văn bản gốc, văn bản sửa đổi, hoặc trích đoạn phạm vi nghiên cứu).
* **3. Quy tắc kiểm tra**:
  - **3.1. Kiểm tra theo từng văn bản**:
    + Bộ luật Lao động 2019: Đối chiếu đủ 220 Điều theo phạm vi văn bản gốc.
    + Luật Giáo dục 2019: Đối chiếu đủ 115 Điều theo phạm vi văn bản gốc.
    + Luật Giáo dục Đại học: Xác định chính xác phiên bản sửa đổi (Luật 34/2018/QH14 gồm 3 Điều) và phạm vi các Điều sửa đổi trước khi lập danh sách kỳ vọng.
    + Các văn bản còn lại: Xây dựng danh sách Điều kỳ vọng tương ứng với từng văn bản trong bộ 15 văn bản (bao gồm cả phân lập Phụ lục/Quy chế ở TT 10/2016 và NĐ 145/2020).
  - **3.2. Phát hiện Điều thiếu & thừa**:
    + So sánh tập định danh kỳ vọng với tập định danh thực tế:
      - `missing_articles`: Có trong danh sách kỳ vọng nhưng không có trong JSONL.
      - `unexpected_articles`: Có trong JSONL nhưng không có trong danh sách kỳ vọng.
  - **3.3. Phát hiện Điều trùng**:
    + Kiểm tra trùng định danh trong phạm vi từng văn bản kết hợp khóa `(law_id, is_annex, article_number)`.
  - **3.4. Xử lý số hiệu Điều đặc biệt**:
    + Hỗ trợ các số hiệu Điều bổ sung nếu có trong nguồn, không ép mọi số hiệu thành số nguyên, bảo toàn định danh chuỗi chuẩn hóa.
  - **3.5. Đối soát xuyên suốt pipeline**:
    + Đối chiếu số lượng và danh sách định danh giữa: Nguồn pháp luật gốc $\rightarrow$ AST sau Task 3.3 $\rightarrow$ JSONL sau Task 3.4. Nếu có chênh lệch, xác định chính xác phát sinh ở giai đoạn nào.
* **4. Công thức tính độ bao phủ & Báo cáo**:
  - Với mỗi văn bản:
    $$\text{Coverage} = \frac{\text{Số Điều kỳ vọng được tìm thấy}}{\text{Tổng số Điều kỳ vọng}} \times 100\%$$
  - Tỷ lệ bao phủ toàn corpus: Tổng số định danh kỳ vọng tìm thấy / Tổng số định danh kỳ vọng của 15 văn bản.
  - Báo cáo chi tiết các chỉ số: Số Điều thiếu, Số Điều trùng, Số Điều ngoài danh sách kỳ vọng, Số Điều chưa xác định, Số văn bản đối soát thành công, và Coverage thực tế.
* **Output**:
  - Tệp Ground-Truth: `data_pipeline/data/validation/expected_articles.json`.
  - Module đối soát: `data_pipeline/utils/validate_coverage.py`.
  - Báo cáo khoa học: `docs/coverage_report.md`.
  - Suite kiểm thử tự động: `tests/test_coverage_validation.py`.
* **Tiêu chí hoàn thành**: 15/15 văn bản có bộ Ground-Truth xác minh nguồn; tỷ lệ Coverage thực tế đo lường minh bạch đạt 100.0%, 0 điều thiếu, 0 điều trùng lặp.

---

## 🟢 GIAI ĐOẠN 4: THUẬT TOÁN STRUCTURE-AWARE CHUNKING

### Task 4.1: Cài đặt logic Context Header Injection [x] (ĐÃ HOÀN THÀNH)
* **1. Mục tiêu**:
  - Xây dựng hàm `inject_context_header(article_metadata, content) -> str` để bổ sung Header định danh pháp lý vào nội dung của từng chunk trước khi embedding và lưu vào Vector Database.
  - Header giúp mô hình Embedding (BGE-M3) và BM25 xác định chính xác nguồn pháp luật, hạn chế triệt để tình trạng truy xuất được nội dung nhưng mất ngữ cảnh về văn bản và vị trí Điều luật.
* **2. Format Header chuẩn hóa linh hoạt**:
  ```text
  [VĂN BẢN: {law_name} ({law_id}) | LĨNH VỰC: {domain} | {chapter} | {section} | ĐIỀU {article_number}: {article_title}]

  {content}
  ```
  - Xử lý linh hoạt khi văn bản khuyết Chương/Mục hoặc có Phụ lục:
    + Có đủ Chương & Mục: `[VĂN BẢN: {law_name} ({law_id}) | LĨNH VỰC: {domain} | {chapter} | {section} | ĐIỀU {article_number}: {article_title}]`
    + Khuyết Mục: `[VĂN BẢN: {law_name} ({law_id}) | LĨNH VỰC: {domain} | {chapter} | ĐIỀU {article_number}: {article_title}]`
    + Khuyết cả Chương & Mục: `[VĂN BẢN: {law_name} ({law_id}) | LĨNH VỰC: {domain} | ĐIỀU {article_number}: {article_title}]`
    + Có Phụ lục/Quy chế: `[VĂN BẢN: {law_name} ({law_id}) | LĨNH VỰC: {domain} | {annex_title} | ĐIỀU {article_number}: {article_title}]`
    + Khuyết tiêu đề Điều: `ĐIỀU {article_number}`
* **3. Yêu cầu kỹ thuật & 4 Nguyên tắc bảo toàn cốt lõi**:
  - **1. Đo token trên chính `chunk_text` hoàn chỉnh**: Sử dụng tokenizer `BAAI/bge-m3` đo sau khi đã tiêm Context Header. Thống nhất lấy 800 tokens làm mục tiêu tối ưu cho chunking (soft target), không coi là giới hạn cứng của mô hình (BGE-M3 hỗ trợ tối đa 8.192 tokens).
  - **2. Cơ chế fallback an toàn khi Điểm hoặc đoạn văn bản quá dài**: Nếu một Điểm (hoặc khối văn bản đơn lẻ) vượt ngưỡng, tự động chia nhỏ tại ranh giới đoạn (`\n\n`) hoặc ranh giới câu (`. `, `; `), tuyệt đối không cắt cụt giữa câu hoặc giữa từ, gắn metadata phân đoạn tuần tự.
  - **3. Bảo toàn phần dẫn nhập (Clause Intro / Preamble)**: Khi một Khoản được chia thành nhiều chunk theo từng nhóm Điểm, phần câu dẫn nhập được tái lặp ở đầu mỗi chunk con để các Điểm có đầy đủ ngữ cảnh áp dụng; gắn cờ `clause_intro` và `is_intro_replicated` để minh bạch hóa ngữ cảnh, không đánh số lại Điểm, không cắt bỏ các từ điều kiện như "sau đây", "bao gồm".
  - **4. Tách biệt rạch ròi giữa Header văn bản và Payload metadata**: Trường `chunk_text` chứa Header định danh + nội dung hoàn chỉnh phục vụ Embedding BGE-M3 và BM25; các trường có cấu trúc (`law_id`, `domain`, `article_number`, `clause_ids`, `point_ids`, `status`, `is_annex`) được lưu riêng trong payload JSON sẵn sàng cho Qdrant Payload Index filtering.
  - **Kiểm tra bắt buộc (Fail-fast Validation)**: `law_name`, `law_id`, `article_number` là bắt buộc, phát sinh `ValueError` nếu thiếu hoặc rỗng.
  - **Tính lũy đẳng (Idempotency)**: Không chèn lặp Header nếu chuỗi `content` đã chứa Header định danh hợp lệ.
* **Output**:
  - Module: `data_pipeline/utils/structure_aware_chunker.py` (các hàm `inject_context_header`, `measure_chunk_tokens`, `split_text_by_safe_boundaries`, `format_content_with_intro`, `build_chunk_payload`).
  - Module đồng bộ backend: `backend/src/splitter.py`.
  - Bộ kiểm thử tự động: `tests/test_context_header_injection.py` (15/15 tests PASSED).
* **Tiêu chí hoàn thành**: Đầy đủ 4 nguyên tắc kỹ thuật, 15/15 unit tests pass, bảo toàn 100% ngữ cảnh pháp lý và tương thích hoàn toàn với Qdrant Vector DB. (Đã hoàn thành)

### Task 4.2: Cài đặt logic Sub-article Splitter (Structure-Aware Chunking) [x] (ĐÃ HOÀN THÀNH)
* **1. Mục tiêu**:
  - Xây dựng thuật toán chia nhỏ Điều luật thành các chunk phù hợp với mô hình embedding `BAAI/bge-m3`, ưu tiên giữ nguyên cấu trúc pháp lý và bảo toàn nội dung gốc.
  - Triển khai trong module: `data_pipeline/utils/structure_aware_chunker.py` và đồng bộ `backend/src/splitter.py`.
* **2. Chi tiết kỹ thuật & Chiến lược phân tách 4 cấp**:
  - **2.1. Đo lường token**:
    + Sử dụng tokenizer `BAAI/bge-m3` đo trên toàn bộ `chunk_text` sau khi chèn Context Header.
    + Ngưỡng mục tiêu tối đa 800 tokens (soft target); mục tiêu khi gom Khoản liền kề là 600 tokens.
  - **2.2. Chiến lược 4 cấp phân tách phân cấp**:
    + **Cấp 1 - Cấp Điều (`article`)**: Nếu Điều luật sau khi thêm Header có độ dài $\le 800$ tokens, giữ nguyên toàn bộ Điều thành một chunk.
    + **Cấp 2 - Cấp Khoản (`clause_group`)**: Nếu Điều $> 800$ tokens, tách theo các Khoản đã nhận diện; gom các Khoản liền kề khi tổng độ dài sau khi thêm Header $\le 600 - 800$ tokens.
    + **Cấp 3 - Cấp Điểm (`point_group`)**: Nếu một Khoản riêng lẻ $> 800$ tokens và có danh sách Điểm, tiếp tục chia theo nhóm Điểm liền kề $\le 600 - 800$ tokens. Mỗi nhóm giữ phần dẫn nhập của Khoản (`clause_intro`) và Context Header của Điều.
    + **Cấp 4 - Fallback theo câu/đoạn (`sentence_fallback`)**: Nếu một Điểm/khối văn bản vẫn $> 800$ tokens, chia tại ranh giới câu hoặc đoạn an toàn (`\n\n`, `. `, `; `), tuyệt đối không cắt giữa câu, gắn cờ và ghi log minh bạch.
  - **2.3. Quy tắc bảo toàn nội dung**:
    + Không làm mất phần mở đầu Điều (Article preamble trước Khoản 1), gắn vào chunk chứa Khoản 1.
    + Không làm mất phần dẫn nhập Khoản (Clause intro trước Điểm a), tái lặp ở đầu mỗi nhóm Điểm kèm cờ `is_intro_replicated`.
    + Giữ nguyên thứ tự và không đánh số lại Điều/Khoản/Điểm.
  - **2.4. Schema đầu ra**:
    `chunk_id`, `law_id`, `law_name`, `domain`, `part`, `chapter`, `section`, `is_annex`, `annex_title`, `article_number`, `article_title`, `chunk_index`, `total_chunks`, `chunk_level`, `chunk_header`, `chunk_text`, `token_count`, `clause_ids`, `point_ids`, `status`.
* **Output**:
  - Module logic: `data_pipeline/utils/structure_aware_chunker.py` (hàm `split_article_to_chunks`, `split_all_articles_to_chunks`, `segment_full_content_into_clauses`).
  - Module backend: `backend/src/splitter.py`.
  - Bộ kiểm thử tự động: `tests/test_sub_article_splitter.py` (9/9 tests PASSED).
  - Báo cáo kiểm định: `docs/chunking_validation_report.md` (1.802 chunks, Word Recall = 100.0%).
* **Tiêu chí hoàn thành**:
  - [x] 100% chunks có Header định danh, token_count đo trên toàn bộ chunk_text.
  - [x] Điều $\le 800$ tokens giữ nguyên 1 chunk, Điều $> 800$ tokens phân tách đúng 4 cấp.
  - [x] Không có chunk nào bị cắt ngang giữa câu hoặc giữa từ.
  - [x] 100% tests trong `test_sub_article_splitter.py` đạt PASS.
  - [x] Chạy kiểm định toàn bộ 1.525 Điều luật, xuất báo cáo phân bố token và Word Recall đạt 100.0%.

### Task 4.3: Xây dựng script xuất dữ liệu `legal_chunks.jsonl` [x] (ĐÃ HOÀN THÀNH)
* **1. Nhiệm vụ**:
  - Xây dựng script xuất dataset chunk pháp luật sau khi hoàn tất Context Header Injection (Task 4.1) và Structure-Aware Chunking (Task 4.2).
  - Dataset đầu ra được sử dụng làm nguồn dữ liệu chuẩn hóa thống nhất cho:
    + Embedding dense vectors bằng `BAAI/bge-m3`.
    + Lưu trữ và truy vấn vector trên Qdrant (với đầy đủ payload metadata để lọc cứng).
    + Xây dựng chỉ mục tìm kiếm từ khóa BM25.
    + Truy vết nguồn pháp luật và đối chiếu kết quả truy xuất (Hybrid Search & Evaluation).
* **2. Đầu vào**:
  - `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`
  - Logic chunking trong `data_pipeline/utils/structure_aware_chunker.py` (tái sử dụng trực tiếp hàm `split_article_to_chunks`, không viết lại thuật toán độc lập).
  - Metadata pháp luật tương ứng từ `data_pipeline/data/law_metadata.json` (kiểm chứng trạng thái `status` chính xác).
* **3. Schema đầu ra**:
  Mỗi dòng trong `legal_chunks.jsonl` là một JSON object đại diện cho một chunk:
  - `chunk_id`: Định danh duy nhất, ổn định và có tính tất định giữa các lần chạy.
  - `law_id`: Số hiệu văn bản (vd: `45/2019/QH14`).
  - `law_name`: Tên văn bản pháp luật.
  - `domain`: Lĩnh vực pháp luật (`labor`, `education`, `housing`).
  - `article_number`: Số hiệu Điều (hỗ trợ số nguyên và số hiệu đặc biệt nếu nguồn có).
  - `article_title`: Tiêu đề Điều (null nếu không xác định được).
  - `chunk_header`: Header định danh nguồn được tạo từ Task 4.1.
  - `chunk_text`: Header và nội dung chunk hoàn chỉnh phục vụ Embedding & BM25.
  - `token_count`: Số token của toàn bộ `chunk_text` (bao gồm Header), đo bằng tokenizer `BAAI/bge-m3`.
  - `clause_ids`: Danh sách số hiệu Khoản thuộc chunk.
  - `point_ids`: Danh sách số hiệu Điểm thuộc chunk, nếu xác định được.
  - `chunk_index`: Thứ tự chunk trong Điều.
  - `total_chunks`: Tổng số chunk của Điều tương ứng.
  - `chunk_level`: Cấp phân tách (`article`, `clause_group`, `point_group`, `sentence_fallback`).
  - `is_annex`: Boolean cho biết chunk có thuộc phụ lục hay không.
  - `annex_title`: Tên phụ lục nếu có (null nếu không).
  - `status`: Trạng thái hiệu lực lấy từ metadata đáng tin cậy; nếu chưa xác minh thì để null.
  - Các trường bổ sung phản ánh đúng dữ liệu nguồn: `part`, `chapter`, `section`, `source_file`, `source_hash`, `is_intro_replicated`, `clause_intro`. Tuyệt đối không tự suy đoán hoặc tạo metadata giả.
* **4. Quy trình xử lý & Cơ chế Atomic Write**:
  - Đọc từng record từ `parsed_legal_articles.jsonl`.
  - Kiểm tra cấu trúc JSON và các trường metadata bắt buộc.
  - Gọi logic chunking của Task 4.2 (`split_article_to_chunks`) để tạo danh sách chunk.
  - Xác nhận Context Header khớp với metadata của Điều.
  - Tính hoặc kiểm tra lại `token_count` trên `chunk_text` cuối cùng bằng tokenizer `BAAI/bge-m3`.
  - Tạo `chunk_id` duy nhất, ổn định và không phụ thuộc vào thứ tự ngẫu nhiên của quá trình xử lý.
  - Kiểm tra schema, nội dung rỗng, token count và các trường định danh.
  - Ghi JSONL ra file tạm `legal_chunks.jsonl.tmp`; chỉ thay thế file đích `legal_chunks.jsonl` khi toàn bộ quá trình xuất và kiểm định thành công.
  - Ghi báo cáo thống kê và danh sách lỗi hoặc ngoại lệ.
* **5. Thứ tự ưu tiên nghiệm thu**:
  1. Bảo toàn 100.0% nội dung (Zero Information Loss / Word Recall = 100%) và truy vết chính xác nguồn luật.
  2. Không vượt ngưỡng token đã đặt mà không được phát hiện; metadata đầy đủ và `chunk_id` ổn định.
  3. Mốc 1.500 – 2.500 chunks là mốc tham khảo định lượng, không phải con số áp đặt bằng mọi giá. Sau cùng mới đánh giá số lượng chunk và hiệu quả truy xuất.
* **Output**:
  - Module xuất dữ liệu: `data_pipeline/utils/export_chunks.py`.
  - File JSONL chính thức: `data_pipeline/data/03_chunks/legal_chunks.jsonl` (1.815 chunks).
  - Suite kiểm thử tự động: `tests/test_export_chunks.py` (10/10 tests PASSED).
  - Báo cáo kiểm định: `docs/chunk_export_report.md`.
* **Tiêu chí hoàn thành**:
  - [x] File `legal_chunks.jsonl` hợp lệ 100% cú pháp JSONL, đầy đủ schema.
  - [x] Tái sử dụng trực tiếp logic Task 4.1 và 4.2, áp dụng Atomic Write an toàn.
  - [x] Bảo toàn 100.0% Word Recall so với `parsed_legal_articles.jsonl`.
  - [x] 100% tests trong `test_export_chunks.py` đạt PASS.

### Task 4.4: Thống kê và trực quan hóa phân bố độ dài Token của các Chunks [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Kiểm toán phân bố độ dài token của toàn bộ corpus chunks.
* **Chi tiết kỹ thuật**:
  - Dùng tokenizer chính thức của `BAAI/bge-m3` (`XLMRobertaTokenizerFast`) đo độc lập trên 100% chunks hoàn chỉnh.
  - Tính toán các chỉ số: Min (98), Max (800), Mean (356.7), Median (313.0), P95 (663.4), Std (160.9), P25 (225.0), P75 (474.0).
  - Đối soát chéo 1.815/1.815 chunks khớp chính xác 100% với `token_count` lưu sẵn (0 sai lệch).
* **Output**:
  - Script kiểm toán: `data_pipeline/src/analyze_chunk_token_distribution.py`.
  - Bảng thống kê CSV: `docs/chunk_token_statistics.csv` (1.815 dòng).
  - Biểu đồ phân bố: `docs/images/chunk_token_histogram.png` (Histogram & Boxplot 300 DPI).
  - Báo cáo kiểm định: `docs/chunk_token_distribution_report.md`.
  - Test suite tự động: `tests/test_chunk_token_distribution.py` (8/8 tests PASSED).
* **Tiêu chí hoàn thành**:
  - [x] Tiêu chí A: 0 chunk vượt quá context window (8.192 tokens) của BGE-M3 (Max = 800 tokens).
  - [x] Tiêu chí B: Độ dài trung bình nằm trong dải mục tiêu 200 - 500 tokens (Mean = 356.7 tokens).
  - [x] Tiêu chí C: Đo độc lập bằng đúng tokenizer BAAI/bge-m3, 0 sai lệch.
  - [x] Tiêu chí D: Tạo đầy đủ 4/4 artifacts đạt chuẩn NCKH.

---

## 🟢 GIAI ĐOẠN 5: XÂY DỰNG SFT DATASET & BENCHMARK GROUND-TRUTH (150 CÂU)

### Task 5.1: Thiết kế bộ khung Benchmark Schema JSON [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Chuẩn hóa cấu trúc bộ câu hỏi kiểm thử phục vụ đo lường Retrieval và Generation.
* **Chi tiết kỹ thuật**:
  - Định nghĩa chuẩn JSON Schema Draft 2020-12 tại `tests/benchmarks/benchmark_question.schema.json`.
  - Phục vụ cả Retrieval (Recall@K, MRR, nDCG qua `relevant_chunk_ids`) và Generation (Faithfulness, Completeness qua `expected_answer_points`, `ground_truth_answer`).
  - Hỗ trợ đa điều khoản (`ground_truth_articles`), câu hỏi tình huống (`question_type: "scenario"`) và câu hỏi phủ định/ngoài phạm vi (`question_type: "negative"`, `answerable: false`).
  - Quy chuẩn chặt chẽ: `question_type` nhận enum đơn lẻ (`direct`, `scenario`, `negative`).
  - Xây dựng module kiểm toán tự động `data_pipeline/utils/benchmark_schema_validator.py`.
  - Khởi tạo bộ câu hỏi nền tảng `tests/benchmarks/benchmark_150_questions.json` (9 câu hạt nhân bao quát 3 domains x 3 types).
  - Viết bộ unit tests tự động `tests/test_benchmark_schema.py` (17/17 tests PASSED).
* **Output**:
  - `tests/benchmarks/benchmark_question.schema.json`
  - `tests/benchmarks/benchmark_150_questions.json`
  - `tests/benchmarks/benchmark_150_questions.sample.json`
  - `data_pipeline/utils/benchmark_schema_validator.py`
  - `tests/test_benchmark_schema.py`
  - `docs/benchmark_schema_design.md`
* **Tiêu chí hoàn thành**: 100% test cases kiểm thử schema và tính toàn vẹn dữ liệu vượt qua, sẵn sàng cho Task 5.2.

### Task 5.2: Soạn thảo 150 câu hỏi kiểm thử gán nhãn Ground-Truth [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Xây dựng bộ test set chất lượng cao, bao quát cả 3 lĩnh vực (mỗi lĩnh vực đúng 50 câu; tổng cộng đúng 150 câu).
* **Chi tiết kỹ thuật & Ma trận phân bổ**:
  - **Lao động (50 câu - LD_001 -> LD_050)**:
    + 20 câu tra cứu trực tiếp (`LD_001` - `LD_020`): Hình thức hợp đồng, thử việc, kỳ hạn lương, khấu trừ, nghỉ phép, đơn phương chấm dứt, kỷ luật lao động, mức lương tối thiểu Vùng theo Nghị định 74/2024/NĐ-CP (ghi rõ mốc thời gian áp dụng snapshot từ 01/07/2024).
    + 20 câu tình huống thực tế (`LD_021` - `LD_040`): Trả lương thử việc dưới 85%, trừ lương đi trễ, sa thải không lập biên bản, nợ lương khi nghỉ việc, bồi thường chi phí đào tạo, đơn phương chấm dứt không báo trước, thỏa thuận lương thấp hơn mức tối thiểu Vùng I năm 2024.
    + 10 câu negative (`LD_041` - `LD_050`): Ngoài phạm vi (Luật lao động Nhật Bản, Pháp luật EU, bảo hiểm xã hội tự nguyện ngoài corpus) và Thiếu dữ kiện (không rõ loại hợp đồng, chưa đủ căn cứ quy kết trách nhiệm).
  - **Giáo dục (50 câu - GD_001 -> GD_050)**:
    + 20 câu tra cứu trực tiếp (`GD_001` - `GD_020`): Sau audit, thay/thu hẹp các câu không được bản Thông tư 08 trong corpus hỗ trợ; tập trung Quy chế công tác sinh viên (Thông tư 10/2016/TT-BGDĐT: Điều 7 thi đua khen thưởng, Điều 9 kỷ luật, Điều 13 khiếu nại), miễn giảm học phí (Nghị định 81/2021/NĐ-CP), quyền/nghĩa vụ người học (Luật Giáo dục 2019). Đã rà soát loại bỏ hoàn toàn nhầm lẫn với Thông tư 16/2015.
    + 20 câu tình huống (`GD_021` - `GD_040`): Nghĩa vụ chấp hành quy chế, quyền được thông tin/kiến nghị, điều kiện và trình tự kỷ luật; thẩm quyền tại điểm d khoản 1 Điều 10 TT 10/2016; phân biệt tiêu chí học bổng Điều 85 Luật Giáo dục với danh hiệu Điều 7 TT 10/2016; không suy đủ điều kiện tốt nghiệp chỉ từ tín chỉ/GPA.
    + 10 câu negative (`GD_041` - `GD_050`): Ngoài phạm vi (học bổng Fulbright/Erasmus Mundus, quy chế trường chuyên THPT, chứng chỉ tiếng Anh IELTS quốc tế) và Thiếu dữ kiện / Tiền đề sai (hỏi chi tiết thang điểm rèn luyện khi Thông tư 16/2015 không có trong corpus; tiền đề sai về việc tự động buộc thôi học vì điểm rèn luyện kém 1 kỳ theo TT 08/2021).
  - **Thuê trọ (50 câu - TT_001 -> TT_050)**:
    + 20 câu tra cứu trực tiếp (`TT_001` - `TT_020`): Hợp đồng thuê nhà ở theo Luật Nhà ở 2023, đặt cọc theo Điều 328 BLDS 2015, đơn phương chấm dứt và thời hạn báo trước 30 ngày (Điều 172 Luật Nhà ở), biểu giá bán lẻ điện sinh hoạt 6 bậc thang theo Quyết định 2699/QĐ-BCT (áp dụng từ 11/10/2024 trong snapshot corpus) và điều kiện cấp định mức/áp giá Bậc 3 (2.271 đ/kWh chưa VAT) theo Thông tư 25/2018/TT-BCT.
    + 20 câu tình huống thực tế (`TT_021` - `TT_040`): Chủ nhà đuổi đột ngột không báo trước 30 ngày, tự ý thu tiền điện 4.500 đ/kWh, giữ tiền cọc vô lý lấy cớ sơn tường hao mòn tự nhiên, tự ý tăng giá thuê giữa chừng, cắt điện nước gây áp lực, người thuê trả phòng trước hạn.
    + 10 câu negative (`TT_041` - `TT_050`): Ngoài phạm vi (quy chuẩn PCCC kho xăng dầu, thuế GTGT hộ kinh doanh cá thể, cấp phép xây dựng nhà ở xã hội) và Thiếu dữ kiện / Tiền đề sai (tiền điện 800k thiếu chỉ số kWh; tiền đề sai người thuê chuyển đi chỉ báo trước 24 giờ).
* **Quy chuẩn chất lượng & Kiểm chứng**:
  - 150/150 câu vượt kiểm tra kỹ thuật về nguồn và trích dẫn sau audit 21/10/2026; 79 chunk thực tế được dùng. Cả 150 câu còn `needs_review` về thẩm định pháp lý độc lập; corpus không được chứng nhận là pháp luật áp dụng tại ngày đánh giá.
  - Toàn bộ `relevant_chunk_ids` tồn tại thực tế trong corpus, zero fake ID.
  - Phân tách chặt chẽ `negative_type`: 15 câu `out_of_scope` (relevant_chunk_ids = []) và 15 câu `insufficient_info` (có trỏ chunks liên quan một phần nhưng không đủ kết luận).
  - Kiểm tra trùng lặp Jaccard & n-gram: 0 câu trùng lặp chính xác, 0 câu cận trùng lặp (near-duplicates).
  - Tuân thủ JSON Schema Draft 2020-12; kết quả test mới và phạm vi bảo đảm ghi trong `docs/benchmark_150_legal_audit_report.md`.
* **Output**:
  - `tests/benchmarks/benchmark_150_questions.json` (150 câu chuẩn, UTF-8, cấu trúc JSON Array).
  - `tests/benchmarks/generate_benchmark_150.py` (Script tổng hợp & thẩm định tự động).
  - `tests/benchmarks/data_labor.py` (Module 50 câu Lao động).
  - `tests/benchmarks/data_education.py` (Module 50 câu Giáo dục).
  - `tests/benchmarks/data_housing.py` (Module 50 câu Thuê trọ).
* **Tiêu chí hoàn thành**: Đã sửa và tái sinh 150 câu, giữ phân bố/ID; kiểm tra kỹ thuật và corpus đã thực hiện. Thẩm định pháp lý độc lập và xác minh hiệu lực còn chờ; không kết luận đúng pháp luật 100% từ test. Xem `docs/benchmark_150_legal_audit_report.md`.

### Task 5.3: Sinh và kiểm định tập dữ liệu SFT (2.500 mẫu) [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Sinh tập dữ liệu huấn luyện SFT (Supervised Fine-Tuning) 2.500 mẫu từ các chunks đã được làm sạch và thẩm định; đảm bảo cấu trúc phản hồi tư vấn luật chuẩn 3 phần (Kết luận -> Căn cứ pháp lý -> Lời khuyên thực tiễn) và kiểm định chất lượng chặt chẽ (Source-grounding & Schema validation).
* **Khắc phục lỗi dữ liệu nguồn (Data Remediation - 4 lỗi CRITICAL đã xử lý triệt để)**:
  - **Thông tư 08/2021/TT-BGDĐT**: Bỏ bản nguồn 4 Điều viết sẵn; phục hồi đầy đủ 3 Điều Thông tư và 22 Điều Quy chế đào tạo ĐH. Sửa triệt để lỗi sai giới hạn tín chỉ (Khoản 4 Điều 7 Quy chế quy định chuẩn 2/3 và 3/2 khối lượng học tập trung bình; loại bỏ hoàn toàn mức 10/30 tín chỉ tự tạo) và số Điều dẫn chiếu. Lưu vết văn bản đính chính 2684/BGDĐT-GDĐH bằng quan hệ riêng biệt, không âm thầm sửa bản gốc.
  - **Quyết định 2699/QĐ-BCT**: Phục hồi 4 Điều và 126 hàng phụ lục từ bản PDF gốc của Bộ Công Thương (ghi rõ số trang cho từng hàng). Khắc phục lỗi nội dung bị viết lại không khớp cấu trúc bản chính thức; không gán điều kiện thuê trọ vào Điều 1; phân định rõ biểu giá điện phụ lục mục 4.1 và Điều 1 về thuế VAT.
  - **Luật Nhà ở 2023 (Điều 2)**: Khắc phục lỗi mất nội dung Khoản 20–24 khi xuất dữ liệu; khôi phục đầy đủ Khoản 1–24, giữ trọn vẹn nội dung phần sở hữu trong Khoản mà không bị parser ngắt nhầm thành node PART.
  - **Nghị định 81/2021/NĐ-CP (Điều 20)**: Khắc phục lỗi mất nhiều khoản, ngoại lệ và mức hỗ trợ; khôi phục trọn vẹn Khoản 1–11, bao gồm đoạn cuối Điểm b Khoản 2, các trường hợp ngoại lệ và mức trần hỗ trợ chi phí học tập. Toàn bộ nội dung và các khoản đều khớp chính xác đoạn nguồn có thứ tự.
* **Chi tiết kỹ thuật & Quy chuẩn sinh SFT**:
  - Script `create_sft_dataset.py` sinh tất định (deterministic, seed 42), không gọi LLM/API ngoài, sinh đủ 2.500 mẫu `instruction / input / output / metadata`.
  - Định dạng Output chuẩn hóa 3 phần bắt buộc:
    1. **Kết luận**: Trực tiếp giải đáp thắc mắc của người dùng.
    2. **Căn cứ pháp lý**: Trích dẫn cụ thể tên văn bản, Điều, Khoản, Điểm có hiệu lực.
    3. **Lời khuyên thực tiễn**: Các bước xử lý thực tế, bảo lưu quyền lợi và phòng ngừa rủi ro pháp lý.
  - Cơ chế Source-grounding nghiêm ngặt: Đầu vào bắt buộc vượt qua kiểm tra artifact/raw/source_span. Không nhận nguồn khớp tập từ nhưng sai thứ tự, mất ngoại lệ hoặc sai hash. Loại bỏ hoàn toàn các Điều sửa đổi lồng nhau và biểu mẫu hành chính.
  - Phân bổ 2.500 mẫu theo Domain:
    + Thuê trọ (`housing`): 1.210 mẫu (48.4%).
    + Lao động (`labor`): 850 mẫu (34.0%).
    + Giáo dục (`education`): 440 mẫu (17.6%).
  - Phân bổ theo loại Instruction:
    + Trực tiếp (`direct`): 709 mẫu.
    + Điều kiện áp dụng (`conditions`): 575 mẫu.
    + Quyền lợi (`rights`): 411 mẫu.
    + Trách nhiệm / Nghĩa vụ (`responsibilities`): 411 mẫu.
    + Ngoại lệ (`exceptions`): 309 mẫu.
    + Checklist thực tiễn (`practical_checklist`): 85 mẫu.
  - Quy chuẩn kiểm định độc lập: Script `validate_sft_dataset.py` xác thực 2.500/2.500 mẫu đạt 100% schema và logic tư vấn.
  - Toàn bộ 207 tests offline đều vượt qua (207 passed in ~9s).
  - Corpus nguồn đầy đủ gồm 1.525 Điều + 20 khối phụ lục; benchmark giữ 150 câu chuẩn `needs_review`.
* **Output**:
  - `llm_finetuning_serving/data_processing/create_sft_dataset.py` (Script sinh SFT chuẩn).
  - `llm_finetuning_serving/data_processing/validate_sft_dataset.py` (Script validator kiểm tra SFT).
  - `llm_finetuning_serving/data_processing/sft_dataset.jsonl` (Tập dữ liệu 2.500 mẫu SFT).
  - `llm_finetuning_serving/data_processing/sft_dataset_report.md` (Báo cáo sinh dữ liệu SFT).
  - `llm_finetuning_serving/data_processing/sft_dataset_review.md` (Báo cáo thẩm định chất lượng SFT).
  - `docs/legal_dataset_remediation_report.md` (Báo cáo tổng kết khắc phục dữ liệu nguồn).
  - `tests/test_sft_dataset.py` (Bộ unit tests kiểm định tính nhất quán và source-grounding).
* **Tiêu chí hoàn thành**:
  - [x] Đã khắc phục triệt để 4 lỗi CRITICAL của dữ liệu nguồn và chuẩn hóa corpus (1.525 Điều + 20 khối phụ lục).
  - [x] Sinh thành công 2.500 mẫu SFT tuân thủ cấu trúc 3 phần bắt buộc, zero hallucination.
  - [x] Validator kiểm định đạt 2.500/2.500 (100% PASS), bộ test suite 207/207 PASSED.
  - [x] Sẵn sàng chuyển giao dữ liệu cho Task 5.4 (Kiểm duyệt chất lượng) và Task 5.5 (Phân chia tập train/val). (Đã hoàn thành)

### Task 5.4: Kiểm duyệt chất lượng dữ liệu SFT (Data Quality Audit)
* **Trạng thái**: Đã hoàn thành kiểm duyệt kỹ thuật cho dữ liệu đọc bản chụp corpus (`document_snapshot`), theo kết quả audit ngày 31/10/2026.
* **Nhiệm vụ**: Kiểm duyệt toàn bộ 2.500 mẫu của Task 5.3, phân loại `PASS / REVIEW / REJECT` và chỉ xuất mẫu PASS vào tập sạch; giữ nguyên dataset gốc, corpus và benchmark.
* **Chi tiết kỹ thuật**:
  - Kế thừa `docs/sft_pre_audit_report.md`; đánh giá lại theo phạm vi Task 5.4, không tự coi 2.497 mẫu REVIEW của PRE-AUDIT là mẫu lỗi.
  - Script `audit_sft_dataset.py` kiểm định độc lập với generator: đủ ba phần `**Kết luận:**`, `**Căn cứ pháp lý:**`, `**Lời khuyên thực tiễn:**`; đúng thứ tự, không rỗng, không lặp nội dung giữa các phần; kiểm cả đoạn trích trong Kết luận để phát hiện câu cụt.
  - Đối chiếu `source_record_id`, số hiệu/tên văn bản, Điều/Khoản/Điểm, quote, ngữ cảnh cha và provenance với corpus; kiểm artifact/raw/source_span và hợp đồng hash nội dung của SFT. Không tự sửa hoặc bổ sung nội dung pháp luật.
  - Exact dedup so toàn bộ `instruction / input / output` sau chuẩn hóa NFC, casefold và khoảng trắng. Jaccard dùng shingle 5 token, ngưỡng ứng viên ≥ 0,85; so riêng câu hỏi, output, evidence và quote. Chỉ loại bản trùng khi đủ bằng chứng, ưu tiên mẫu có kết quả kiểm định và metadata tốt hơn.
  - Embedding similarity: `NOT_VERIFIED` do thiếu encoder weights local phù hợp; không dùng tokenizer thay encoder, không tự tải mô hình.
  - Overlap benchmark chỉ được ghi nhận: giữ 193 mẫu dùng chung nguồn, trong đó 40 mẫu trùng quote; không tự loại vì chung căn cứ.
* **Kết quả kiểm duyệt**:
  - Đầu vào: **2.500 mẫu**; **PASS: 2.452**, **REVIEW: 45**, **REJECT: 3**.
  - Ba mẫu REJECT bị thiếu nội dung tại dòng gốc **678, 951, 2179**; không đưa vào tập sạch.
  - 45 mẫu REVIEW gồm: 17 mẫu có input toàn Điều bị thiếu nội dung, 6 mẫu thiếu phần dẫn điểm cha, 2 mẫu cần duyệt độ phù hợp instruction và 20 mẫu thuộc 10 cặp gần trùng chưa đủ bằng chứng kết luận. Giữ nguyên các mẫu này trong tệp review để kiểm tra tiếp.
  - Dedup ghi nhận **658 cặp ứng viên**: 504 cặp giống template nhưng khác nội dung, 144 cặp cùng quote nhưng khác ngữ cảnh cha, 10 cặp cần REVIEW. **0 bản trùng được xác nhận để loại**.
  - **0 mẫu thiếu hoặc sai căn cứ theo phép đối chiếu corpus; 0 mẫu vi phạm cấu trúc ba phần; 3 mẫu truncated được xác định**. Các tiêu chí có thể chồng lấp; đủ ba heading không bảo đảm nội dung hoàn chỉnh.
  - Đã kiểm lại toàn bộ **2.452/2.452 mẫu clean**, không có lỗi gate. **110 tests passed** cho Task 5.4 và bộ test Task 5.3; chạy lại với `PYTHONHASHSEED=7` cho cả sáu tệp đầu ra giống hệt từng byte.
* **Output**:
  - `llm_finetuning_serving/data_processing/audit_sft_dataset.py` — script audit có thể chạy lại, bảo vệ đầu vào và kiểm lại toàn bộ tập sạch.
  - `llm_finetuning_serving/data_processing/sft_dataset_clean.jsonl` — 2.452 object mẫu PASS, giữ nguyên nội dung và metadata.
  - `llm_finetuning_serving/data_processing/sft_dataset_audit.jsonl` — nhật ký từng dòng đầu vào, kèm mẫu gốc, trạng thái, lý do, bằng chứng và annotation benchmark.
  - `llm_finetuning_serving/data_processing/sft_dataset_rejected.jsonl` — 3 mẫu REJECT kèm lý do.
  - `llm_finetuning_serving/data_processing/sft_dataset_review.jsonl` — 45 mẫu REVIEW kèm lý do.
  - `llm_finetuning_serving/data_processing/sft_dedup_candidates.csv` — toàn bộ 658 cặp ứng viên, điểm similarity, khác biệt metadata và quyết định.
  - `docs/sft_data_quality_audit_report.md` — báo cáo kết quả, phương pháp, giới hạn, cấu hình và SHA-256.
  - `tests/test_sft_quality_audit.py` — kiểm thử các gate, dedup, bảo vệ đầu vào và tính tái lập.
* **Tiêu chí hoàn thành**:
  - [x] Kiểm tra toàn bộ dataset và phân loại đủ 2.500 mẫu; chỉ PASS được đưa vào clean.
  - [x] 100% mẫu clean đủ ba phần có nội dung, căn cứ khớp corpus và không có dấu hiệu truncated theo các gate đã triển khai.
  - [x] Cách ly 3 mẫu REJECT và 45 mẫu REVIEW; không sửa/xóa mẫu trong dataset gốc.
  - [x] Triển khai exact/Jaccard dedup, lưu mọi cặp ứng viên và không loại nhầm chỉ vì chung Điều luật.
  - [x] Tạo đủ sáu tệp đầu ra, hoàn thành kiểm thử và kiểm chứng tính tái lập; giữ nguyên hash dataset gốc, corpus, benchmark và PRE-AUDIT.
* **Phạm vi chuyển giao**: PASS xác nhận chất lượng kỹ thuật cho đọc bản chụp corpus; `legal_validity=not_independently_verified` và `current_law_eligible=false` được giữ nguyên. Chưa chứng nhận pháp luật hiện hành hoặc chuyên gia đã duyệt toàn bộ. Task 5.5 cần dùng tập clean, xử lý nhóm chung nguồn/component/phiên bản và cụm trùng trước khi chia tập; tokenizer/chat template và giới hạn token của model đích cần kiểm tra trước huấn luyện.

### Task 5.5: Phân chia tập dữ liệu huấn luyện (`sft_train.jsonl` và `sft_val.jsonl`)
* **Trạng thái**: Đã hoàn thành ngày 02/11/2026; phân tầng theo domain và giữ nguyên nhóm nguồn/cụm gần trùng để kiểm soát leakage.
* **Nhiệm vụ**: Chia toàn bộ **2.452 mẫu PASS** trong `sft_dataset_clean.jsonl` thành Train/Validation gần 88/12; không sử dụng mẫu REVIEW/REJECT, không thêm/bớt mẫu hoặc sửa nội dung và metadata.
* **Chi tiết kỹ thuật**:
  - Xác nhận trường phân tầng là `metadata.domain`, giữ nguyên ba nhãn `labor / education / housing`; seed cố định **42**.
  - Đối chiếu từng ID và toàn bộ object với phân hoạch PASS trong nhật ký Task 5.4; kiểm hash clean/audit/CSV theo báo cáo Task 5.4 trước khi chia.
  - Union-find giữ các mẫu cùng `source_record_id` và cùng Điều/component/phiên bản nguồn trong một tập; gom thêm exact duplicate và các cặp Jaccard shingle 5 token ≥ 0,85 ở output/evidence/quote hoặc có bằng chứng từ CSV Task 5.4. Chỉ gom để chia tập, không xóa mẫu khác tình huống/ngữ cảnh.
  - Dùng group-aware stratified split: xáo thứ tự nhóm theo seed, chọn nguyên nhóm bằng subset-sum và xử lý nhóm đa domain. Làm tròn quota tổng validation, rồi phân bổ theo Hamilton/largest remainder; ưu tiên giữ nhóm và báo cáo sai lệch nếu không khớp quota.
  - Từ **1.112 nhóm nguồn** thu được **1.084 nhóm cuối**, nhóm lớn nhất **42 mẫu**; giữ cùng tập **135 cặp gần trùng** theo chính sách đã chọn. Cặp chỉ giống citation/template câu hỏi được thống kê riêng, không tự coi là bản sao.
* **Kết quả phân chia**:
  - **Train: 2.158 mẫu (88,009788%)**; **Validation: 294 mẫu (11,990212%)**; sử dụng đủ 2.452 mẫu PASS.
  - `labor`: **731 Train / 99 Validation** trên tổng 830 mẫu.
  - `education`: **387 Train / 53 Validation** trên tổng 440 mẫu.
  - `housing`: **1.040 Train / 142 Validation** trên tổng 1.182 mẫu.
  - Đạt đúng quota nguyên của cả ba domain; sai lệch tỷ lệ 88/12 chỉ do làm tròn. Không bổ sung mẫu để đạt khoảng số lượng cũ.
  - **0** sample_id, exact duplicate câu hỏi–đáp án, nhóm source_record_id/Điều-phiên bản hoặc cặp gần trùng bắt buộc bị cắt giữa hai tập. Kiểm Jaccard độc lập trên hai tệp đã xuất không phát hiện cặp output/evidence/quote đạt ngưỡng ≥ 0,85 qua hai tập.
  - **142 tests passed** cho Task 5.5 và regression Task 5.3/5.4; chạy lại seed 42 với `PYTHONHASHSEED=19` tạo Train, Validation và báo cáo giống hệt từng byte.
* **Output**:
  - `llm_finetuning_serving/data_processing/split_sft_dataset.py` — script chia tập có kiểm tra PASS, nhóm nguồn, leakage và bảo vệ đầu vào.
  - `llm_finetuning_serving/data_processing/sft_train.jsonl` — 2.158 mẫu Train.
  - `llm_finetuning_serving/data_processing/sft_val.jsonl` — 294 mẫu Validation.
  - `docs/sft_split_report.md` — phân bố domain, phương pháp/ngưỡng, kiểm tra leakage, hash và assignment của toàn bộ nhóm.
  - `tests/test_sft_split.py` — kiểm thử quota, nhóm nguồn/cụm trùng, bảo toàn schema/metadata, tính tái lập và xử lý trường hợp không thể khớp quota.
* **Tiêu chí hoàn thành**:
  - [x] Có đủ hai tệp JSONL UTF-8 hợp lệ, không có dòng rỗng; dùng đúng và đủ toàn bộ 2.452 mẫu PASS.
  - [x] Phân chia gần 88/12 và phân tầng đúng cả ba domain, không cắt nhóm nguồn hoặc các cặp gần trùng theo chính sách đã công bố.
  - [x] Bảo toàn schema, metadata, instruction/input/output và bytes nội dung từng dòng JSON gốc.
  - [x] Có báo cáo phân chia, toàn bộ test liên quan PASS; cùng seed tái lập được kết quả và khác seed có thể chọn nhóm khác.
  - [x] Kiểm hash trước/sau xác nhận dataset gốc/clean, các file Task 5.4, benchmark và corpus không thay đổi.
* **Giới hạn**: Các văn bản `law_id` vẫn có thể xuất hiện ở cả hai tập; chống leakage áp dụng ở cấp Điều/component/phiên bản và các cụm nội dung đã kiểm tra, chưa chứng nhận độc lập hoàn toàn về ngữ nghĩa hoặc luật chưa thấy. Giữ nguyên phạm vi bản chụp corpus và trạng thái chưa xác minh pháp luật hiện hành. Chưa fine-tuning, cấu hình LoRA/QLoRA, tải model hoặc triển khai Task 5.6.

---

## 🟢 GIAI ĐOẠN 6: HYBRID RAG RETRIEVAL ENGINE & VECTOR DATABASE

### Task 6.1: Cấu hình Qdrant Vector Collection (`backend/src/vectorize.py`) [x] (ĐÃ HOÀN THÀNH)
* **Nhiệm vụ**: Thiết lập Collection trên Qdrant tối ưu cho Dense Vector Search và Payload Filtering.
* **Chi tiết kỹ thuật**:
  - Tên collection: `legal_scoped_collection`.
  - Vector configuration: `size=1024` (tương thích BGE-M3), `distance=Distance.COSINE`, `on_disk_payload=True`.
  - Thiết lập Payload Indexes cho các trường: `domain` (Keyword), `law_id` (Keyword), `article_number` (Integer).
* **Output**: Module `vectorize.py` với class `QdrantVectorManager`; tests `tests/test_qdrant_vector_manager.py`; báo cáo `docs/qdrant_collection_report.md`. Tái sử dụng central Settings, hỗ trợ URL/API key, client injection và CLI chỉ đọc.
* **An toàn & idempotence**: Xác minh vector/index thực tế trước khi tạo bổ sung; schema không tương thích báo lỗi migration. Không xóa collection/index, không ghi points, không ghi đè `.env`.
* **Tiêu chí hoàn thành**: Đã tạo và kiểm tra trên Qdrant server v1.9.0 bằng SDK v1.9.2: `legal_scoped_collection`, 1024/COSINE, `on_disk_payload=True`, đủ 3 indexes đúng kiểu, status `green`, 0 points. Chạy lần hai không tạo thêm collection/index. 43 unit tests + 1 integration test và 166 regression tests pass (2026-11-04).

### Task 6.2: Viết script import dữ liệu Embedding (`backend/import_data.py`) [x] (ĐÃ HOÀN THÀNH)

* **Nhiệm vụ đã thực hiện**: Encode dữ liệu `data_pipeline/data/03_chunks/legal_chunks.jsonl` bằng BGE-M3 và import vào collection có sẵn `legal_scoped_collection`; nghiệm thu ngày **06/11/2026**.
* **Đọc và kiểm tra dữ liệu**:
  - Kiểm tra từng dòng JSONL, các trường định danh/nội dung bắt buộc, JSON không hợp lệ, trường JSON trùng và `chunk_id` trùng; thống kê các dòng không hợp lệ.
  - Xác nhận cấu trúc nguồn dùng `chunk_text`; truyền nguyên nội dung này vào encoder, giữ toàn bộ metadata gốc và cấu trúc pháp lý lồng nhau trong payload.
  - Kết quả nguồn: **1.815 chunks hợp lệ, 0 không hợp lệ, 0 `chunk_id` trùng**.
* **Embedding và tạo point**:
  - Dùng `sentence-transformers` với đúng model `BAAI/bge-m3`, cố định revision `5617a9f61b028005a4858fdac845db406aefb181`.
  - Kiểm tra embedding **1024 chiều**, không NaN/Inf, không vector rỗng/zero; chuẩn hóa L2 bằng float32 cho COSINE và chặn việc cắt nội dung âm thầm khi vượt giới hạn model.
  - Batch size mặc định lấy từ Settings (32), cho phép cấu hình; có `tqdm` và log theo batch. Sắp batch theo độ dài để giảm padding, không sửa nội dung hoặc thứ tự trong file nguồn.
  - Point ID là **UUIDv5 ổn định từ `chunk_id`**, độc lập với thứ tự dữ liệu/batch size; phát hiện xung đột với point có metadata không cùng `chunk_id` trước khi ghi.
* **Upload, retry và resume**:
  - Tái sử dụng **Settings và `QdrantVectorManager`**; chỉ đọc/xác minh schema collection và ba payload index trước import, không tạo lại hoặc thay đổi cấu hình Task 6.1.
  - Batch upsert với `wait=True`; retry lỗi kết nối/HTTP tạm thời bằng exponential backoff có giới hạn.
  - Cache SQLite tại `backend/.import_cache/bge_m3.sqlite3`, có checksum và khóa độc quyền; key gồm text, model revision, dtype và normalization. Cache được git ignore.
  - Lưu embedding trước upload; chỉ checkpoint sau khi Qdrant trả **COMPLETED** và point được đọc lại khớp đầy đủ payload/vector. Khi resume, xác minh server thay vì tin hoàn toàn checkpoint cũ.
  - Đối soát bằng count chính xác: `points_before + valid_chunks - existing_input_points_before`; không xóa các point ngoài dữ liệu đầu vào.
* **Kết quả import và kiểm chứng trên server thật**:
  - Qdrant server **v1.9.0**; lượt nghiệm thu dùng **CPU FP32, batch 16**, encode và xác minh đủ **1.815 vector/point**, **114 batch thành công, 0 thất bại**, thời gian **913,643 giây**.
  - Trước lượt nghiệm thu đã có **451 point** từ các lượt thử/resume cùng nguồn; count sau import: **451 + 1.815 − 451 = 1.815**.
  - Quét độc lập toàn bộ collection: **0 ID thiếu/lạ/trùng**; toàn bộ payload/text khớp nguồn, vector đúng 1024 chiều và hợp lệ. Lưu thêm kết quả 8 mẫu ngẫu nhiên và một mẫu phụ lục.
  - Chạy lại cả importer và CLI với batch 32: **1.815 cache hits, 0 encode mới, 0 upsert**, **57 batch thành công**, count giữ nguyên **1.815 → 1.815**; CLI hoàn tất trong **2,549 giây**.
  - Dấu vết HTTP của lượt kiểm chứng chạy lại không có thao tác ghi/xóa; không load Torch/model khi cache đầy đủ.
* **Kiểm thử và điều chỉnh dependencies**:
  - `tests/test_import_data.py` bao phủ đọc JSONL, thiếu trường/trùng ID, dimension/NaN/Inf/norm, UUID và payload, batch upload, retry, resume, acknowledgement/read-back, cache hỏng/khóa cache, count mismatch, nguồn thay đổi và chống ghi đè nguồn; kiểm tra chạy lại cùng importer và chạy shell/Python từ thư mục khác.
  - **94 unit tests + 2 integration tests = 96 PASS** cho importer và Task 6.1; **166 regression tests PASS** cho SFT/chunking; tổng **262 PASS**.
  - Kiểm chứng thêm trên **Python 3.11 / Torch 2.4.1 / sentence-transformers 3.1.1 / Transformers 4.45.2 / NumPy 1.26.4 / HTTPX 0.27.2**: 96 tests PASS và encode một chunk nguồn thật thành vector `(1, 1024)` hợp lệ.
  - Bổ sung `portalocker` cho khóa cache và nâng minimum `sentence-transformers` lên 3.1.1 để hỗ trợ API sử dụng trong importer; giữ các bounds còn lại.
* **Output đã tạo**:
  - `backend/import_data.py`, `backend/import_data.sh` (hỗ trợ chọn interpreter bằng `PYTHON_BIN`), `tests/test_import_data.py`.
  - `docs/qdrant_import_report.md` và `docs/qdrant_import_report.json`: báo cáo cùng số liệu lượt import.
  - `docs/qdrant_import_verification.json`: quét toàn bộ point, mẫu kiểm tra, HTTP trace và kết quả CLI chạy lại.
  - `docs/qdrant_import_compatibility.json`: kết quả embedding thật trên môi trường dependency khai báo.
* **Bảo vệ dữ liệu và giới hạn đã ghi nhận**:
  - Đối chiếu SHA-256 xác nhận nguồn JSONL, `.env`, benchmark/SFT artifacts, DOCX và code/config Task 6.1 giữ nguyên; không xóa collection/index/point, không triển khai Task 6.3–6.5.
  - Giữ nguyên **52 nhãn phụ lục dạng chuỗi** trong `article_number`; Integer index hiện tại không hỗ trợ lọc số cho các nhãn này. Không ép kiểu hoặc tự sửa metadata pháp lý.
  - Đã xử lý sai lệch làm tròn FP16 bằng chuẩn hóa float32 và thêm regression test. Sau thử nghiệm tài nguyên trên máy 8 GB RAM, bộ vector nghiệm thu cuối dùng hoàn toàn **FP32**; cache phân biệt các precision.
* **Tiêu chí hoàn thành**: [x] Toàn bộ chunks hợp lệ đã encode/import; [x] vector/payload được xác minh đầy đủ trên Qdrant thật; [x] đối soát count và chạy lại an toàn; [x] kiểm thử liên quan PASS, có báo cáo và dữ liệu gốc không đổi.

### Task 6.3: Cài đặt BM25 Lexical Index với bộ tách từ tiếng Việt (`backend/src/search.py`)
* **Trạng thái**: ✅ **DONE — nghiệm thu ngày 08/11/2026**.
* **Dữ liệu và index thực tế**:
  - Build `BM25Okapi(k1=1.5, b=0.75, epsilon=0.25)` trên **1.815/1.815 chunks hợp lệ**, 0 dòng lỗi, 0 ID trùng; đọc đúng `chunk_text` và giữ toàn bộ metadata nguồn, kể cả 52 nhãn phụ lục dạng chuỗi.
  - Artifact `backend/data/bm25_index.json.gz`: **1.899.119 bytes**; build 2,948 giây, save 1,139 giây, load/validate 0,673 giây trong process đã import thư viện. Đã thêm `.gitignore`; không commit artifact sinh tự động.
* **Tokenizer và API đã triển khai**:
  - Dùng PyVi; giữ dấu, số hiệu, số tiền và từ phủ định; kết hợp compound/âm tiết có kiểm soát TF. Anchor Điều/Khoản/Điểm và metadata chỉ bổ sung một lần; không tự suy diễn quan hệ điểm → khoản từ các mảng ID.
  - `bm25_search(query: str, top_k: int = 15) -> list[SearchResult]`; kết quả có ID, `chunk_text`, raw BM25 score và bản sao đầy đủ metadata. Corpus không bị sửa; query rỗng/top-k không dương trả `[]`; ties theo `chunk_id`, loại NaN/Inf.
  - Query chỉ gồm căn cứ được lọc theo văn bản/điều/khoản của chính chunk; query tự nhiên vẫn cho phép cross-reference. Xếp hạng theo raw BM25, không cộng điểm/rerank.
* **Lưu/load và chống index cũ**:
  - JSON nén chứa đầy đủ state BM25, tokenized corpus, documents, tokenizer/model-resource fingerprints, params, phiên bản và thời điểm build; load không retokenize/refit.
  - Kiểm tra SHA-256 nguồn lúc build/save/load/search; chặn artifact lỗi/thiếu/không tương thích; atomic save giữ file cũ nếu lỗi trước replace. Không âm thầm dùng index cũ hoặc rebuild.
* **Kết quả kiểm chứng**:
  - Đủ **7 query bắt buộc** trên corpus thật, đối chiếu nội dung và metadata; build/load/API công khai trả kết quả giống nhau.
  - `Điều 115`: 6 chunks/5 văn bản; `Điều 20`: 12 chunks/9 văn bản; `Khoản 2 Điều 20`: 8 chunks/8 văn bản. Số hiệu giúp phân biệt khi nhiều luật có cùng số điều.
  - `tiền đặt cọc`: top 1 là **Điều 328, 91/2015/QH13**; `học phí đại học`: top 1 là **Điều 11, 81/2021/NĐ-CP**; `hợp đồng lao động`: top 1 là Điều 22 Bộ luật Lao động; query `45/2019/QH14` trả đúng số hiệu.
  - **171 tests PASS, 2 SKIPPED**: 77 tests BM25 gồm corpus thật và 94 regression tests Task 6.1–6.2. Hai tests live Qdrant opt-in không bật; không tuyên bố live integration PASS.
* **Output**: `backend/src/search.py`, `tests/test_bm25_search.py`, artifact đã build, `docs/bm25_search_report.md`, `docs/bm25_search_verification.json`; dependency đã được khai báo nên không thêm thư viện vào requirements.
* **Bảo toàn và giới hạn**:
  - Đối chiếu 703 file baseline: chỉ `.gitignore` và Task 6.3 trong `TODO.md` thay đổi; 701 file cũ còn lại giữ nguyên. Không sửa chunks/metadata/code hoặc báo cáo Task 6.1–6.2, không gọi Qdrant hoặc chạy embedding.
  - Lexical có thể khớp một phần từ; không suy luận hiệu lực hoặc ngữ nghĩa pháp luật. Chưa triển khai Hybrid Search/Reranker của Task 6.4–6.5.
* **Tiêu chí hoàn thành**: [x] Toàn bộ corpus; [x] tokenizer pháp lý; [x] API và metadata; [x] serialization/load/fingerprint; [x] kiểm thử và query thật PASS; [x] bảo toàn Task 6.1–6.2 và có báo cáo.

### Task 6.4: Cài đặt thuật toán Hybrid Search (Reciprocal Rank Fusion - RRF)
* **Trạng thái**: ✅ **DONE — nghiệm thu ngày 10/11/2026**. Viết lại bản tổng kết ngày **11/11/2026**; số liệu bên dưới thuộc lượt kiểm chứng ngày 10/11, không phải một lượt chạy test mới.
* **Mục tiêu đã thực hiện**: Kết hợp tìm kiếm theo nghĩa bằng BGE-M3/Qdrant và tìm kiếm từ khóa BM25, hợp nhất thứ hạng để trả tối đa 15 chunks pháp luật.
* **Các chức năng đã làm trong `backend/src/search.py`**:
  - **Dense Search**: thêm `dense_search()` lấy tối đa 20 kết quả từ collection có sẵn `legal_scoped_collection`. Tái sử dụng `QdrantVectorManager` và loader/model revision Task 6.2; chỉ chuyển **câu hỏi** thành vector 1024 chiều, chuẩn hóa và kiểm tra NaN/Inf/giới hạn độ dài. Truy vấn exact chỉ đọc dữ liệu.
  - **BM25**: dùng lại index Task 6.3 để lấy tối đa 20 kết quả. Thêm lọc domain trước scoring/top-k, giữ nguyên tokenizer, IDF và ánh xạ document → chunk; cả bảy query cũ giữ nguyên IDs/scores khi không lọc domain.
  - **RRF**: thêm `reciprocal_rank_fusion()`, merge duy nhất bằng `chunk_id`, rank bắt đầu từ 1, `k=60`. Công thức là tổng `1/(60 + rank)` của các nhánh có chứa chunk. Ví dụ rank Dense 2 và BM25 5: `1/62 + 1/65 = 0.0315136476426799`.
  - **Hybrid API/CLI**: thêm `hybrid_search(query, domain=None, top_k=15)` và `HybridSearchResult` kế thừa `SearchResult`; kết quả có nội dung, metadata gốc, rank/score từng nhánh và RRF score. Trả tối đa 15, hòa điểm theo `chunk_id`.
  - **Domain**: áp dụng cùng bộ lọc cho Qdrant và BM25, dùng đúng giá trị nguồn `labor`, `education`, `housing`. Không hardcode alias; domain không tồn tại cho kết quả rỗng ở cả hai nhánh.
  - **Trùng lặp và metadata**: mỗi ID chỉ đóng góp một lần trong mỗi nhánh, giữ rank xuất hiện đầu; chunk chỉ có một nhánh vẫn tham gia fusion. Đối chiếu đầy đủ metadata với nguồn chuẩn; metadata xung đột hoặc chunk không thuộc nguồn gây lỗi thay vì tự ghi đè.
  - **Lỗi và logging**: xử lý query rỗng, top-k không dương, source cũ và lỗi truy xuất; lỗi một nhánh được báo rõ, không trả kết quả thiếu nhánh như thể hybrid thành công. Log query fingerprint, số lượng/overlap/top scores; không log toàn bộ query riêng tư hoặc secret.
* **Môi trường và file khoảng 2 GB đã tải**:
  - Đã tạo môi trường Python riêng `/tmp/legal_task64_venv` để kiểm thử: Python 3.11.15, Torch 2.4.1, sentence-transformers 3.1.1, Transformers 4.45.2, NumPy 1.26.4 và các thư viện retrieval đã khai báo. Không sửa requirements của dự án.
  - Cache BGE-M3 lúc bắt đầu chỉ có tokenizer, thiếu cấu hình và trọng số. Đã tải bổ sung **trọng số mô hình `BAAI/bge-m3`** đúng revision `5617a9f61b028005a4858fdac845db406aefb181`, dùng để tạo vector cho câu hỏi.
  - File `pytorch_model.bin` có **2.271.145.830 bytes ≈ 2,27 GB (2,12 GiB)**. Đây là kích thước riêng file trọng số trên ổ đĩa; thư viện/config/tokenizer chiếm thêm dung lượng. Con số này không phải số RAM đo được khi chạy.
  - File nằm trong cache ngoài repository: `~/.cache/huggingface/hub/models--BAAI--bge-m3/snapshots/5617a9f61b028005a4858fdac845db406aefb181/pytorch_model.bin` (snapshot liên kết tới blob cache). Không commit trọng số vào Git. Khi cache còn đầy đủ, các lần chạy sau tái sử dụng model local, không cần tải lại file này; xóa cache sẽ cần khôi phục trước khi Dense/Hybrid mặc định chạy offline.
  - Dữ liệu pháp luật đã có vector trong Qdrant từ Task 6.2. Task 6.4 tải model để đưa **câu hỏi mới vào cùng không gian vector**, không huấn luyện/fine-tune hoặc encode lại 1.815 chunks. Thêm kiểm tra CLS pooling để chặn fallback sai khi cache thiếu file.
  - Phát hiện Settings chọn tên collection cũ; adapter dùng lại hằng `COLLECTION` Task 6.2 là `legal_scoped_collection`, giữ nguyên `.env` và Settings.
* **Kết quả kiểm thử và chạy thật ngày 10/11/2026**:
  - **226 PASS, 2 SKIPPED**: 54 unit tests Hybrid/RRF, 1 integration Hybrid với **Qdrant thật + BGE-M3 thật**, 77 regression BM25 và 94 regression Task 6.1–6.2. Hai live tests cũ ensure/import không bật; không tính là PASS.
  - Chạy **7 trường hợp**: không domain, các domain thực tế, query Điều/Khoản và domain không tồn tại. Kiểm tra **299/299 rows** giữ metadata, **203/203 rows** có filter đúng domain, **90/90 final scores** đúng RRF; không ID trùng trong mỗi danh sách cuối.
  - Ví dụ `hợp đồng lao động`, domain `labor`: **Dense 20 + BM25 20 → 7 chunks chung → 33 ứng viên → 15 kết quả**. Top 1 `labor_45_2019_qh14_art20`, Dense rank 4, BM25 rank 2, RRF `0.031754032258064516`.
  - CLI chạy process riêng khớp toàn bộ top 15 của API. Đã quét **1.815 ID/payload/vector** trước/sau integration và sau CLI: giữ nguyên hoàn toàn; vector 1024/COSINE, ba payload indexes đúng kiểu. HTTP trace chỉ có GET và POST search/scroll/count.
* **Các file đã tạo/chỉnh sửa trong Task 6.4**:
  - Chỉnh sửa `backend/src/search.py` và phần Task 6.4 trong `TODO.md`.
  - Tạo `tests/test_hybrid_search.py`, `docs/hybrid_search_rrf_report.md`, `docs/hybrid_search_rrf_verification.json`.
  - Chạy thử từ repository root với Python đã cài dependency: `python -m backend.src.search hybrid 'hợp đồng lao động' --domain labor`.
* **Bảo toàn và giới hạn**:
  - Lượt nghiệm thu đối chiếu 708 file baseline: chỉ `search.py` và Task 6.4 trong `TODO.md` thay đổi; 706 file cũ còn lại giữ nguyên. Không rebuild BM25, không sửa dataset/tokenizer/chunking/chunk_id, không ghi/xóa points hoặc collection Qdrant.
  - RRF có thể giữ dense-only result thuộc Điều khác query; chưa đo Recall@k/nDCG và chưa triển khai reranker Task 6.5. Không kết luận chất lượng pháp lý chỉ từ số lượng kết quả; chi tiết trong báo cáo nghiệm thu.
* **Tiêu chí hoàn thành**: [x] Dense/BM25 thật; [x] RRF/rank/merge đúng; [x] domain/metadata nhất quán; [x] empty/duplicate/failure/ties/top-15; [x] unit/integration/regression/CLI PASS; [x] bảo toàn dữ liệu và báo cáo nghiệm thu.

### Task 6.5: Tích hợp Cross-Encoder Reranker (`backend/src/rerank.py`)
* **Trạng thái ngày 11/11/2026**: **Đã triển khai và kiểm chứng chức năng; CHƯA DONE toàn bộ vì mục tiêu ≤100 ms/15 cặp chưa đạt**. Không fine-tune model.
* **Module/API đã triển khai**:
  - `LegalReranker(model_name="BAAI/bge-reranker-base", device=None, batch_size=8)` nhận trực tiếp tối đa 15 `HybridSearchResult`, chấm cặp `(query, chunk_text)` và trả tối đa 5 kết quả (`top_k=3` để lấy 3).
  - `RerankedSearchResult` kế thừa schema hiện có, giữ nguyên ID/text/metadata, RRF score và ranks/raw scores từng nhánh. Thêm `rerank_score`, `rerank_rank`, `rrf_rank` và thông tin truncation. `rerank_score` là **raw logit**, không phải xác suất; không softmax hoặc ghi đè RRF.
  - Load model một lần cho mỗi instance, dùng lại cache; float32, eval/inference mode, không gradients, hỗ trợ batch và CPU/CUDA/MPS theo thiết bị thực tế. Lỗi model/device/memory được báo rõ, không tự đổi model hoặc trả kết quả một phần.
  - Xử lý query/candidates rỗng, top-k, thiếu ID/text, trùng ID, metadata conflict, NaN/Inf. Trùng hoàn toàn giữ lần đầu và chấm một lần; ties theo thứ hạng RRF cũ rồi `chunk_id`. Query/secret không được ghi nguyên văn vào log.
* **Model/cache và truncation**:
  - Model base thật: revision **`2cfc18c9415c912f9d8155881c133215df768a70`**. Đã tải thêm **1.112.206.140 bytes ≈1,11 GB** trọng số safetensors cùng config/tokenizer vào Hugging Face cache ngoài repository; không upload dữ liệu/model, không encode lại corpus.
  - Giới hạn chuẩn **512 token/cặp**. Giữ query, chỉ cắt đuôi document phục vụ inference; log và lưu số token trước/sau cho từng cặp. Có chế độ `truncation_policy="error"` để từ chối mọi cặp bị cắt. Text/metadata trả về vẫn nguyên bản.
  - Trong 9 query có **34/135 cặp bị cắt**, cặp dài nhất 798 token. Top 1 query học phí cũng bị cắt; chưa loại trừ rủi ro mất căn cứ ở đuôi.
  - API hỗ trợ chọn large tường minh và đã pin revision; chưa tải/chạy large trên máy 8 GiB dùng chung RAM/GPU. Không có số liệu so sánh large; đây là thử nghiệm tùy chọn.
* **Kiểm chứng truy xuất/pháp lý thực tế**:
  - Lấy **15 candidates/query** từ Hybrid thật cho 7 query bắt buộc, thêm 2 query có số hiệu; dùng domain `labor`, `education`, `housing`.
  - Chạy base trên **CPU và MPS Apple M2**: 135 cặp/thiết bị, cùng thứ tự top 5 ở 9/9 query; **90/90 output rows** giữ metadata/text/RRF. Raw logits khác tối đa khoảng `2.24e-05` giữa thiết bị.
  - Với 5 query có anchor Điều/Khoản/số hiệu: top 1 khớp anchor từ **3/5 lên 5/5**, gồm 2 cải thiện khi bổ sung số hiệu. Đây là kiểm tra anchor của các ví dụ, không phải accuracy pháp lý hoặc Recall@k.
  - Có suy giảm ở danh sách: query `Khoản 2 Điều 20` đưa một chunk phụ lục không khớp Điều lên hạng 2, trên Điều 20 Bộ luật Lao động ở hạng 3; Điều 20 Nghị định 145 rơi khỏi top 5. Không hardcode đáp án hoặc sửa điểm để che lỗi.
* **Benchmark thực tế — chưa đạt mục tiêu**:
  - Máy **Apple M2, RAM 8 GiB**, không CUDA. Đo tuần tự CPU/MPS, float32, đủ 15 candidates, max_length 512, batch 1/4/8; mỗi cấu hình 1 warm-up + 5 lượt đo. Tách load/preparation/inference/sort/total.
  - Load từ cache: CPU **1,196 s**, MPS **6,546 s**. Không tính load vào warm rerank latency.
  - Tốt nhất **MPS batch 1**: mean **755,90 ms**, p50 **756,65 ms**, p95 **762,85 ms**. CPU batch 1: mean **1.910,04 ms**, p50 **1.880,49 ms**, p95 **1.984,28 ms**. Batch 4/8 cũng chưa đạt; bảng và samples đầy đủ trong báo cáo/JSON.
  - Không giảm số candidates hoặc max_length để ép số đo; chưa thể nghiệm thu ≤100 ms trên thiết bị này. Chưa đo chất lượng trên benchmark pháp luật có nhãn quy mô lớn.
* **Tests và bảo toàn**:
  - **280 PASS, 2 SKIPPED**: 53 unit reranker + 1 integration reranker model thật, 55 tests Hybrid gồm live integration, 77 regression BM25 và 94 regression Task 6.1–6.2. Hai live tests cũ ensure/import không bật; không tính là PASS.
  - CLI `Hybrid → rerank` chạy thật, top 5 khớp benchmark; quét **1.815 ID/payload/vector** trước/sau capture và CLI giữ nguyên. Nguồn/index hashes khớp Task 6.4.
  - Snapshot 711 file: chỉ sửa thêm Task 6.5 trong TODO, 710 file cũ khác giữ nguyên. Bảo toàn cả phần Task 6.4 người dùng vừa yêu cầu viết lại, code/config/data Task 6.1–6.4, `.env`, RRF/domain/tokenizer và BM25 artifact. Không generation, re-embed hoặc rebuild.
* **Output**: `backend/src/rerank.py`, `backend/benchmark_reranker.py`, `tests/test_legal_reranker.py`, `docs/legal_reranker_report.md`, `docs/legal_reranker_verification.json`. Dependencies đã đủ nên không sửa requirements.
* **Chạy thử**: `python -m backend.src.rerank 'hợp đồng lao động' --domain labor --device mps --batch-size 1` (dùng `cpu` khi không có MPS; cache model phải đầy đủ).
* **Tiêu chí nghiệm thu**: [x] Model thật và API; [x] giữ metadata/RRF; [x] batch/empty/duplicate/ties/errors; [x] query pháp lý/top-5 và benchmark thực tế; [x] unit/integration/regression/CLI PASS; [x] bảo toàn dữ liệu/báo cáo; [ ] **≤100 ms/15 cặp**. Không tuyên bố luôn đưa căn cứ đúng lên top 1 từ raw score.

---

## 🟢 GIAI ĐOẠN 7: FINE-TUNING SLM VỚI UNSLOTH / LORA & THỬ NGHIỆM GEMMA / PERSONAS

> **Cập nhật kế hoạch 17/11/2026**: Dự án đang thực hiện Phase 7. Repo đã có 2.158 mẫu SFT Train và 294 mẫu Validation; Task 7.1 và Task 7.2 đã hoàn thành xuất sắc (audit dữ liệu, áp dụng approved policy loại 124 mẫu dài giữ 2.328 mẫu sạch không cắt cụt, xây dựng pipeline QLoRA và notebook Colab 10 cells sẵn sàng); sẵn sàng thực hiện huấn luyện và theo dõi loss ở Task 7.3. Các task thử nghiệm mở rộng 7.6–7.9 (Gemma / Personas) sẵn sàng đối chứng.
>
> **Thứ tự thực hiện**: 7.1 → 7.6 (kiểm tra môi trường và thử Gemma instruction-tuned với RAG trước fine-tuning); 7.2 → 7.3 → 7.4 → 7.5 cho baseline hiện tại. Nhánh dữ liệu: 7.7 → 7.8 → 7.9. Đánh giá tổng hợp ở Task 9.5; thử RAG độc lập có thể gọi trực tiếp search/rerank, không phải chờ giao diện Phase 8. Lựa chọn thay mô hình chính dựa trên kết quả đo, không mặc định Gemma tốt hơn.

### Task 7.1: Thiết lập môi trường huấn luyện Unsloth trên GPU (Colab/Server)
* **Nhiệm vụ**: Cấu hình môi trường tăng tốc huấn luyện với Unsloth FastLanguageModel (giảm 80% VRAM, tăng 2x tốc độ).
* **Chi tiết kỹ thuật**:
  - Cài đặt `unsloth`, `torch` (CUDA compatible), `xformers` / `triton`.
  - Kiểm tra GPU VRAM (phù hợp chạy trên GPU 16GB như T4/A10G/RTX 3090).
* **Output**: Notebook / Script kiểm tra môi trường huấn luyện.
* **Tiêu chí hoàn thành**: Khởi tạo được `FastLanguageModel.from_pretrained` với chế độ `load_in_4bit=True`.

### Task 7.2: Audit SFT, approved overlength policy & QLoRA GPU dry run [x] (ĐÃ HOÀN THÀNH)
* **Trạng thái**: ✅ **ĐÃ HOÀN THÀNH (Nghiệm thu ngày 17/11/2026)**.
* **Nhiệm vụ**: Audit toàn diện độ dài token trên tập SFT với chat template thực tế, áp dụng chính sách loại trừ mẫu dài quá 2.048 tokens được phê duyệt và thiết lập pipeline QLoRA/GPU dry run hoàn chỉnh trên Colab.
* **Chi tiết kỹ thuật & Kết quả thực nghiệm**:
  - **Audit token & Chat template**: Đọc đủ 2.158 train / 294 validation với đúng tokenizer `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` (revision cố định `2672b588...`), chat template chuẩn và `max_seq_length = 2048`.
  - **Chính sách Overlength được phê duyệt (`--exclude-overlength`)**: Lựa chọn an toàn **2.042 mẫu train** và **286 mẫu validation** (tổng **2.328 mẫu**); tạm loại 124 mẫu dài (> 2.048 tokens gồm 116 train + 8 val). Không cắt cụt (zero truncation), không làm mất đáp án tư vấn; bảo toàn nguyên vẹn 100% hash dữ liệu nguồn `sft_train.jsonl` và `sft_val.jsonl`.
  - **Dataset Manifest**: Xuất `outputs/task72/approved_run/dataset_manifest.json` lưu vết chi tiết source hashes, approved policy, selected/excluded IDs, token counts, lý do loại và `selection_sha256 = f8fc69ea2918ff94b1b34374bf66b9c8f884295a8c2b4f17c9a0c7766da90488`. Tính toán xác định (deterministic), tái lập 100% qua các lần chạy CLI.
  - **Định dạng nhãn & Chống rò rỉ (Leakage)**: Kiểm tra toàn bộ assistant-only labels (masking `-100` cho system/user prompt/header), EOS token và padding dynamic. Giữ tách biệt tuyệt đối nguồn Train/Val, 0 exact/near duplicate token sequences mới.
  - **Pipeline QLoRA & Preflight**: Script `llm_finetuning_serving/finetune/train_llama.py` với cấu hình QLoRA 4-bit (`r = 16`, `lora_alpha = 32`, `dropout = 0`, 7 target projection modules `q, k, v, o, gate, up, down`, optimizer `adamw_8bit`, `lr = 2e-4`, `batch_size = 2`, `grad_accum = 4`, `epochs = 3`, cosine schedule, Unsloth checkpointing).
  - **Notebook Google Colab**: `notebooks/Task_7_2_QLoRA_Finetuning.ipynb` gồm 10 code cells hoàn chỉnh, tích hợp sẵn kiểm tra môi trường CUDA/T4, preflight, audit dữ liệu và dry run an toàn.
  - **Kiểm thử tự động**: Đạt **204/204 SFT unit tests PASS** (100%), regression tests Task 6.1–6.5 đạt **391 PASS / 6 SKIP**. Toàn bộ mã nguồn và dữ liệu Task 6 giữ nguyên vẹn.
* **Output**:
  - `llm_finetuning_serving/finetune/train_llama.py` (Script cấu hình và điều phối huấn luyện QLoRA).
  - `llm_finetuning_serving/finetune/data_preprocessing.py`, `dataset_audit.py`, `dataset_manifest.py`, `training_config.py`.
  - `notebooks/Task_7_2_QLoRA_Finetuning.ipynb` (Notebook huấn luyện Colab 10 cells).
  - `docs/task72_dataset_audit_report.md` & `docs/task72_overlength_policy.json`.
  - `docs/task72_gpu_dry_run_report.md` & `docs/task72_gpu_dry_run_verification.json`.
  - `docs/task72_training_readiness.md` & `docs/task72_verification.json`.
  - `tests/test_sft_approved_policy.py`, `tests/test_sft_preprocessing.py`, `tests/test_sft_training_config.py`.
* **Tiêu chí hoàn thành**:
  - [x] Đã hoàn thành audit 2.452 mẫu SFT với tokenizer và chat template thực tế của Qwen2.5-3B.
  - [x] Đã áp dụng chính sách `--exclude-overlength` loại bỏ an toàn 124 mẫu quá 2.048 tokens, giữ 2.328 mẫu sạch không bị cắt cụt.
  - [x] Bảo toàn nguyên vẹn mã băm SHA-256 của các tệp dữ liệu nguồn Train/Val và corpus pháp luật.
  - [x] Xuất manifest dữ liệu độc lập với chữ ký xác thực SHA-256 tái lập 100%.
  - [x] Xây dựng hoàn chỉnh script `train_llama.py`, module preflight và notebook Colab 10 cells.
  - [x] Toàn bộ 204 unit tests SFT và 391 regression tests Task 6 đều PASS. Sẵn sàng chuyển giao sang Task 7.3.

### Task 7.3: Theo dõi hàm mất mát (Loss) và đánh giá trên tập Validation
* **Nhiệm vụ**: Giám sát quá trình hội tụ và kiểm soát hiện tượng overfitting.
* **Chi tiết kỹ thuật**:
  - Ghi log train loss và eval loss sau mỗi 50 steps bằng Wandb hoặc TensorBoard.
  - Đánh giá trên tập `sft_val.jsonl`.
* **Output**: Biểu đồ Loss giảm đều và hội tụ tốt.
* **Tiêu chí hoàn thành**: Eval loss đạt giá trị ổn định, không có dấu hiệu phân kỳ.

### Task 7.4: Merge LoRA weights và xuất mô hình hoàn chỉnh
* **Nhiệm vụ**: Hợp nhất trọng số LoRA adapter vào Base model để sẵn sàng triển khai serving độc lập.
* **Chi tiết kỹ thuật**:
  - Xuất bản 16-bit merged weights bằng `model.save_pretrained_merged("vietnamese-legal-slm-3b", tokenizer)`.
  - Xuất bản định dạng lượng tử hóa `GGUF (Q4_K_M)` để phục vụ chạy CPU/Edge devices nếu cần.
* **Output**: Thư mục mô hình `vietnamese-legal-slm-3b/` hoàn chỉnh.
* **Tiêu chí hoàn thành**: Thư mục chứa đầy đủ `config.json`, `model.safetensors`, `tokenizer.json`.

### Task 7.5: Viết script phục vụ mô hình (`llm_finetuning_serving/serving/serve_model.py`)
* **Nhiệm vụ**: Khởi chạy API Inference tương thích chuẩn OpenAI (`/v1/chat/completions`).
* **Chi tiết kỹ thuật**:
  - Sử dụng vLLM hoặc FastAPI + HuggingFace Pipeline để load mô hình đã merge.
  - Hỗ trợ streaming response (SSE) và token generation speed cao.
* **Output**: Script serving model tại `localhost:8000`.
* **Tiêu chí hoàn thành**: Gửi HTTP POST tới `/v1/chat/completions` nhận về câu trả lời chuẩn xác trong $< 1.5$ giây.

---

### Task 7.6: Kiểm tra khả năng triển khai Gemma 4 và chạy baseline RAG [ ]

* **Nhiệm vụ**: Thử Gemma 4 instruction-tuned làm mô hình sinh câu trả lời, đối chiếu Qwen2.5-3B-Instruct hoặc baseline thực tế được chọn cho Task 7.2.
* **Chi tiết kỹ thuật**:
  - Đọc [model card Gemma 4](https://ai.google.dev/gemma/docs/core/model_card_4?hl=vi); ghi chính xác model ID/revision, giấy phép, tokenizer, chat template và chế độ thinking. Khảo sát E2B/E4B theo GPU thực tế; không suy ra tổng trọng số hoặc VRAM chỉ từ tên biến thể.
  - Tạo môi trường thử nghiệm riêng, kiểm tra phiên bản `torch`, `transformers`, Unsloth/PEFT và backend serving hỗ trợ model; không áp nguyên requirements cũ hoặc target modules Qwen/Llama cho Gemma khi chưa xác minh.
  - Smoke test tải model, sinh tiếng Việt và đọc ngữ cảnh luật; ghi thiết bị, precision/quantization, bộ nhớ, độ dài input/output và lỗi OOM nếu có. Chưa cam kết vừa GPU 16 GB hoặc đạt latency mục tiêu.
  - So sánh hai model chưa SFT trên cùng câu hỏi và cùng các chunk đã lưu từ Hybrid → Reranker; giữ corpus, embedding, BM25, Qdrant và cấu hình retrieval làm đối chứng cố định. Không dùng model fallback mà không ghi nhận.
* **Output dự kiến**: Notebook/script trong `notebooks/` hoặc `llm_finetuning_serving/serving/`; `docs/gemma_rag_baseline_report.md` và log cấu hình/kết quả từng câu.
* **Tiêu chí hoàn thành**: [ ] Model ID và môi trường tái lập; [ ] smoke test thật; [ ] có kết quả chất lượng, latency và bộ nhớ; [ ] quyết định có tiếp tục fine-tune Gemma kèm bằng chứng. Kết quả không khả thi về tài nguyên vẫn được báo cáo, không đánh dấu chạy thành công.

### Task 7.7: Lấy mẫu Nemotron-Personas-Vietnam và quản lý nguồn dữ liệu [ ]

* **Nhiệm vụ**: Chuẩn bị pilot khoảng 100 personas phục vụ ba domain `labor`, `education`, `housing`.
* **Chi tiết kỹ thuật**:
  - Nguồn: [NVIDIA Nemotron-Personas-Vietnam](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Vietnam). Ghi revision/version, seed, UUID gốc, trường sử dụng, cách lấy mẫu và hash artifact; ưu tiên streaming/lấy mẫu thay vì tải toàn bộ ngay.
  - Chọn có phân tầng theo tuổi, nghề nghiệp, học vấn và vùng/đô thị–nông thôn; báo cáo phân bố thực tế và giới hạn của pilot, không tuyên bố 100 mẫu đại diện toàn bộ dân số.
  - Chỉ giữ thông tin có ích cho tình huống. Đây là dữ liệu tổng hợp, tiếng Việt phổ thông và chỉ gồm người từ 18 tuổi; không coi là dữ liệu người thật, phương ngữ hoặc nguồn bao phủ học sinh vị thành niên.
  - Ghi công NVIDIA và các đơn vị phát triển theo dataset card, dẫn nguồn, giấy phép CC BY 4.0 và mô tả phần đã biến đổi trong manifest/attribution của dữ liệu dẫn xuất. Personas lưu riêng khỏi corpus luật và collection Qdrant.
* **Output dự kiến**: `llm_finetuning_serving/data_processing/personas/pilot_personas.jsonl`, manifest/attribution và `docs/personas_sampling_report.md`.
* **Tiêu chí hoàn thành**: [ ] Có mẫu truy vết được; [ ] schema/UUID không trùng; [ ] phân bố và giới hạn được báo cáo; [ ] đủ thông tin ghi nguồn và tái lập.

### Task 7.8: Sinh, kiểm duyệt và chia dữ liệu pháp luật dựa trên personas [ ]

* **Nhiệm vụ**: Từ pilot Task 7.7 tạo khoảng 300 tình huống dự kiến, bao phủ ba domain; chỉ mẫu đã duyệt mới được đưa vào thí nghiệm SFT.
* **Chi tiết kỹ thuật**:
  - Kết hợp persona với vấn đề pháp luật và Điều/Khoản/Điểm nguồn đã xác định. Sinh câu hỏi tự nhiên, dữ kiện cần thiết và đáp án ba phần; bổ sung trường hợp cần hỏi thêm/không đủ căn cứ. Không tự suy diễn quyền lợi từ tuổi, giới tính, học vấn hay vùng miền.
  - Lưu `persona_uuid`, `scenario_id`, domain, nguồn/citation/hash, thời điểm tình huống, model/revision/prompt/seed sinh dữ liệu và trạng thái duyệt. Không dùng một model tự sinh đáp án rồi tự chấm làm ground truth duy nhất.
  - Xây dựng kiểm định phù hợp với lời diễn giải tự do: đối chiếu căn cứ, ngữ cảnh cha, tính áp dụng vào dữ kiện, thời gian/hiệu lực và kết luận; có người duyệt nội dung. Validator template của Task 5.3–5.4 không đủ chứng nhận đáp án mới. Giữ nhãn chưa xác minh hiệu lực nếu chưa có bằng chứng; không nâng thành luật hiện hành.
  - Khử trùng với dữ liệu cũ và benchmark; chia nhóm theo persona, tình huống gốc, Điều/component/phiên bản nguồn và cụm gần trùng. Dùng assignment Task 5.5 để mẫu sinh từ nguồn Validation không lọt vào Train; loại khỏi Train các nhóm dành cho test. Nếu các ràng buộc không cho phép chia tập hợp lệ, báo cáo và lấy mẫu lại.
  - Xuất dữ liệu dẫn xuất có version và manifest riêng; giữ nguyên `sft_train.jsonl`, `sft_val.jsonl`, benchmark 150 câu và corpus hiện tại. Tạo tập test personas độc lập, không dùng để chọn prompt/model hoặc early stopping; duyệt và khóa test trước thực nghiệm Task 9.5.
* **Output dự kiến**: Script trong `llm_finetuning_serving/data_processing/`; bộ candidate/PASS/REVIEW/REJECT, các split và assignment trong `personas/`; `docs/personas_sft_audit_report.md`.
* **Tiêu chí hoàn thành**: [ ] Mỗi mẫu có provenance và kết quả duyệt; [ ] chỉ PASS vào SFT; [ ] kiểm leakage giữa dữ liệu cũ/mới và test; [ ] báo cáo số mẫu thực tế, không ép đủ 300 bằng mẫu chưa đạt; [ ] dữ liệu baseline được bảo toàn.

### Task 7.9: Fine-tuning đối chứng trên SFT gốc và SFT bổ sung personas [ ]

* **Nhiệm vụ**: Đo riêng tác động của model và của dữ liệu bổ sung sau khi hoàn tất Task 7.6–7.8.
* **Chi tiết kỹ thuật**:
  - Với mỗi model khả thi về tài nguyên, chạy hai nhánh: **SFT gốc** và **SFT gốc + personas PASS thuộc Train**. Nếu Gemma không khả thi, vẫn có thể đo ảnh hưởng personas trên baseline Qwen/Llama và ghi rõ phạm vi.
  - Dùng cùng split/tiêu chí chọn checkpoint; cấu hình LoRA, tokenizer và chat template theo từng kiến trúc. Đo độ dài bằng tokenizer thực tế và báo cáo truncation; không cắt mất căn cứ hoặc đáp án để ép `max_seq_length`.
  - Công bố seed, token/step huấn luyện, ngân sách GPU, tỷ lệ trộn và hyperparameters. Bổ sung đối chứng cùng ngân sách hoặc cùng số lượng mẫu để phân biệt lợi ích do personas với lợi ích do tăng dữ liệu/compute; ghi giới hạn nếu chưa đủ tài nguyên.
  - Lưu checkpoint/adapter, metrics Validation, hash dữ liệu và config riêng từng run; kiểm tra merge/quantization/serving nếu backend hỗ trợ. Không thay model chính trước khi hoàn tất đánh giá Task 9.5.
* **Output dự kiến**: Cấu hình/script train đa model trong `llm_finetuning_serving/finetune/`; manifest từng run và `docs/personas_finetuning_report.md`.
* **Tiêu chí hoàn thành**: [ ] Các nhánh khả thi chạy thật và có log; [ ] test không tham gia chọn checkpoint; [ ] ngân sách và khác biệt cấu hình minh bạch; [ ] artifact nạp lại và sinh câu trả lời được; [ ] không giả định thêm personas chắc chắn cải thiện kết quả.

---

## 🟢 GIAI ĐOẠN 8: TÍCH HỢP REACT AGENT, BACKEND API & FRONTEND STREAMLIT

### Task 8.1: Xây dựng Query Rewriter & Classifier (`backend/src/query_rewriter.py`)
* **Nhiệm vụ**: Chuẩn hóa câu hỏi ngôn ngữ tự nhiên/tiếng lóng đời thường và nhận diện domain pháp lý.
* **Chi tiết kỹ thuật**:
  - Phân loại Domain: `lao_dong`, `giao_duc`, `thue_tro` (hoặc `out_of_scope`).
  - Mở rộng từ ngữ (Query Expansion): Ví dụ *"bị đuổi việc không báo trước"* -> *"chấm dứt hợp đồng lao động trái pháp luật, thời hạn báo trước, bồi thường"*.
* **Output**: Class `QueryRewriter` trong `backend/src/query_rewriter.py`.
* **Tiêu chí hoàn thành**: Biến đổi câu hỏi đầu vào thành chuỗi truy vấn tối ưu cho RAG Retrieval.

### Task 8.2: Xây dựng Tools tra cứu cho Agent (`backend/src/legal_tools.py`)
* **Nhiệm vụ**: Đóng gói các hàm tra cứu thành Tools chuẩn có mô tả rõ ràng để ReAct Agent gọi khi cần.
* **Chi tiết kỹ thuật**:
  - Tool 1: `search_legal_articles(query: str, domain: Optional[str])` -> Gọi Hybrid RAG + Reranker lấy Top-3 chunks.
  - Tool 2: `check_law_validity(law_id: str)` -> Kiểm tra hiệu lực hiện hành và ngày áp dụng của văn bản.
* **Output**: File `legal_tools.py` định nghĩa các hàm trả về Pydantic Object.
* **Tiêu chí hoàn thành**: Tools hoạt động độc lập và trả về dữ liệu đúng chuẩn schema.

### Task 8.3: Xây dựng ReAct Agent & LLM Controller (`backend/src/agent.py`, `brain.py`)
* **Nhiệm vụ**: Điều phối luồng suy luận của Bot (Thought -> Action -> Observation -> Final Answer) với System Prompt chống ảo giác cực mạnh.
* **Chi tiết kỹ thuật**:
  - Thiết lập Grounding Constraint: *"Chỉ được trả lời dựa trên các điều luật được cung cấp trong Observation. Nếu không tìm thấy thông tin trong tài liệu, phải thành thật trả lời không biết và hướng dẫn người dùng liên hệ cơ quan có thẩm quyền"*.
  - Định dạng trích dẫn bắt buộc: Mọi khẳng định phải kèm theo nguồn `[Bộ luật Lao động 2019, Điều 13, Khoản 1]`.
* **Output**: Class `LegalReActAgent` trong `backend/src/agent.py`.
* **Tiêu chí hoàn thành**: Agent trả lời chính xác, trích dẫn chuẩn nguồn và từ chối trả lời các câu hỏi ngoài phạm vi.

### Task 8.4: Hoàn thiện REST API FastAPI (`backend/src/app.py`)
* **Nhiệm vụ**: Cung cấp các REST endpoints phục vụ Frontend và kiểm thử.
* **Chi tiết kỹ thuật**:
  - Endpoint `POST /api/v1/chat`: Nhận `session_id`, `message`, `domain_filter`. Trả về `response`, `sources` (danh sách trích dẫn), `latency_ms`.
  - Endpoint `POST /api/v1/search`: Tra cứu nhanh văn bản luật không qua LLM.
  - Endpoint `POST /api/v1/feedback`: Ghi nhận đánh giá của người dùng.
  - Endpoint `GET /health`: Kiểm tra tình trạng kết nối DB, LLM, Qdrant.
* **Output**: File `backend/src/app.py` và tài liệu Swagger UI tại `/docs`.
* **Tiêu chí hoàn thành**: Toàn bộ endpoints phản hồi với mã HTTP 200 và schema JSON hợp lệ.

### Task 8.5: Phát triển giao diện người dùng Streamlit (`frontend/chat_interface.py`)
* **Nhiệm vụ**: Xây dựng giao diện web trực quan, thân thiện cho sinh viên và người lao động.
* **Chi tiết kỹ thuật**:
  - Cột bên trái (Sidebar): Chọn chế độ lọc domain (Tất cả / Lao động / Giáo dục / Thuê trọ), nút xóa lịch sử chat, hướng dẫn sử dụng.
  - Khu vực Chat chính: Hiển thị tin nhắn người dùng và câu trả lời của Bot dạng Markdown.
  - Khối Trích dẫn Nguồn (Citations Accordion): Mỗi câu trả lời có Accordion mở rộng để xem chi tiết từng Điều luật trích dẫn, điểm tương đồng (Similarity Score) và số hiệu văn bản.
* **Output**: File `frontend/chat_interface.py`.
* **Tiêu chí hoàn thành**: Giao diện chạy mượt mà trên trình duyệt tại `http://localhost:8501`.

---

## 🟢 GIAI ĐOẠN 9: ĐÁNH GIÁ THỰC NGHIỆM KHOA HỌC, BENCHMARK & RAGAS

### Task 9.1: Viết script đo lường hiệu năng Retrieval (`tests/test_retrieval_metrics.py`)
* **Nhiệm vụ**: Đánh giá định lượng hiệu quả của bộ máy truy xuất thông tin trên 150 câu benchmark.
* **Chi tiết kỹ thuật**:
  - Chạy thực nghiệm trên 4 chế độ:
    1. Dense Vector Search Only (BGE-M3).
    2. BM25 Lexical Search Only.
    3. Hybrid Search (Dense + BM25 kết hợp RRF).
    4. Proposed Hybrid Search + Cross-Encoder Reranker.
  - Đo lường và xuất bảng các chỉ số: $\text{Hit@1}, \text{Hit@3}, \text{Hit@5}, \text{MRR@5}, \text{NDCG@5}$.
* **Output**: Script `test_retrieval_metrics.py` và file kết quả `retrieval_metrics_report.json`.
* **Tiêu chí hoàn thành**: Chế độ Hybrid + Reranker đạt chỉ số Hit@3 $\ge 90\%$.

### Task 9.2: Viết script đánh giá Generation bằng RAGAS (`tests/test_ragas_evaluation.py`)
* **Nhiệm vụ**: Đo lường chất lượng câu trả lời sinh ra bằng bộ chỉ số chuẩn RAGAS.
* **Chi tiết kỹ thuật**:
  - Đo 4 chỉ số cốt lõi:
    + **Faithfulness** (Độ trung thực - kiểm tra mức độ bám sát tài liệu, chống bịa đặt).
    + **Answer Relevance** (Độ liên quan và trọng tâm của câu trả lời đối với câu hỏi).
    + **Context Precision** (Tỷ lệ thông tin hữu ích trong các chunks được truy xuất).
    + **Context Recall** (Mức độ bao phủ toàn bộ căn cứ cần thiết để trả lời câu hỏi).
* **Output**: Script `test_ragas_evaluation.py` và file kết quả `ragas_scores.json`.
* **Tiêu chí hoàn thành**: Faithfulness score đạt $\ge 0.92$.

### Task 9.3: Thực hiện thí nghiệm Ablation Study so sánh 4 mô hình (`tests/run_ablation_study.py`)
* **Nhiệm vụ**: Chứng minh đóng góp khoa học của từng thành phần trong đề tài bằng nghiên cứu triệt tiêu (Ablation Study).
* **Chi tiết kỹ thuật**:
  - Chạy so sánh trên cùng bộ 150 câu hỏi cho 4 cấu hình:
    + **M1 (Base SLM)**: Mô hình gốc chưa fine-tune, Zero-shot không RAG.
    + **M2 (Base SLM + Fixed-size RAG)**: Mô hình gốc kết hợp RAG chia đoạn cố định (512 tokens) không có Context Header.
    + **M3 (SFT SLM)**: Mô hình sau Fine-tune SFT nhưng không có RAG.
    + **M4 (Proposed - SFT SLM + Structure-Aware Hybrid RAG + Reranker)**: Đề xuất hoàn chỉnh của đề tài.
* **Output**: Script `run_ablation_study.py` và bảng ma trận số liệu so sánh đối chứng.
* **Tiêu chí hoàn thành**: Mô hình đề xuất (M4) vượt trội toàn diện trên tất cả các chỉ số.

### Task 9.4: Vẽ biểu đồ học thuật & Tổng hợp bảng số liệu (`docs/evaluation_results_summary.md`)
* **Nhiệm vụ**: Trực quan hóa các kết quả thực nghiệm để đưa vào báo cáo và slide thuyết trình.
* **Chi tiết kỹ thuật**:
  - Dùng `matplotlib` / `seaborn` vẽ:
    + Biểu đồ cột so sánh Hit@k và MRR giữa các phương pháp Retrieval.
    + Biểu đồ Radar Chart so sánh 4 chỉ số RAGAS của 4 mô hình M1 -> M4.
    + Biểu đồ phân bố độ trễ suy luận (Latency Boxplot).
* **Output**: Các file hình ảnh `.png` trong `docs/figures/` và file tổng kết `evaluation_results_summary.md`.
* **Tiêu chí hoàn thành**: Hình ảnh và bảng biểu chuẩn format báo cáo khoa học.

---

### Task 9.5: Đánh giá đối chứng Gemma / Qwen và tác động của Personas [ ]

* **Nhiệm vụ**: Trả lời hai câu hỏi độc lập: model nào phù hợp với Legal_Chat, và dữ liệu personas có cải thiện trợ lý pháp luật hay không.
* **Điều kiện đầu vào**: Kết quả Task 7.6/7.9; test độc lập đã duyệt ở Task 7.8. Benchmark 150 câu hiện có còn `needs_review`: cần duyệt ground truth và phạm vi thời gian trước khi dùng làm chuẩn; nếu chưa duyệt chỉ báo cáo diagnostic. Đánh giá theo bản chụp corpus phải được phân biệt với tư vấn luật hiện hành.
* **Chi tiết kỹ thuật**:
  - Ma trận riêng với Task 9.3: với mỗi model khả thi, so **instruction-tuned chưa SFT + RAG**, **SFT gốc + RAG**, **SFT gốc + personas + RAG**. Khi so model, cố định dữ liệu ở cùng nhánh; khi đo personas, cố định base model và kiểm soát ngân sách Task 7.9.
  - Lưu cùng tập ngữ cảnh retrieval cho từng câu; công bố prompt, giới hạn sinh, thinking, precision/quantization và phần cứng. Tách thời gian load, retrieval, time-to-first-token và tổng generation; báo cáo p50/p95, tokens/s và bộ nhớ đỉnh.
  - Đo độ đúng căn cứ và kết luận áp dụng, hallucination, khả năng hỏi thêm khi thiếu dữ kiện, mức dễ hiểu và các chỉ số Task 9.2. Dùng rubric cùng người duyệt; RAGAS/LLM judge chỉ là bằng chứng bổ sung.
  - Báo cáo theo domain/nhóm persona đủ số mẫu; kiểm tra các cặp cùng dữ kiện pháp lý nhưng khác thông tin nhân khẩu học không liên quan. Không tuyên bố giảm bias từ vài ví dụ; ghi cỡ mẫu, độ bất định và trường hợp giảm chất lượng.
* **Output dự kiến**: Script `tests/run_personas_ablation.py`, kết quả từng câu và `docs/gemma_personas_evaluation_report.md`; tích hợp kết quả vào Task 9.4 và Chương 3–5 của Task 10.1, kèm nguồn/giấy phép.
* **Tiêu chí hoàn thành**: [ ] Kết quả tái lập trên test độc lập; [ ] đối chứng tách tác động model/dữ liệu; [ ] có chất lượng, tài nguyên và phân tích lỗi; [ ] quyết định giữ/đổi model và dùng/không dùng personas dựa trên số liệu, chấp nhận kết quả không cải thiện.

---

## 🟢 GIAI ĐOẠN 10: VIẾT BÁO CÁO NCKH / RESEARCH PAPER & ĐÓNG GÓI

### Task 10.1: Soạn thảo bản thảo Báo cáo Nghiên cứu Khoa học (`docs/research_paper_draft.md`)
* **Nhiệm vụ**: Hoàn thiện bài báo khoa học đầy đủ 6 chương theo đúng cấu trúc chuẩn NCKH.
* **Chi tiết kỹ thuật**:
  - *Chương 1: Giới thiệu & Tính cấp thiết* (Khó khăn tiếp cận pháp luật của SV/người lao động, hiện tượng ảo giác của LLM chung chung).
  - *Chương 2: Tổng quan nghiên cứu* (Các nghiên cứu RAG trong lĩnh vực pháp luật, Legal NLP tiếng Việt).
  - *Chương 3: Phương pháp đề xuất* (Thuật toán Structure-Aware Chunking, Context Header Injection, Hybrid RRF, Cross-Encoder Reranker, SFT LoRA).
  - *Chương 4: Thực nghiệm & Đánh giá* (Mô tả dataset 15 văn bản, Benchmark 150 câu, phân tích bảng số liệu Retrieval & RAGAS, Case Studies điển hình).
  - *Chương 5: Thảo luận & Hướng phát triển* (Xử lý thay đổi hiệu lực văn bản theo thời gian, mở rộng thêm các lĩnh vực khác).
  - *Chương 6: Kết luận*.
* **Output**: File `docs/research_paper_draft.md` hoàn chỉnh.
* **Tiêu chí hoàn thành**: Báo cáo học thuật mạch lạc, đầy đủ công thức toán học và bảng biểu.

### Task 10.2: Viết `README.md` chính của dự án hướng dẫn tái lập kết quả (Reproducibility)
* **Nhiệm vụ**: Cung cấp tài liệu hướng dẫn từng bước để hội đồng thẩm định có thể chạy lại mã nguồn từ đầu đến cuối một cách dễ dàng.
* **Chi tiết kỹ thuật**:
  - Hướng dẫn cài đặt môi trường ảo Python.
  - Lệnh khởi động Docker DB (`docker-compose up -d`).
  - Lệnh nạp dữ liệu và tính toán Vector (`python backend/import_data.py`).
  - Lệnh chạy Benchmark và vẽ biểu đồ (`python tests/run_ablation_study.py`).
  - Lệnh khởi chạy Web App (`streamlit run frontend/chat_interface.py`).
* **Output**: File `README.md` ở thư mục gốc.
* **Tiêu chí hoàn thành**: Người khác làm theo đúng các bước trong README đều chạy thành công 100%.

### Task 10.3: Kiểm thử toàn diện End-to-End & Đóng gói hoàn tất đề tài
* **Nhiệm vụ**: Chạy toàn bộ test suite và dọn dẹp dự án sạch sẽ trước khi bàn giao/nghiệm thu.
* **Chi tiết kỹ thuật**:
  - Chạy `pytest tests/` đảm bảo tất cả unit test và integration test đều pass.
  - Xóa các file rác, file tạm, cache `__pycache__`.
* **Output**: Toàn bộ dự án `legal_chatbot_nckh/` hoàn chỉnh, sẵn sàng nộp và bảo vệ.
* **Tiêu chí hoàn thành**: 100% tests pass, dự án sẵn sàng demo trực tiếp trước hội đồng.

---

# 📊 BẢNG THEO DÕI TIẾN ĐỘ 10 GIAI ĐOẠN

| Giai đoạn | Nội dung trọng tâm | Số Tasks | Trạng thái |
| :--- | :--- | :---: | :---: |
| **Giai đoạn 1** | Khởi tạo cấu trúc dự án & Thiết lập hạ tầng CSDL (Docker, Postgres, Qdrant, Redis) | 5 (1.1 - 1.5) | ✅ Đã hoàn thành (5/5) |
| **Giai đoạn 2** | Thu thập & Thẩm định 15 văn bản pháp luật nguyên bản (Lao động, Giáo dục, Thuê trọ) | 4 (2.1 - 2.4) | ✅ Đã hoàn thành (4/4) |
| **Giai đoạn 3** | Tiền xử lý, làm sạch & Regex Parser bóc tách cấu trúc JSONL theo Điều/Khoản | 5 (3.1 - 3.5) | ✅ Đã hoàn thành (5/5) |
| **Giai đoạn 4** | Cài đặt thuật toán Structure-Aware Chunking (Context Header Injection) | 4 (4.1 - 4.4) | ✅ Đã hoàn thành (4/4) |
| **Giai đoạn 5** | Benchmark 150 câu; SFT sạch 2.452 mẫu, Train 2.158 / Validation 294 | 5 (5.1 - 5.5) | ✅ Hoàn tất kỹ thuật (5/5); benchmark/hiệu lực còn chờ duyệt |
| **Giai đoạn 6** | Hybrid Retrieval + Reranker | 5 (6.1 - 6.5) | 🔄 Đã triển khai chức năng; mục tiêu hiệu năng 6.5 còn chờ |
| **Giai đoạn 7** | Fine-tuning/Serving baseline; thử Gemma 4 và SFT từ Personas | 9 (7.1 - 7.9) | 🔄 Giai đoạn hiện tại (Đã hoàn thành 7.1, 7.2; sẵn sàng 7.3) |
| **Giai đoạn 8** | Tích hợp ReAct Agent điều phối, Backend API FastAPI & UI Streamlit | 5 (8.1 - 8.5) | ⏳ Chờ bắt đầu |
| **Giai đoạn 9** | Retrieval, RAGAS, Ablation và đối chứng Gemma / Personas | 5 (9.1 - 9.5) | ⏳ Chờ bắt đầu |
| **Giai đoạn 10**| Soạn thảo bản thảo Báo cáo NCKH 6 chương & Đóng gói toàn diện | 3 (10.1 - 10.3)| ⏳ Chờ bắt đầu |
| **TỔNG CỘNG** | **Toàn bộ đề tài Nghiên cứu Khoa học Legal Chatbot** | **50 tasks** | **Đang ở Phase 7; không dùng tỷ lệ 21/45 cũ vì chưa phản ánh nghiệm thu chi tiết** |
