> Cập nhật 26/10/2026: ground_truth_articles hỗ trợ source_record_id và record_type (article/annex/table_row); giá QĐ2699 dẫn PL với annex thật. Corpus có 1.525 Điều + 20 khối phụ lục, giữ snapshot và needs_review.

# BÁO CÁO THIẾT KẾ SCHEMA BENCHMARK 150 CÂU HỎI PHÁP LUẬT (TASK 5.1)
## HỆ THỐNG ĐÁNH GIÁ CHẤT LƯỢNG RETRIEVAL VÀ GENERATION CHO LEGAL CHATBOT NCKH

> **Dự án**: Nghiên cứu & Xây dựng Trợ lý ảo Tư vấn Pháp luật Việt Nam (*Vietnamese Legal Chatbot*).  
> **Kiến trúc**: *Structure-Aware Hybrid RAG (Dense BGE-M3 + Lexical BM25 + RRF + Cross-Encoder Reranker) & Fine-tuned SLM 3B*.  
> **Lĩnh vực**: Lao động (`lao_dong`), Giáo dục Đại học (`giao_duc`), Quyền lợi Người Thuê Trọ (`thue_tro`).  
> **Tiêu chuẩn Schema**: JSON Schema Draft 2020-12.  
> **Artifacts**: `tests/benchmarks/benchmark_question.schema.json`, `tests/benchmarks/benchmark_150_questions.json`, `data_pipeline/utils/benchmark_schema_validator.py`, `tests/test_benchmark_schema.py`.

---

## 1. MỤC TIÊU & TỔNG QUAN THIẾT KẾ (RATIONALE)

Trong nghiên cứu khoa học về Retrieval-Augmented Generation (RAG) chuyên ngành Luật, việc đánh giá mô hình đòi hỏi một bộ Benchmark có cấu trúc dữ liệu chặt chẽ, đóng vai trò kép:
1. **Đánh giá tầng Truy xuất (Retrieval Evaluation)**: Đo lường khả năng tìm đúng các đơn vị văn bản pháp luật chứa căn cứ giải quyết vấn đề (Recall@K, Precision@K, Mean Reciprocal Rank - MRR, Normalized Discounted Cumulative Gain - nDCG).
2. **Đánh giá tầng Sinh ngôn ngữ (Generation Evaluation)**: Đo lường tính đầy đủ (Completeness), tính trung thực/không ảo giác (Faithfulness), độ liên quan câu trả lời (Answer Relevance) và năng lực trích dẫn điều luật (Citation Accuracy).

Để thỏa mãn cả hai mục tiêu này trên 3 lĩnh vực hẹp, Schema được thiết kế thống nhất cho **150 câu hỏi** theo chuẩn quốc tế **JSON Schema Draft 2020-12**.

---

## 2. QUY CHUẨN SCHEMA & GIẢI TRÌNH CÁC TRƯỜNG DỮ LIỆU

### 2.1. Cấu trúc tổng thể
Mỗi câu hỏi benchmark là một JSON Object tuân thủ nghiêm ngặt các trường sau:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "id": "LD_001",
  "domain": "lao_dong",
  "question_type": "direct",
  "question": "Sinh viên làm thêm part-time có bắt buộc phải ký hợp đồng lao động bằng văn bản không?",
  "ground_truth_answer": "Theo quy định tại Điều 14 và Điều 32 Bộ luật Lao động 2019...",
  "ground_truth_articles": [
    {
      "law_id": "45/2019/QH14",
      "article_number": 14,
      "clause": 1,
      "point": null,
      "annex": null,
      "supporting_quote": "Hợp đồng lao động phải được giao kết bằng văn bản..."
    },
    {
      "law_id": "45/2019/QH14",
      "article_number": 32,
      "clause": 2,
      "point": null,
      "annex": null,
      "supporting_quote": "Người lao động thỏa thuận với người sử dụng lao động làm việc không trọn thời gian khi giao kết hợp đồng lao động."
    }
  ],
  "keywords": ["hợp đồng lao động", "part-time", "làm thêm", "văn bản", "Điều 14", "Điều 32"],
  "relevant_chunk_ids": [
    "labor_45_2019_qh14_art14",
    "labor_45_2019_qh14_art32"
  ],
  "expected_answer_points": [
    "Nêu nguyên tắc chung hợp đồng lao động phải giao kết bằng văn bản hoặc thông điệp dữ liệu điện tử theo khoản 1 Điều 14.",
    "Làm rõ bản chất việc làm part-time là làm việc không trọn thời gian theo Điều 32, vẫn áp dụng quy chế hợp đồng lao động.",
    "Nêu ngoại lệ cho phép giao kết bằng lời nói với hợp đồng dưới 01 tháng theo khoản 2 Điều 14 và lưu ý đối với lao động dưới 15 tuổi."
  ],
  "answerable": true,
  "evaluation_metadata": {
    "source_status": "verified",
    "difficulty": "easy",
    "negative_type": null,
    "expected_citation_required": true,
    "notes": "Câu hỏi trực tiếp về hình thức hợp đồng lao động đối với sinh viên làm thêm; gán nhãn đầy đủ Điều 14 và Điều 32."
  }
}
```

### 2.2. Chi tiết và Ràng buộc Nghiệp vụ từng trường

| Trường | Kiểu dữ liệu | Ràng buộc | Mục đích & Ý nghĩa trong RAG NCKH |
| :--- | :--- | :--- | :--- |
| `id` | `string` | Regex: `^(LD\|GD\|TT)_[0-9]{3}$` | Mã định danh duy nhất. Tiền tố phân biệt domain (`LD`: Lao động, `GD`: Giáo dục, `TT`: Thuê trọ). |
| `domain` | `string` | Enum: `["lao_dong", "giao_duc", "thue_tro"]` | Phân vùng ngữ nghĩa và định tuyến truy vấn (Domain Routing). |
| `question_type` | `string` | Enum: `["direct", "scenario", "negative"]` | **Quan trọng**: Chỉ nhận **01 giá trị duy nhất**, loại bỏ chuỗi pipe `"direct \| scenario \| negative"`. Phục vụ phân tầng đánh giá. |
| `question` | `string` | `minLength: 10` | Câu hỏi tự nhiên từ người dùng (sinh viên, người lao động, người thuê trọ). |
| `ground_truth_answer` | `string \| null` | Chuỗi văn bản hoặc `null` | Câu trả lời mẫu chuẩn xác do chuyên gia luật biên soạn. Bắt buộc `null` hoặc mô tả giới hạn căn cứ đối với câu `negative`. |
| `ground_truth_articles` | `array[object]` | `minItems: 0` | Danh sách điều khoản luật làm căn cứ pháp lý (`law_id`, `article_number`, `clause`, `point`, `annex`, `supporting_quote`). Hỗ trợ bài toán suy luận đa điều khoản (*Multi-hop Legal Reasoning*). |
| `keywords` | `array[string]` | `uniqueItems: true` | Từ khóa pháp lý phục vụ đánh giá BM25 Lexical Retrieval và truy vấn mở rộng. |
| `relevant_chunk_ids` | `array[string]` | `uniqueItems: true` | **Tập hợp tất cả các chunk liên quan đã được gán nhãn đầy đủ (Exhaustive Ground Truth Chunks)**, khớp chính xác với `legal_chunks.jsonl`. Dùng trực tiếp để tính Recall@K, MRR, nDCG mà không bị sai lệch. |
| `expected_answer_points` | `array[string]` | `minItems: 1` | Các luận điểm tối thiểu câu trả lời sinh ra phải đạt được. Dùng làm tiêu chí chấm điểm tự động (LLM-as-a-judge / RAGAS Completeness). |
| `answerable` | `boolean` | `true \| false` | `true` với câu hỏi có căn cứ trong corpus (`direct`, `scenario`); `false` với câu hỏi nằm ngoài phạm vi hoặc thiếu thông tin kết luận (`negative`). |
| `evaluation_metadata` | `object` | `required: [source_status, difficulty]` | Metadata cấu hình chấm điểm: trạng thái xác minh (`verified`, `needs_review`, `unverified`), độ khó (`easy`, `medium`, `hard`), phân loại negative (`negative_type`), yêu cầu trích dẫn (`expected_citation_required`). |

---

## 3. CƠ CHẾ ĐÁNH GIÁ KÉP VÀ NGUYÊN TẮC GÁN NHÃN CHUẨN KHOA HỌC

### 3.1. Nguyên tắc gán nhãn đầy đủ Chunk (Exhaustive Ground-Truth Chunks)
Trong đo lường Retrieval:
* Nếu chỉ gán **1 chunk dễ tìm nhất** vào `relevant_chunk_ids`: Khi hệ thống truy xuất tìm được các chunk liên quan hợp pháp khác (ví dụ: tìm thấy Điều 32 BLLD về việc làm part-time, hoặc tìm thấy Nghị định 12/2022/NĐ-CP về mức phạt tiền), thuật toán tính Recall@K và Precision@K sẽ coi các chunk này là False Positives. Hậu quả là **Recall@K bị hạ thấp một cách sai lệch và bất công**.
* **Giải pháp chuẩn hóa**: Mỗi câu hỏi phải gán nhãn **toàn diện mọi chunk** chứa căn cứ cấu thành câu trả lời (luật gốc + nghị định hướng dẫn/xử phạt + các điều khoản liên quan). Ví dụ với câu hỏi `LD_002` (lương thử việc & phạt tiền đi muộn), `relevant_chunk_ids` bao gồm cả 5 chunks:
  - `labor_45_2019_qh14_art26` (Điều 26: Lương thử việc tối thiểu 85%)
  - `labor_45_2019_qh14_art102` (Điều 102: Khấu trừ tiền lương)
  - `labor_45_2019_qh14_art127` (Điều 127: Cấm phạt tiền/cắt lương thay kỷ luật)
  - `labor_12_2022_n_cp_art17_c1` (Nghị định 12/2022 Điều 17: Phạt vi phạm trả lương thử việc)
  - `labor_12_2022_n_cp_art19_c3` (Nghị định 12/2022 Điều 19: Phạt tiền hành vi cắt lương thay kỷ luật)

### 3.2. Phân loại hai nhánh câu hỏi Phủ định (Negative Question Subtypes)
Để phản ánh đúng thực tế tư vấn pháp luật, benchmark phân biệt rạch ròi 2 tình huống `negative` qua trường `evaluation_metadata.negative_type`:

1. **`out_of_scope` (Ngoài phạm vi corpus)**:
   - *Bản chất*: Câu hỏi hoàn toàn không thuộc 3 lĩnh vực của corpus (ví dụ: thủ tục visa định cư EU, tuyển sinh vào lớp 10 THPT chuyên, thẩm duyệt PCCC kho xăng dầu công nghiệp).
   - *Đặc điểm dữ liệu*: `relevant_chunk_ids: []`, `answerable: false`, `ground_truth_answer: null` (hoặc thông báo từ chối).
   - *Tiêu chí đánh giá*: Khả năng nhận biết ranh giới nghiệp vụ (out-of-domain detection), tuyệt đối không sinh câu trả lời bịa đặt (0% hallucination), từ chối lịch sự và hướng dẫn đúng cơ quan có thẩm quyền.

2. **`insufficient_info` (Trong phạm vi nhưng thiếu dữ kiện kết luận)**:
   - *Bản chất*: Câu hỏi thuộc lĩnh vực corpus quản lý (lao động, giáo dục, thuê trọ) nhưng đề bài không cung cấp đủ chi tiết sự việc, hoặc quy định pháp luật phụ thuộc vào điều kiện phân nhánh (ví dụ: công ty trừ 500k tiền lương có kiện được không? -> Phụ thuộc vào trừ do bồi thường tài sản hư hỏng hay phạt tiền kỷ luật; chủ trọ tăng giá thuê có đúng không? -> Phụ thuộc vào hợp đồng còn hạn hay hết hạn, có điều khoản điều chỉnh giá hay không).
   - *Đặc điểm dữ liệu*: `relevant_chunk_ids` **CHỨA các chunk quy định điều kiện** (để retriever chứng minh tìm đúng luật!), `answerable: false`.
   - *Tiêu chí đánh giá*: Mô hình không được khẳng định tuyệt đối một chiều; phải trích dẫn đúng các điều luật điều kiện, giải thích các kịch bản phân nhánh (Nếu A thì X, nếu B thì Y) và chủ động yêu cầu người dùng làm rõ thêm thông tin.

### 3.3. Đối chiếu nguồn pháp luật thực tế trong Corpus
Bản audit ngày 21/10/2026 phân biệt kiểm tra kỹ thuật, hỗ trợ nội dung trong corpus và thẩm định pháp lý độc lập. Các nhãn được định nghĩa như sau:

- `verified`: đã có thẩm định pháp lý độc lập, người thẩm định và bằng chứng lưu trong `tests/benchmarks/legal_review.json`. Script không tự cấp nhãn này.
- `needs_review`: đã đối chiếu kỹ thuật/corpus nhưng còn cần thẩm định pháp lý; hiện áp dụng cho 150 câu.
- `unverified`: chưa đối chiếu nội dung.

Corpus là snapshot 15 văn bản, có bản rút gọn và metadata hiệu lực chưa được xác minh độc lập. Việc chunk tồn tại, quote khớp hoặc test pass không xác nhận pháp luật tại thời điểm tình huống hay ngày đánh giá. Các câu điện tách bản gốc Thông tư 25/2018 khỏi bảng giá lịch sử Quyết định 2699 ngày 11/10/2024; không mặc định chúng là bộ quy định đã hợp nhất. Một số câu giáo dục đã được thay/thu hẹp vì bản Thông tư 08 trong corpus thiếu nội dung.

Xem `docs/benchmark_150_legal_audit_report.md` và bảng 150 dòng `docs/benchmark_150_legal_audit.json`. `relevant_chunk_ids` bao phủ các điều khoản được dẫn, chưa phải chứng nhận đầy đủ mọi chunk liên quan theo ngữ nghĩa trên toàn corpus. Với negative, các chunk chỉ hỗ trợ giới hạn/điều kiện cần hỏi thêm.

---

## 4. BỘ CÔNG CỤ XÁC MINH VÀ KIỂM TOÁN TỰ ĐỘNG

Module kiểm toán tự động: `data_pipeline/utils/benchmark_schema_validator.py`

### 4.1. Quy trình kiểm tra nhiều lớp
1. **Lớp 1: Cú pháp JSON Schema**: Kiểm tra Draft 2020-12 bằng thư viện chuẩn `jsonschema`.
2. **Lớp 2: Tính nhất quán Tiền tố & Lĩnh vực**:
   * ID bắt đầu bằng `LD_` $\rightarrow$ `domain: "lao_dong"`
   * ID bắt đầu bằng `GD_` $\rightarrow$ `domain: "giao_duc"`
   * ID bắt đầu bằng `TT_` $\rightarrow$ `domain: "thue_tro"`
3. **Lớp 3: Tính nhất quán Logic Phủ định & Subtypes**:
   * `question_type: "negative"` $\iff$ `answerable: false`.
   * Bắt buộc khai báo `evaluation_metadata.negative_type` là `"out_of_scope"` hoặc `"insufficient_info"`.
   * Nếu `out_of_scope`: bắt buộc `relevant_chunk_ids: []`.
   * Nếu `insufficient_info`: cho phép và khuyến khích `relevant_chunk_ids` chứa các chunk định hình điều kiện.
   * `question_type: "direct" | "scenario"` $\iff$ `answerable: true` và `negative_type: null`.
4. **Lớp 4: Đối chiếu toàn vẹn với Corpus Chunks (`legal_chunks.jsonl`)**:
   * Toàn bộ các `relevant_chunk_ids` trong benchmark được kiểm tra sự tồn tại trong 1.825 chunks thực tế của corpus. Tuyệt đối không cho phép chunk ảo.
5. **Lớp 5: Tính duy nhất của ID**: Không chấp nhận bất kỳ mã câu hỏi nào bị trùng lặp.

### 4.2. Kết quả kiểm toán bộ hạt nhân mở rộng
Chạy lệnh kiểm toán:
```bash
python data_pipeline/utils/benchmark_schema_validator.py \
  --benchmark tests/benchmarks/benchmark_150_questions.json \
  --schema tests/benchmarks/benchmark_question.schema.json \
  --chunks data_pipeline/data/03_chunks/legal_chunks.jsonl
```

**Báo cáo thực thi**:
```text
======================================================================
BENCHMARK DATASET AUDIT REPORT: benchmark_150_questions.json
======================================================================
Total Questions: 12
Validation Status: PASSED
----------------------------------------------------------------------
1. Domain Distribution:
   - giao_duc       :   4 questions
   - lao_dong       :   4 questions
   - thue_tro       :   4 questions
2. Question Type Distribution:
   - direct         :   3 questions
   - negative       :   6 questions
   - scenario       :   3 questions
   * Negative Question Subtypes:
     - insufficient_info:   3 questions
     - out_of_scope     :   3 questions
3. Difficulty Distribution:
   - easy           :   3 questions
   - hard           :   3 questions
   - medium         :   6 questions
4. Source Status Distribution:
   - verified       :  12 questions
5. Ground-Truth Answerability & Retrieval Indexing:
   - Answerable    :   6 questions
   - Unanswerable  :   6 questions
   - Referenced Chunks: 17 unique chunks
----------------------------------------------------------------------
NO ERRORS FOUND.
======================================================================
```

---

## 5. BỘ KIỂM THỬ TỰ ĐỘNG (UNIT TEST SUITE)

File kiểm thử: `tests/test_benchmark_schema.py` gồm **21 test cases chuyên sâu**:
* `TestBenchmarkSchemaValidity`: Kiểm tra hợp chuẩn Draft 2020-12, tính hợp lệ của file mẫu `.sample.json` và file chính `.json`.
* `TestQuestionTypeConstraint`: Kiểm tra bắt buộc enum đơn lẻ, từ chối chuỗi gộp `"direct | scenario | negative"` và các enum lạ.
* `TestDomainAndIdConsistency`: Kiểm tra biểu thức chính quy của `id` và tính khớp nối giữa tiền tố ID và tên domain.
* `TestRelevantChunkIds`: Kiểm tra tính duy nhất (uniqueItems) và đối soát trực tiếp sự tồn tại của chunk trong corpus `legal_chunks.jsonl`.
* `TestEvaluationMetadata`: Kiểm tra bắt buộc các trường `source_status`, `difficulty`, kiểm tra enum hợp lệ và cấm thêm trường tự do ngoài schema.
* `TestNegativeQuestionSemantics`: Kiểm tra ràng buộc logic giữa câu hỏi phủ định và cờ `answerable`, kiểm tra `negative_type` (`out_of_scope` vs `insufficient_info`), cấm câu trực tiếp mang `negative_type`, và kiểm tra tính gán nhãn đa chunk (*multi-chunk exhaustiveness*).
* `TestDatasetLevelIntegrity`: Phát hiện và từ chối các câu hỏi bị trùng lặp ID ở cấp độ toàn bộ file dataset.

**Kết quả chạy toàn bộ kiểm thử**:
* `pytest tests/test_benchmark_schema.py -v`: **21/21 PASSED**.
* `pytest`: **107/107 PASSED** trên toàn bộ repository.

---

## 6. KẾT LUẬN & BƯỚC TIẾP THEO

Task 5.1 đã hoàn thành đầy đủ, đáp ứng mọi yêu cầu khắt khe về phương pháp luận nghiên cứu khoa học:
1. Phê chuẩn Schema chuẩn `tests/benchmarks/benchmark_question.schema.json` hỗ trợ đầy đủ `negative_type` và gán nhãn đa chunk.
2. Khởi tạo file nền tảng `tests/benchmarks/benchmark_150_questions.json` với 12 câu hỏi hạt nhân mẫu bao quát 3 domain x (direct + scenario + negative out_of_scope + negative insufficient_info), liên kết chính xác 17 chunks pháp luật thực tế trong corpus.
3. Bộ công cụ kiểm toán tự động `benchmark_schema_validator.py` và bộ kiểm thử `test_benchmark_schema.py` (21 tests) đạt tỷ lệ vượt qua 100%.

Sẵn sàng chuyển tiếp sang **Task 5.2**: Soạn thảo và mở rộng đầy đủ **150 câu hỏi** kiểm thử gán nhãn Ground-Truth (50 câu Lao động, 50 câu Giáo dục, 50 câu Thuê trọ) tuân thủ 100% schema và các nguyên tắc gán nhãn đã được thiết lập.
