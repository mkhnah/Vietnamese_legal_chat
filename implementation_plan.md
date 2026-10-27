> Cập nhật khắc phục nguồn 26/10/2026: 15 bản gốc, 1.525 Điều + 20 khối phụ lục, 1815 chunk; 150 benchmark và 2.500 SFT đã tái sinh. Đối chiếu nguồn kỹ thuật đã thực hiện; chuyên gia/hiệu lực hiện hành còn chờ. Số liệu trước đây được thay thế bởi [báo cáo khắc phục](docs/legal_dataset_remediation_report.md).

# 📋 KẾ HOẠCH CHI TIẾT TỪNG TIỂU TÁC VỤ (45 MICRO-TASKS / 10 GIAI ĐOẠN) - ĐỀ TÀI NCKH
*(Dành để chuyển đổi trực tiếp thành Checklist TODO làm việc)*

---

## 🎯 TỔNG QUAN ĐỀ TÀI
* **Tên dự án mới**: `legal_chatbot_nckh/`
* **3 Lĩnh vực hẹp phục vụ học sinh, sinh viên, người lao động**:
  1. 👔 **Luật Lao động**: Hợp đồng, thử việc, lương, bảo hiểm, chấm dứt HĐLĐ, tranh chấp lao động.
  2. 🎓 **Luật Giáo dục & Giáo dục Đại học**: Quy chế đào tạo, học vụ, học phí, học bổng, kỷ luật sinh viên.
  3. 🏠 **Quyền lợi Người Thuê Trọ (Luật Nhà ở 2023, Bộ luật Dân sự 2015)**: Hợp đồng thuê, tiền cọc, giá điện nước theo quy định, quyền chấm dứt hợp đồng thuê.

---

## 🌳 CÂY THƯ MỤC CHUẨN CỦA DỰ ÁN MỚI

```text
legal_chatbot_nckh/
├── data_pipeline/
│   ├── data/
│   │   ├── 01_raw/                        # Chứa các file văn bản luật thô (.docx, .html, .txt)
│   │   │   ├── lao_dong/
│   │   │   ├── giao_duc/
│   │   │   └── thue_tro/
│   │   ├── 02_cleaned/                    # Chứa dữ liệu sạch JSONL đã bóc tách Điều/Khoản
│   │   └── 03_chunks/                     # Chứa các chunks có header định danh (legal_chunks.jsonl)
│   ├── utils/
│   │   ├── collect_scoped_laws.py         # Script thu thập & chuyển đổi văn bản luật
│   │   ├── clean_and_parse_laws.py        # Parser bóc tách Phần - Chương - Điều - Khoản
│   │   └── structure_aware_chunker.py     # Chunker bảo toàn ngữ cảnh điều luật
│   ├── requirements.txt
│   └── README.md
│
├── llm_finetuning_serving/
│   ├── data_processing/
│   │   ├── create_sft_dataset.py          # Script sinh tập Q&A chuẩn văn phong tư vấn luật
│   │   ├── sft_train.jsonl                # Dữ liệu huấn luyện SFT (2.000 - 3.000 mẫu)
│   │   └── sft_val.jsonl                  # Dữ liệu validation (300 - 500 mẫu)
│   ├── finetune/
│   │   └── train_llama.py                 # Script Unsloth QLoRA fine-tune SLM 3B
│   ├── serving/
│   │   └── serve_model.py                 # Script serving mô hình sau fine-tune
│   ├── requirements.txt
│   └── README.md
│
├── database/
│   ├── docker-compose.yml                 # Khởi chạy PostgreSQL, Redis, Qdrant
│   └── init.sql                           # Schema lưu lịch sử chat, feedback, metadata
│
├── embed_serving/
│   ├── docker-compose.serving.yml         # Container phục vụ BGE-M3
│   └── scripts/serve_model.py
│
├── backend/
│   ├── src/
│   │   ├── app.py                         # FastAPI REST API (/chat, /search, /health)
│   │   ├── agent.py                       # ReAct Agent điều phối công cụ
│   │   ├── brain.py                       # LLM Controller (SFT model / OpenAI)
│   │   ├── vectorize.py                   # Quản lý Qdrant Vector Database
│   │   ├── search.py                      # Hybrid Search (BGE-M3 Vector + BM25 Lexical + RRF)
│   │   ├── rerank.py                      # Cross-Encoder Reranker (bge-reranker-large)
│   │   ├── splitter.py                    # Module chia nhỏ văn bản (Structure-Aware)
│   │   ├── query_rewriter.py              # Chuẩn hoá từ ngữ đời thường sang thuật ngữ luật
│   │   ├── legal_tools.py                 # Công cụ tra cứu luật, kiểm tra hiệu lực
│   │   ├── models.py                      # Pydantic Schemas
│   │   └── utils.py                       # Helper functions
│   ├── import_data.sh                     # Script nạp chunks vào Qdrant
│   ├── docker-compose.yml                 # Chạy FastAPI + Celery worker
│   └── requirements.txt
│
├── frontend/
│   ├── chat_interface.py                 # Streamlit UI (Lọc 3 domain, xem trích dẫn)
│   ├── config.toml
│   ├── docker-compose.yml
│   └── requirements.txt
│
├── tests/
│   ├── benchmarks/
│   │   └── benchmark_150_questions.json   # 150 câu hỏi test có Ground-Truth gán nhãn
│   ├── test_retrieval_metrics.py          # Đo lường Hit@k, MRR@k, NDCG@k
│   ├── test_ragas_evaluation.py           # Đo lường Faithfulness, Answer Relevance, Context Recall
│   └── run_ablation_study.py              # So sánh 4 mô hình: Base vs RAG vs SFT vs SFT+RAG
│
└── docs/
    ├── research_paper_draft.md            # Bản thảo báo cáo khoa học (đầy đủ các chương)
    └── evaluation_results_summary.md      # Bảng biểu, biểu đồ số liệu thực nghiệm
```

---

## 📝 DANH SÁCH 45 TIỂU TÁC VỤ CHI TIẾT (ACTIONABLE TODO BREAKDOWN)

---

### 🟢 GIAI ĐOẠN 1: KHỞI TẠO DỰ ÁN MỚI & THIẾT LẬP HẠ TẦNG (Tasks 1.1 - 1.5)

* [ ] **Task 1.1: Tạo khung cây thư mục `legal_chatbot_nckh/`**
  * *Hành động*: Tạo đầy đủ các thư mục con theo cấu trúc trên.
  * *Tiêu chí hoàn thành*: Cây thư mục tồn tại đầy đủ, không thiếu thư mục nào.
* [x] **Task 1.2: Tạo file cấu hình môi trường `.env.template` và `.env`**
  * *Hành động*: Định nghĩa các biến `QDRANT_HOST`, `QDRANT_PORT=6333`, `POSTGRES_DB=legal_nckh_db`, `REDIS_URL`, `OPENAI_API_KEY`, `EMBEDDING_MODEL=BAAI/bge-m3`.
  * *Tiêu chí hoàn thành*: File `.env` và `.env.template` được tạo tại root, `backend/`, `database/`, `llm_finetuning_serving/` cùng module `backend/src/config.py`.
* [x] **Task 1.3: Soạn thảo `requirements.txt` chuẩn cho từng module**
  * *Hành động*: Soạn dependencies riêng cho `backend/`, `data_pipeline/`, `frontend/`, `llm_finetuning_serving/` (tránh xung đột thư viện).
  * *Tiêu chí hoàn thành*: Cài đặt thành công qua `pip install -r ...` trong môi trường ảo Python 3.10/3.11.
* [x] **Task 1.4: Cấu hình `database/docker-compose.yml` & `database/init.sql`**
  * *Hành động*: Cấu hình PostgreSQL 15, Redis 7, Qdrant (image `qdrant/qdrant:v1.9.0`), script tạo 6 bảng phân nhóm chuẩn NCKH (Application Data: `documents`, `user_sessions`, `chat_history`, `user_feedback` & Research Data: `retrieval_logs`, `evaluation_logs`).
  * *Tiêu chí hoàn thành*: File docker-compose và init.sql sẵn sàng khởi chạy.
* [x] **Task 1.5: Khởi chạy và kiểm tra Health Check cơ sở dữ liệu**
  * *Hành động*: Chạy `docker compose up -d` trong `database/`, thực hiện quy trình kiểm thử 3 bước (Container status, Schema 6 bảng, Data Persistence sau down/up).
  * *Tiêu chí hoàn thành*: 100% tiêu chí kiểm thử đạt trạng thái Healthy/Pass. Hoàn tất Giai đoạn 1.

---

### 🟢 GIAI ĐOẠN 2: THU THẬP DỮ LIỆU PHÁP LUẬT THÔ 3 LĨNH VỰC (Tasks 2.1 - 2.4)

* [x] **Task 2.1: Lập bảng thông tin metadata của 15 văn bản luật cốt lõi**
  * *Hành động*: Xác định chính xác mã số, cơ quan ban hành, ngày ban hành, ngày hiệu lực thực tế (đã thẩm định nguồn), tình trạng hiệu lực và phân loại theo 3 domain:
    * *Lao động (5 văn bản)*: Bộ luật Lao động 45/2019/QH14; NĐ 145/2020/NĐ-CP; NĐ 12/2022/NĐ-CP; NĐ 74/2024/NĐ-CP (mới); NĐ 38/2022/NĐ-CP (cũ).
    * *Giáo dục (6 văn bản)*: Luật Giáo dục 43/2019/QH14; Luật Giáo dục ĐH 34/2018/QH14; TT 08/2021/TT-BGDĐT; TT 10/2016/TT-BGDĐT; NĐ 81/2021/NĐ-CP & NĐ 97/2023/NĐ-CP.
    * *Thuê trọ (4 văn bản)*: Luật Nhà ở 27/2023/QH15 (hiệu lực sớm từ 01/08/2024); Bộ luật Dân sự 91/2015/QH13; TT 25/2018/TT-BCT & QĐ 2699/QĐ-BCT (biểu giá điện lịch sử 11/10/2024).
  * *Tiêu chí hoàn thành*: Bảng metadata lưu trữ dưới dạng JSON và Markdown, kiểm thử hợp lệ 100%.
* [x] **Task 2.2: Tải toàn văn văn bản gốc từ nguồn chính thống (`vbpl.vn`, `chinhphu.vn`)**
  * *Hành động*: Thu thập đầy đủ 15 file văn bản pháp quy gốc theo cấu trúc chuẩn.
  * *Tiêu chí hoàn thành*: Có đầy đủ 15 file gốc không bị cắt xén nội dung.
* [x] **Task 2.3: Viết script `data_pipeline/utils/collect_scoped_laws.py`**
  * *Hành động*: Script tự động chuyển đổi file tải về sang định dạng `.txt` UTF-8 sạch, lưu theo phân loại vào:
    * `data_pipeline/data/01_raw/labor/` (5 văn bản)
    * `data_pipeline/data/01_raw/education/` (6 văn bản)
    * `data_pipeline/data/01_raw/housing/` (4 văn bản)
  * *Tiêu chí hoàn thành*: File `.txt` đọc được tiếng Việt hoàn hảo, không lỗi font.
* [x] **Task 2.4: Kiểm tra độ toàn vẹn của dữ liệu thô & Tạo bảng kiểm kê `manifest.csv`**
  * *Hành động*: Viết script đếm số Chương, số Điều, số từ, tính mã băm SHA-256 từng file, tạo file `data_pipeline/data/01_raw/manifest.csv` và báo cáo `docs/corpus_manifest_report.md`.
  * *Tiêu chí hoàn thành*: 100% (15/15) file thô hợp lệ (PASS) và có đầy đủ SHA-256 truy vết. Hoàn tất Giai đoạn 2.

---

### 🟢 GIAI ĐOẠN 3: TIỀN XỬ LÝ, LÀM SẠCH & BÓC TÁCH CẤU TRÚC ĐIỀU LUẬT (Tasks 3.1 - 3.5)

* [x] **Task 3.1: Chuẩn hóa Unicode dựng sẵn (NFC) & Xử lý lỗi ngắt dòng**
  * *Hành động*: Áp dụng `unicodedata.normalize('NFC', text)` và xóa các ký tự điều khiển ẩn (`\r`, `\x0c`, tab thừa, khoảng trắng kép).
  * *Tiêu chí hoàn thành*: Toàn bộ chuỗi văn bản đồng nhất bảng mã Unicode tiếng Việt dựng sẵn.
* [x] **Task 3.2: Xây dựng bộ lọc loại bỏ nhiễu văn bản pháp luật có kiểm soát (Structure-Safe Noise Cleaner)**
  * *Nhiệm vụ*: Xây dựng hàm `clean_legal_noise(raw_text) -> str` để nhận diện và loại bỏ các thành phần hành chính, tiêu đề lặp lại, header/footer và thông tin chữ ký không thuộc nội dung quy phạm pháp luật; đồng thời bảo toàn đầy đủ nội dung pháp lý phục vụ RAG.
  * *Chi tiết kỹ thuật*:
    1. **Loại bỏ nhiễu ở phần đầu văn bản**:
       * Nhận diện và xử lý tiêu ngữ: `CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM`, `Độc lập - Tự do - Hạnh phúc`.
       * Loại bỏ số hiệu văn bản, tiêu đề hoặc nội dung header bị lặp do trích xuất từ DOCX/HTML.
       * Nhận diện phần căn cứ ban hành (`Căn cứ Hiến pháp...`, `Căn cứ Luật...`); chỉ loại bỏ khi phù hợp với phạm vi dữ liệu nghiên cứu và lưu lại nếu cần truy xuất căn cứ pháp lý.
       * Xác định điểm bắt đầu nội dung quy phạm dựa trên cấu trúc thực tế (`Phần`, `Chương`, `Mục` hoặc `Điều`).
    2. **Loại bỏ nhiễu ở phần cuối văn bản**:
       * Nhận diện các thành phần hành chính như `Nơi nhận`, dòng chức danh ký, họ tên người ký và thông tin đóng dấu.
       * Không xóa chỉ dựa trên từ khóa đơn lẻ (`Bộ trưởng`, `Thủ tướng`, `Chủ tịch Quốc hội`); phải xác định ngữ cảnh và vị trí của đoạn văn.
       * Bảo toàn điều khoản thi hành, điều khoản chuyển tiếp, trách nhiệm thi hành và các quy định pháp lý nằm gần cuối văn bản.
    3. **Bảo toàn nội dung quy phạm và phụ lục**:
       * Giữ nguyên nội dung từ điểm bắt đầu phần quy phạm đến hết điều khoản cuối cùng.
       * Bảo toàn các Phụ lục, bảng biểu, danh mục và biểu mẫu có nội dung pháp lý (ví dụ: Biểu giá điện, phụ lục mẫu HĐLĐ).
       * Không tự ý sửa câu chữ, số hiệu văn bản, số Điều, Khoản, Điểm, ngày tháng hoặc thuật ngữ pháp lý.
       * Không xóa các đoạn chỉ vì chúng chứa từ khóa hành chính nếu đoạn đó thuộc nội dung quy phạm.
    4. **Kiểm tra an toàn sau lọc (Safety & Audit Checks)**:
       * Đối chiếu số lượng và thứ tự Chương, Mục, Điều, Khoản và Điểm trước và sau khi lọc.
       * Kiểm tra sự tồn tại của điều khoản thi hành và các Phụ lục theo danh mục của từng văn bản.
       * Ghi nhận các đoạn đã loại bỏ để phục vụ truy vết.
       * Nếu không xác định được ranh giới văn bản hoặc cấu trúc pháp lý bị thay đổi bất thường, đánh dấu `REVIEW_REQUIRED` hoặc `FAIL` thay vì tự động chấp nhận kết quả.
  * *Output*:
    * Module `data_pipeline/utils/clean_legal_noise.py` cung cấp hàm `clean_legal_noise(raw_text) -> Tuple[str, Dict[str, Any]]`.
    * Dữ liệu sau lọc lưu tại `data_pipeline/data/02_cleaned/`.
    * Báo cáo kiểm toán `docs/noise_cleaning_audit_report.md` (tên văn bản, số đoạn loại bỏ, loại nhiễu, số lượng thành phần pháp lý trước/sau, trạng thái PASS/REVIEW_REQUIRED).
  * *Tiêu chí hoàn thành (Hệ thẩm định chất lượng kép - Dual-Metric Framework)*:
    * 15/15 văn bản đạt trạng thái kiểm toán `PASS` với số liệu định lượng minh bạch:
      1. **Độ chính xác loại bỏ nhiễu hành chính (Noise Removal Precision):** Quét toàn bộ dòng văn bản theo danh mục kiểm kê nhiễu hành chính đa chiều (Quốc hiệu, tiêu ngữ, ngày ban hành độc lập, dải gạch phân cách, chữ ký, nơi nhận, số trang); số dòng nhiễu hành chính tồn dư (Residual Noise) = 0 dòng (Độ chính xác: 100.0%).
      2. **Tỷ lệ bảo toàn nội dung quy phạm (Normative Content Fidelity & Structural Recall):** Đạt 100.0% bảo toàn chuỗi ký tự quy phạm; không mất bất kỳ Chương, Mục, Điều, Khoản, Điểm, Điều khoản thi hành hay Phụ lục pháp lý nào (Zero Structural Loss).
    * Báo cáo kiểm toán `docs/noise_cleaning_audit_report.md` lưu đầy đủ bảng ma trận định lượng kép và lịch sử trích xuất căn cứ pháp lý để phục vụ phản biện khoa học.
* [x] **Task 3.3: Xây dựng Regex Engine bóc tách cấu trúc phân cấp văn bản pháp luật (`clean_and_parse_laws.py`)**
  * *Nhiệm vụ*: Xây dựng bộ phân tích cú pháp (Parser) để nhận diện và tái tạo cây cấu trúc phân cấp của 15 văn bản pháp luật, bao gồm Phần, Chương, Mục, Điều, Khoản, Điểm và Phụ lục. Parser phải bảo toàn nội dung gốc, vị trí nguồn và mối quan hệ cha–con giữa các thành phần pháp lý.
  * *Kết quả hoàn thành (100% PASS)*:
    * Hoàn thành module [`clean_and_parse_laws.py`](file:///Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/utils/clean_and_parse_laws.py) và suite kiểm thử [`test_statutory_parser.py`](file:///Users/minhkhanhnguyen/Downloads/Legal_Chat/tests/test_statutory_parser.py) (7/7 tests pass).
    * Phân tích và xuất 15 cây AST phân cấp chuẩn JSON tại `data_pipeline/data/02_cleaned/parsed_trees/<domain>/<stem>.json`.
    * Thống kê đối soát: 15/15 văn bản, 8 Phần, 101 Chương, 137 Mục, 27 Tiểu mục, 1.462 Điều thân chính thức, 63 Điều Phụ lục/Quy chế (Tổng cộng: 1.525 Điều), 4.309 Khoản, 2.693 Điểm.
    * Giải quyết triệt để vấn đề Điều trích dẫn sửa đổi (Amending Article Quoting) trong Điều 219 BLLD 2019 và phân lập Phụ lục/Quy chế (ND 145/2020, TT 10/2016).
    * Báo cáo kiểm toán lưu tại [`docs/statutory_parsing_audit_report.md`](file:///Users/minhkhanhnguyen/Downloads/Legal_Chat/docs/statutory_parsing_audit_report.md).
  * *Chi tiết kỹ thuật*:
    1. **Xây dựng bộ Regex nhận diện cấu trúc**:
       * Phần: `PHẦN ...`
       * Chương: `Chương I`, `Chương II`, `Chương 1`...
       * Mục: `Mục 1`, `Mục 2`...
       * Điều: `Điều 1.`, `Điều 1:`...
       * Khoản: `1.`, `2.` hoặc dạng `Khoản 1` khi phù hợp với ngữ cảnh.
       * Điểm: `a)`, `b)` và các biến thể được xác nhận trong corpus.
       * Phụ lục: nhận diện tiêu đề, nội dung, bảng biểu và quan hệ với văn bản ban hành kèm theo.
    2. **Xây dựng cây cấu trúc (Tree Object)**:
       * Tổ chức các node theo quan hệ phân cấp thực tế của văn bản.
       * Lưu loại node, số hiệu, tiêu đề, nội dung, node cha, node con và vị trí nguồn.
       * Cho phép văn bản thiếu một số cấp phân cấp mà không làm parser lỗi.
       * Bảo toàn nội dung không khớp Regex để kiểm tra hoặc gắn vào node phù hợp.
       * Lưu node cuối cùng trước khi kết thúc xử lý từng văn bản.
    3. **Bảo toàn dữ liệu và xử lý ngoại lệ**:
       * Không tự ý sửa hoặc xóa nội dung pháp lý.
       * Không phân loại một dòng thành Khoản/Điểm chỉ dựa trên hình thức ký hiệu nếu ngữ cảnh không phù hợp.
       * Không bỏ sót điều khoản thi hành, điều khoản chuyển tiếp hoặc Phụ lục.
       * Ghi log các dòng chưa phân loại, cấu trúc bất thường, số Điều thiếu hoặc trùng.
       * Khi không thể xác định chắc chắn cấu trúc, đánh dấu cần kiểm tra thay vì âm thầm bỏ qua.
    4. **Kiểm thử và đối chiếu**:
       * Chạy Parser trên toàn bộ 15 văn bản.
       * Đối chiếu số lượng và thứ tự Chương, Mục, Điều, Khoản, Điểm với manifest và kết quả kiểm toán trước đó.
       * Kiểm tra tính đầy đủ của nội dung trước và sau parsing.
       * Xây dựng unit test cho từng loại node, các biến thể định dạng, trường hợp thiếu cấp phân cấp, văn bản rỗng và trường hợp lỗi.
       * Kiểm tra tính ổn định khi chạy lại trên cùng một dữ liệu đầu vào.
  * *Output*:
    * Module `data_pipeline/utils/clean_and_parse_laws.py`.
    * Cây cấu trúc của từng văn bản ở định dạng JSON hoặc Tree object.
    * Báo cáo kiểm thử và đối chiếu cấu trúc `docs/statutory_parsing_audit_report.md`.
    * Danh sách các trường hợp chưa phân loại hoặc cần kiểm tra thủ công.
  * *Tiêu chí hoàn thành*:
    * 15/15 văn bản được xử lý mà không crash.
    * Không có Điều bị bỏ sót mà chưa được phát hiện và giải thích.
    * Nội dung gốc được bảo toàn trong các node hoặc phần nội dung chưa phân loại.
    * Quan hệ cha–con và thứ tự các thành phần pháp lý được kiểm tra chuẩn xác.
    * Các sai lệch cấu trúc được ghi nhận và xử lý minh bạch; chỉ đánh dấu `PASS` khi các kiểm tra chất lượng bắt buộc đều đạt.
  * *Nguyên tắc*: Ưu tiên tính chính xác, khả năng truy vết và bảo toàn nội dung pháp lý. Không đánh đồng việc Parser chạy thành công với việc Parser phân tích đúng toàn bộ văn bản.
* [x] **Task 3.4: Xuất file cấu trúc JSONL (`data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`)**
  * *Hành động*: Xây dựng module `data_pipeline/utils/export_jsonl.py` chuyển đổi 15 cây AST Statutory Tree và metadata thành file JSON Lines chuẩn hóa. Mỗi dòng là 1 Điều luật hoàn chỉnh bảo toàn 100% ngữ cảnh và nội dung:
    `{"record_id": "...", "law_id": "...", "law_name": "...", "domain": "...", "source_file": "...", "source_hash": "...", "part": "...", "chapter": "...", "section": "...", "is_annex": false, "annex_title": null, "article_number": 13, "article_title": "...", "full_content": "...", "clauses": [...], "context_path": [...], "status": "..."}`.
    Thực hiện kiểm định JSONL toàn diện và kiểm toán đối chiếu bảo toàn từ vựng (Word Recall = 100%).
  * *Tiêu chí hoàn thành*: File `parsed_legal_articles.jsonl` hợp lệ, chứa đầy đủ 1.525 Điều luật (1.462 Điều thân + 63 Điều Phụ lục), 100% tests kiểm định đạt.
* [x] **Task 3.5: Validation & Coverage Check — Đối soát độ bao phủ Điều luật**
  * *Hành động*: Xây dựng tệp Ground-Truth chuẩn `data_pipeline/data/validation/expected_articles.json` và module `data_pipeline/utils/validate_coverage.py`. Thực hiện đối soát định danh chi tiết (Set-level Coverage) giữa Nguồn gốc, AST và JSONL. Đo lường tỷ lệ Coverage thực tế, phát hiện `missing_articles`, `duplicate_articles`, `unexpected_articles`. Xuất báo cáo khoa học `docs/coverage_report.md` và kiểm thử tự động `tests/test_coverage_validation.py`.
  * *Tiêu chí hoàn thành*: 100% văn bản có nguồn đối soát xác minh; Coverage thực tế đạt 100.0%, 0 thiếu, 0 thừa, 0 trùng. Hoàn tất toàn bộ Giai đoạn 3.

---

### 🟢 GIAI ĐOẠN 4: THUẬT TOÁN STRUCTURE-AWARE CHUNKING (Tasks 4.1 - 4.4)

* [x] **Task 4.1: Cài đặt logic Context Header Injection (Bổ sung tiền tố định danh & 4 nguyên tắc bảo toàn)** [x] (ĐÃ HOÀN THÀNH)
  * *Hành động*: Xây dựng hàm `inject_context_header(article_metadata, content) -> str` định dạng Header linh hoạt theo cấu trúc: `[VĂN BẢN: {law_name} ({law_id}) | LĨNH VỰC: {domain} | {chapter} | {section} | ĐIỀU {article_number}: {article_title}]\n\n{content}`. Tích hợp đầy đủ 4 nguyên tắc kỹ thuật: (1) Đo token trên chính `chunk_text` hoàn chỉnh bằng BAAI/bge-m3; (2) Fallback ngắt an toàn tại ranh giới câu/đoạn; (3) Tái lặp và bảo toàn phần dẫn nhập Khoản; (4) Tách biệt hoàn toàn Header văn bản và Payload có cấu trúc cho Qdrant.
  * *Tiêu chí hoàn thành*: Module `data_pipeline/utils/structure_aware_chunker.py` và `backend/src/splitter.py` hoạt động chính xác, 15/15 unit test cases đạt 100% PASS. (Đã hoàn thành)
* [x] **Task 4.2: Cài đặt logic Sub-article Splitter (Structure-Aware Chunking 4 cấp)** [x] (ĐÃ HOÀN THÀNH)
  * *Hành động*: Xây dựng thuật toán phân đoạn theo 4 cấp phân cấp: `article` (toàn điều $\le 800$ tokens), `clause_group` (gom nhóm khoản $\le 600 - 800$ tokens), `point_group` (gom nhóm điểm khi khoản $> 800$ tokens kèm câu dẫn nhập), `sentence_fallback` (ngắt an toàn tại ranh giới câu/đoạn). Tính token trên toàn bộ `chunk_text` đã tiêm Header bằng tokenizer `BAAI/bge-m3`. Tích hợp `segment_full_content_into_clauses` bảo toàn 100.0% Word Recall.
  * *Tiêu chí hoàn thành*: Module tích hợp tại `data_pipeline/utils/structure_aware_chunker.py` và `backend/src/splitter.py`, bộ test `tests/test_sub_article_splitter.py` đạt 100% PASS (9/9), kiểm định trên 1.525 Điều luật sinh 1815 chunks với 100.0% Word Recall và xuất báo cáo `docs/chunking_validation_report.md`. (Đã hoàn thành)
* [x] **Task 4.3: Xây dựng script xuất dữ liệu `legal_chunks.jsonl` (Single Source of Truth cho Qdrant & BM25)** [x] (ĐÃ HOÀN THÀNH)
  * *Hành động*: Xây dựng module `data_pipeline/utils/export_chunks.py` đọc 1.525 records từ `02_cleaned/parsed_legal_articles.jsonl`, tái sử dụng trực tiếp logic phân đoạn `split_article_to_chunks` từ Task 4.2 và metadata từ `data_pipeline/data/law_metadata.json`. Đo/xác nhận lại `token_count` qua `BAAI/bge-m3`, kiểm tra tính đầy đủ schema, định danh `chunk_id` ổn định, áp dụng cơ chế Atomic Write qua file `.tmp` trước khi thay thế vào `data_pipeline/data/03_chunks/legal_chunks.jsonl`.
  * *Tiêu chí hoàn thành*: File `legal_chunks.jsonl` được tạo thành công (1815 chunks), 100% cú pháp JSONL hợp lệ, bảo toàn 100.0% Word Recall, đầy đủ metadata, sẵn sàng cho Qdrant Vector DB và BM25 index. Suite test `tests/test_export_chunks.py` đạt 100% PASS (9/9). (Đã hoàn thành)
* [ ] **Task 4.4: Thống kê và trực quan hóa phân bố độ dài Token của các Chunks**
  * *Hành động*: Viết script in ra min_tokens, max_tokens, avg_tokens của tập chunks (đảm bảo phù hợp hoàn hảo với context window của BGE-M3).
  * *Tiêu chí hoàn thành*: Có bảng phân tích độ dài token.

---

### 🟢 GIAI ĐOẠN 5: XÂY DỰNG SFT DATASET & BENCHMARK GROUND-TRUTH (Tasks 5.1 - 5.5)

* [ ] **Task 5.1: Thiết kế bộ khung Benchmark Ground-Truth Test Set 150 câu hỏi**
  * *Hành động*: Định nghĩa cấu trúc Schema JSON cho `tests/benchmarks/benchmark_150_questions.json`:
    `{"id": 1, "domain": "lao_dong", "category": "direct|scenario|negative", "question": "...", "ground_truth_answer": "...", "relevant_articles": [...]}`
  * *Tiêu chí hoàn thành*: Schema hoàn chỉnh.
* [ ] **Task 5.2: Soạn thảo 150 câu hỏi kiểm thử chia theo 3 lĩnh vực (50 Lao động, 50 Giáo dục, 50 Thuê trọ)**
  * *Hành động*:
    * 40% câu hỏi tra cứu trực tiếp (Direct Query).
    * 40% câu hỏi tình huống thực tế phức tạp (Scenario-based Multi-hop).
    * 20% câu hỏi bẫy / kiểm tra ảo giác (Negative / Out-of-scope Questions).
  * *Tiêu chí hoàn thành*: 150 câu hỏi có đáp án chuẩn và danh sách điều luật trích dẫn chuẩn xác 100%.
* [x] **Task 5.3: Viết script `create_sft_dataset.py` sinh tập dữ liệu huấn luyện SFT**
  * *Hành động*: Tạo 2.500 - 3.000 mẫu `Instruction - Input - Output` dựa trên các chunks đã làm sạch.
  * *Tiêu chí hoàn thành*: Mỗi mẫu có cấu trúc trả lời 3 phần (Kết luận -> Căn cứ pháp lý -> Lời khuyên).
* [ ] **Task 5.4: Kiểm duyệt chất lượng dữ liệu SFT (Data Quality Audit)**
  * *Hành động*: Lọc bỏ các mẫu trùng lặp, câu trả lời bị cụt hoặc sai trích dẫn điều luật.
  * *Tiêu chí hoàn thành*: Tập dữ liệu SFT sạch và chuẩn format.
* [ ] **Task 5.5: Phân chia tập dữ liệu huấn luyện (`sft_train.jsonl` và `sft_val.jsonl`)**
  * *Hành động*: Chia ngẫu nhiên theo tỷ lệ 88% Train (~2.200 mẫu) và 12% Validation (~300 mẫu).
  * *Tiêu chí hoàn thành*: 2 file JSONL sẵn sàng trong `llm_finetuning_serving/data_processing/`.

---

### 🟢 GIAI ĐOẠN 6: XÂY DỰNG HYBRID RAG RETRIEVAL ENGINE & VECTOR DB (Tasks 6.1 - 6.5)

* [ ] **Task 6.1: Cấu hình Qdrant Vector Collection (`backend/src/vectorize.py`)**
  * *Hành động*: Tạo collection `legal_scoped_collection` (Size: 1024, Distance: Cosine, On-disk payload: true). Tạo Payload Index trên các trường `domain`, `law_id`, `article_number`.
  * *Tiêu chí hoàn thành*: Collection sẵn sàng trên Qdrant DB.
* [ ] **Task 6.2: Viết script import dữ liệu Embedding (`backend/import_data.py` & `import_data.sh`)**
  * *Hành động*: Load model `BAAI/bge-m3`, encode toàn bộ `legal_chunks.jsonl` theo batch và nạp vào Qdrant.
  * *Tiêu chí hoàn thành*: 100% chunks được nạp vào Qdrant thành công.
* [ ] **Task 6.3: Cài đặt BM25 Lexical Index với bộ tách từ tiếng Việt (`backend/src/search.py`)**
  * *Hành động*: Tách từ bằng `pyvi` hoặc `underthesea`, tạo inverted index BM25Okapi trên toàn bộ corpus.
  * *Tiêu chí hoàn thành*: BM25 search trả về đúng kết quả khi tìm chính xác từ khóa như *"Điều 115"*, *"học phí"*.
* [ ] **Task 6.4: Cài đặt thuật toán kết hợp Hybrid Search (Reciprocal Rank Fusion - RRF)**
  * *Hành động*: Kết hợp thứ hạng từ Dense Vector Search và BM25 theo công thức $RRF(d) = \sum \frac{1}{60 + rank(d)}$.
  * *Tiêu chí hoàn thành*: Endpoint tìm kiếm trả về danh sách tài liệu tổng hợp tối ưu.
* [ ] **Task 6.5: Tích hợp Cross-Encoder Reranker (`backend/src/rerank.py`)**
  * *Hành động*: Load `BAAI/bge-reranker-large` (hoặc `bge-reranker-base`), nhận Top 15 từ Hybrid Search và xếp hạng lại lấy Top 3 chunks có điểm liên quan cao nhất.
  * *Tiêu chí hoàn thành*: Thời gian rerank < 100ms trên CPU/GPU.

---

### 🟢 GIAI ĐOẠN 7: FINE-TUNING SLM VỚI UNSLOTH / LORA (Tasks 7.1 - 7.5)

* [ ] **Task 7.1: Thiết lập môi trường huấn luyện Unsloth trên GPU (Colab/Server)**
  * *Hành động*: Chuẩn bị script môi trường cài đặt `unsloth`, `torch`, `transformers`, `triton`.
  * *Tiêu chí hoàn thành*: GPU nhận diện thành công Unsloth FastLanguageModel.
* [ ] **Task 7.2: Viết script huấn luyện `llm_finetuning_serving/finetune/train_llama.py`**
  * *Hành động*:
    * Base model: `unsloth/Llama-3.2-3B-Instruct` hoặc `unsloth/Qwen2.5-3B-Instruct`.
    * Cấu hình LoRA: $r=16, \alpha=32$, target: all linear layers, 4-bit quantization, lr=2e-4, 3 epochs.
  * *Tiêu chí hoàn thành*: Script huấn luyện chạy trơn tru, không bị lỗi Out of Memory (OOM).
* [ ] **Task 7.3: Theo dõi loss và đánh giá trên tập Validation (`sft_val.jsonl`)**
  * *Hành động*: Ghi log quá trình huấn luyện bằng Wandb, theo dõi biểu đồ loss giảm đều.
  * *Tiêu chí hoàn thành*: Validation loss hội tụ tốt, không bị hiện tượng overfitting.
* [ ] **Task 7.4: Merge LoRA weights và xuất mô hình hoàn chỉnh**
  * *Hành động*: Merge adapter vào base model bằng `model.save_pretrained_merged(...)`, xuất định dạng 16-bit và GGUF Q4_K_M.
  * *Tiêu chí hoàn thành*: Thư mục mô hình độc lập `vietnamese-legal-slm-3b-merged` sẵn sàng sử dụng.
* [ ] **Task 7.5: Viết script phục vụ mô hình (`llm_finetuning_serving/serving/serve_model.py`)**
  * *Hành động*: Thiết lập API serving tương thích chuẩn OpenAI `/v1/chat/completions` (sử dụng vLLM hoặc Ollama hoặc FastAPI).
  * *Tiêu chí hoàn thành*: Gửi request test suy luận và nhận về câu trả lời chuẩn tiếng Việt trong < 1.5 giây.

---

### 🟢 GIAI ĐOẠN 8: TÍCH HỢP REACT AGENT, BACKEND API & FRONTEND (Tasks 8.1 - 8.5)

* [ ] **Task 8.1: Xây dựng Query Rewriter & Classifier (`backend/src/query_rewriter.py`)**
  * *Hành động*: Nhận diện domain (`lao_dong`, `giao_duc`, `thue_tro`), mở rộng tiếng lóng/ngôn ngữ tự nhiên đời thường thành từ khóa pháp lý chuẩn.
  * *Tiêu chí hoàn thành*: Tối ưu hóa câu hỏi người dùng trước khi gửi vào RAG engine.
* [ ] **Task 8.2: Xây dựng Tools tra cứu cho Agent (`backend/src/legal_tools.py`)**
  * *Hành động*: Viết `search_legal_docs_tool` và `check_validity_tool`.
  * *Tiêu chí hoàn thành*: Tools trả về dữ liệu chuẩn Pydantic schema.
* [ ] **Task 8.3: Xây dựng ReAct Agent & LLM Controller (`backend/src/agent.py`, `brain.py`)**
  * *Hành động*: Xây dựng vòng lặp Thought-Action-Observation và System Prompt chống ảo giác (Grounding constraint).
  * *Tiêu chí hoàn thành*: Agent trích dẫn chính xác nguồn luật và từ chối trả lời nếu câu hỏi nằm ngoài phạm vi tài liệu.
* [ ] **Task 8.4: Hoàn thiện REST API Backend (`backend/src/app.py`)**
  * *Hành động*: Xây dựng các endpoints:
    * `POST /chat`: Nhận tin nhắn, trả về câu trả lời kèm `sources` (citations).
    * `POST /search`: Tìm kiếm văn bản.
    * `GET /health`: Health check hệ thống.
  * *Tiêu chí hoàn thành*: API tài liệu hóa đầy đủ qua Swagger UI (`/docs`).
* [ ] **Task 8.5: Phát triển giao diện người dùng Streamlit (`frontend/chat_interface.py`)**
  * *Hành động*:
    * Giao diện chat hiện đại, hỗ trợ chọn bộ lọc theo lĩnh vực.
    * Hiển thị Accordion / Badge xem chi tiết điều luật trích dẫn nguồn (kèm điểm số tin cậy).
  * *Tiêu chí hoàn thành*: Giao diện web chạy tại `localhost:8501`, trải nghiệm mượt mà.

---

### 🟢 GIAI ĐOẠN 9: THỰC NGHIỆM KHOA HỌC, BENCHMARK & ĐO LƯỜNG RAGAS (Tasks 9.1 - 9.4)

* [ ] **Task 9.1: Viết script đo lường hiệu năng Retrieval (`tests/test_retrieval_metrics.py`)**
  * *Hành động*: Chạy 150 câu hỏi benchmark trên 4 chế độ: (1) Vector Only, (2) BM25 Only, (3) Hybrid RRF, (4) Hybrid + Reranker.
  * *Tiêu chí hoàn thành*: Tính toán chính xác $\text{Hit@1}, \text{Hit@3}, \text{Hit@5}, \text{MRR@5}, \text{NDCG@5}$.
* [ ] **Task 9.2: Viết script đánh giá Generation bằng RAGAS (`tests/test_ragas_evaluation.py`)**
  * *Hành động*: Đo lường 4 chỉ số:
    * **Faithfulness** (Độ trung thực - chống ảo giác)
    * **Answer Relevance** (Độ liên quan câu trả lời)
    * **Context Precision** (Độ chuẩn xác ngữ cảnh)
    * **Context Recall** (Độ bao phủ ngữ cảnh)
  * *Tiêu chí hoàn thành*: Xuất ra file kết quả `ragas_scores.json`.
* [ ] **Task 9.3: Thực hiện thí nghiệm Ablation Study so sánh 4 mô hình (`tests/run_ablation_study.py`)**
  * *Hành động*: So sánh hiệu năng giữa:
    * **M1: Base SLM (Zero-shot)**
    * **M2: Base SLM + Basic RAG (Fixed-size)**
    * **M3: SFT SLM (Không RAG)**
    * **M4: Proposed Method (SFT SLM + Structure-Aware Hybrid RAG + Reranker)**
  * *Tiêu chí hoàn thành*: Ma trận số liệu so sánh đối chứng hoàn chỉnh.
* [ ] **Task 9.4: Vẽ biểu đồ học thuật & Tổng hợp bảng số liệu (`docs/evaluation_results_summary.md`)**
  * *Hành động*: Viết script matplotlib/seaborn vẽ biểu đồ so sánh HitRate, RAGAS radar chart, biểu đồ độ trễ suy luận.
  * *Tiêu chí hoàn thành*: Các hình ảnh biểu đồ và bảng Markdown được lưu trữ trong `docs/`.

---

### 🟢 GIAI ĐOẠN 10: VIẾT BÁO CÁO NCKH / PAPER & ĐÓNG GÓI MÃ NGUỒN (Tasks 10.1 - 10.3)

* [ ] **Task 10.1: Soạn thảo bản thảo Báo cáo Nghiên cứu Khoa học (`docs/research_paper_draft.md`)**
  * *Hành động*: Viết đầy đủ 6 chương chuẩn học thuật:
    * *Chương 1: Mở đầu & Tính cấp thiết (Đặt vấn đề đối với sinh viên/người lao động).*
    * *Chương 2: Tổng quan nghiên cứu (RAG, Legal NLP tiếng Việt).*
    * *Chương 3: Phương pháp đề xuất (Structure-Aware Chunking, Hybrid RRF, SFT LoRA).*
    * *Chương 4: Thực nghiệm & Phân tích kết quả (Bảng số liệu, biểu đồ so sánh, phân tích các case study thực tế).*
    * *Chương 5: Giới hạn & Hướng phát triển (Xử lý hiệu lực văn bản theo thời gian).*
    * *Chương 6: Kết luận.*
  * *Tiêu chí hoàn thành*: Tài liệu báo cáo khoa học hoàn chỉnh, logic chặt chẽ.
* [ ] **Task 10.2: Viết `README.md` chính của dự án hướng dẫn tái lập kết quả (Reproducibility)**
  * *Hành động*: Hướng dẫn chi tiết cách cài đặt, chạy dữ liệu, chạy benchmark và chạy web app chỉ bằng các lệnh đơn giản.
  * *Tiêu chí hoàn thành*: Bất kỳ người khác tải code về đều có thể chạy lại ra đúng kết quả.
* [ ] **Task 10.3: Kiểm thử toàn diện End-to-End & Đóng gói hoàn tất đề tài**
  * *Hành động*: Chạy kiểm thử tự động toàn bộ test suite `pytest tests/`, dọn dẹp mã nguồn sạch sẽ.
  * *Tiêu chí hoàn thành*: 100% tests pass, mã nguồn sẵn sàng nộp/bảo vệ NCKH.

---

## 📅 BẢNG TỔNG KẾT TIẾN ĐỘ 10 GIAI ĐOẠN

| Giai đoạn | Số lượng Tasks | Nội dung trọng tâm | Trạng thái |
| :--- | :---: | :--- | :---: |
| **Giai đoạn 1** | 5 tasks (1.1 - 1.5) | Khởi tạo dự án mới, cấu trúc cây thư mục & setup Docker/DB | ⏳ Chờ bắt đầu |
| **Giai đoạn 2** | 4 tasks (2.1 - 2.4) | Thu thập 12 văn bản luật thô 3 lĩnh vực (Lao động, Giáo dục, Thuê trọ) | ⏳ Chờ bắt đầu |
| **Giai đoạn 3** | 5 tasks (3.1 - 3.5) | Parser làm sạch & bóc tách JSONL theo Điều/Khoản | ⏳ Chờ bắt đầu |
| **Giai đoạn 4** | 4 tasks (4.1 - 4.4) | Cài đặt thuật toán Structure-Aware Chunking | ⏳ Chờ bắt đầu |
| **Giai đoạn 5** | 5 tasks (5.1 - 5.5) | Soạn Benchmark 150 câu hỏi & tạo SFT dataset | ⏳ Chờ bắt đầu |
| **Giai đoạn 6** | 5 tasks (6.1 - 6.5) | Index Qdrant, Hybrid Search (BGE-M3 + BM25) + Reranker | ⏳ Chờ bắt đầu |
| **Giai đoạn 7** | 5 tasks (7.1 - 7.5) | Fine-tuning LLaMA-3.2 / Qwen trên Unsloth & Serving | ⏳ Chờ bắt đầu |
| **Giai đoạn 8** | 5 tasks (8.1 - 8.5) | Hoàn thiện ReAct Agent, API FastAPI & UI Streamlit | ⏳ Chờ bắt đầu |
| **Giai đoạn 9** | 4 tasks (9.1 - 9.4) | Chạy Benchmark, đo RAGAS & lập bảng Ablation Study | ⏳ Chờ bắt đầu |
| **Giai đoạn 10**| 3 tasks (10.1 - 10.3)| Viết bài báo cáo NCKH & đóng gói mã nguồn | ⏳ Chờ bắt đầu |
| **TỔNG CỘNG** | **45 tasks** | **Toàn bộ đề tài Nghiên cứu Khoa học** | ⏳ Chờ bắt đầu |

---

## 🚀 ĐỀ XUẤT BẮT ĐẦU NGAY

Khi bạn duyệt bản kế hoạch chi tiết này, chúng ta sẽ bắt tay thực hiện ngay **Giai đoạn 1 (Tasks 1.1 -> 1.5)**:
* Khởi tạo thư mục `legal_chatbot_nckh/`
* Dựng toàn bộ cây thư mục chuẩn
* Tạo các file `.env`, `requirements.txt` và `database/docker-compose.yml`
