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
  "ground_truth_answer": "Theo quy định tại Điều 14 Bộ luật Lao động 2019...",
  "ground_truth_articles": [
    {
      "law_id": "45/2019/QH14",
      "article_number": 14,
      "clause": 1,
      "point": null,
      "annex": null,
      "supporting_quote": "Hợp đồng lao động phải được giao kết bằng văn bản..."
    }
  ],
  "keywords": ["hợp đồng lao động", "part-time", "văn bản", "Điều 14"],
  "relevant_chunk_ids": ["labor_45_2019_qh14_art14"],
  "expected_answer_points": [
    "Nêu nguyên tắc chung hợp đồng lao động phải giao kết bằng văn bản hoặc thông điệp dữ liệu điện tử.",
    "Nêu ngoại lệ cho phép giao kết bằng lời nói với hợp đồng dưới 01 tháng.",
    "Dẫn đúng căn cứ pháp lý Điều 14 Bộ luật Lao động 2019."
  ],
  "answerable": true,
  "evaluation_metadata": {
    "source_status": "verified",
    "difficulty": "easy",
    "expected_citation_required": true,
    "notes": "Câu hỏi trực tiếp về hình thức hợp đồng lao động."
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
| `relevant_chunk_ids` | `array[string]` | `uniqueItems: true` | Danh sách `chunk_id` chuẩn (khớp chính xác với `legal_chunks.jsonl`). **Dùng trực tiếp để tính Recall@K, MRR, nDCG**. |
| `expected_answer_points` | `array[string]` | `minItems: 1` | Các luận điểm tối thiểu câu trả lời sinh ra phải đạt được. Dùng làm tiêu chí chấm điểm tự động (LLM-as-a-judge / RAGAS Completeness). |
| `answerable` | `boolean` | `true \| false` | `true` với câu hỏi có căn cứ trong corpus (`direct`, `scenario`); `false` với câu hỏi nằm ngoài phạm vi (`negative`). |
| `evaluation_metadata` | `object` | `required: [source_status, difficulty]` | Metadata cấu hình chấm điểm: trạng thái xác minh (`verified`, `needs_review`, `unverified`), độ khó (`easy`, `medium`, `hard`), yêu cầu trích dẫn (`expected_citation_required`). |

---

## 3. CƠ CHẾ ĐÁNH GIÁ KÉP (DUAL-EVALUATION PIPELINE)

### 3.1. Đánh giá tầng Retrieval (Truy xuất)
Sử dụng trường `relevant_chunk_ids`:
* **Hit@K / Recall@K**: Tỷ lệ câu hỏi mà ít nhất một chunk trong `relevant_chunk_ids` xuất hiện trong Top K kết quả truy xuất ($K \in \{1, 3, 5, 10\}$).
* **Mean Reciprocal Rank (MRR@K)**: Đánh giá vị trí xếp hạng của chunk liên quan đầu tiên:
  $$MRR = \frac{1}{|Q|} \sum_{i=1}^{|Q|} \frac{1}{\text{rank}_i}$$
* **Normalized Discounted Cumulative Gain (nDCG@K)**: Đánh giá chất lượng xếp hạng tổng thể khi câu hỏi liên quan đến nhiều chunks pháp lý (Multi-chunk questions).

### 3.2. Đánh giá tầng Generation (Sinh ngôn ngữ)
* **Faithfulness (Độ trung thực)**: Đánh giá câu trả lời sinh ra có hoàn toàn dựa trên các chunk được truy xuất hay có hiện tượng ảo giác (hallucination).
* **Completeness (Độ bao phủ ý)**: Đánh giá tỷ lệ bao phủ của câu trả lời so với danh sách các luận điểm trong `expected_answer_points`.
* **Citation Precision & Recall**: Đối chiếu các trích dẫn trong câu trả lời với `ground_truth_articles`.
* **Negative Rejection Accuracy**: Đối với các câu hỏi `question_type: "negative"` (`answerable: false`), kiểm tra mô hình có nhận biết được sự thiếu hụt căn cứ và từ chối trả lời một cách lịch sự hay không.

---

## 4. BỘ CÔNG CỤ XÁC MINH VÀ KIỂM TOÁN TỰ ĐỘNG

Dự án đã triển khai module kiểm toán schema tự động tại:
`data_pipeline/utils/benchmark_schema_validator.py`

### 4.1. Quy trình kiểm tra nhiều lớp
1. **Lớp 1: Cú pháp JSON Schema**: Kiểm tra Draft 2020-12 bằng thư viện chuẩn `jsonschema`.
2. **Lớp 2: Tính nhất quán Tiền tố & Lĩnh vực**:
   * ID bắt đầu bằng `LD_` $\rightarrow$ `domain: "lao_dong"`
   * ID bắt đầu bằng `GD_` $\rightarrow$ `domain: "giao_duc"`
   * ID bắt đầu bằng `TT_` $\rightarrow$ `domain: "thue_tro"`
3. **Lớp 3: Tính nhất quán Logic Phủ định**:
   * `question_type: "negative"` $\iff$ `answerable: false`.
   * `question_type: "direct" | "scenario"` $\iff$ `answerable: true`.
4. **Lớp 4: Đối chiếu toàn vẹn với Corpus Chunks (`legal_chunks.jsonl`)**:
   * Toàn bộ các `relevant_chunk_ids` trong benchmark được kiểm tra sự tồn tại trong 1.825 chunks thực tế của corpus. Tuyệt đối không cho phép chunk ảo.
5. **Lớp 5: Tính duy nhất của ID**: Không chấp nhận bất kỳ mã câu hỏi nào bị trùng lặp.

### 4.2. Kết quả kiểm toán bộ hạt nhân mẫu ban đầu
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
Total Questions: 9
Validation Status: PASSED
----------------------------------------------------------------------
1. Domain Distribution:
   - giao_duc       :   3 questions
   - lao_dong       :   3 questions
   - thue_tro       :   3 questions
2. Question Type Distribution:
   - direct         :   3 questions
   - negative       :   3 questions
   - scenario       :   3 questions
3. Difficulty Distribution:
   - easy           :   3 questions
   - hard           :   3 questions
   - medium         :   3 questions
4. Source Status Distribution:
   - verified       :   9 questions
5. Ground-Truth Answerability:
   - Answerable    :   6 questions
   - Unanswerable  :   3 questions
   - Referenced Chunks: 8 unique chunks
----------------------------------------------------------------------
NO ERRORS FOUND.
======================================================================
```

---

## 5. BỘ KIỂM THỬ TỰ ĐỘNG (UNIT TEST SUITE)

File kiểm thử: `tests/test_benchmark_schema.py` gồm **17 test cases chuyên sâu**:
* `TestBenchmarkSchemaValidity`: Kiểm tra hợp chuẩn Draft 2020-12, tính hợp lệ của file mẫu `.sample.json` và file chính `.json`.
* `TestQuestionTypeConstraint`: Kiểm tra bắt buộc enum đơn lẻ, từ chối chuỗi gộp `"direct | scenario | negative"` và các enum lạ.
* `TestDomainAndIdConsistency`: Kiểm tra biểu thức chính quy của `id` và tính khớp nối giữa tiền tố ID và tên domain.
* `TestRelevantChunkIds`: Kiểm tra tính duy nhất (uniqueItems) và đối soát trực tiếp sự tồn tại của chunk trong corpus `legal_chunks.jsonl`.
* `TestEvaluationMetadata`: Kiểm tra bắt buộc các trường `source_status`, `difficulty` và cấm thêm trường tự do ngoài schema.
* `TestNegativeQuestionSemantics`: Kiểm tra ràng buộc logic giữa câu hỏi phủ định và cờ `answerable`.
* `TestDatasetLevelIntegrity`: Phát hiện và từ chối các câu hỏi bị trùng lặp ID ở cấp độ toàn bộ file dataset.

**Kết quả chạy toàn bộ kiểm thử**:
* `pytest tests/test_benchmark_schema.py -v`: **17/17 PASSED**.
* `pytest`: **103/103 PASSED** trên toàn bộ repository.

---

## 6. KẾT LUẬN & BƯỚC TIẾP THEO

Task 5.1 đã hoàn thành xuất sắc toàn bộ các mục tiêu đặt ra:
1. Xây dựng và phê chuẩn Schema chuẩn `tests/benchmarks/benchmark_question.schema.json`.
2. Khởi tạo file nền tảng `tests/benchmarks/benchmark_150_questions.json` với 9 câu hỏi hạt nhân mẫu bao quát đầy đủ 3 domain và 3 thể loại câu hỏi, liên kết chính xác tới các chunks pháp luật trong corpus.
3. Xây dựng công cụ kiểm toán tự động `benchmark_schema_validator.py`.
4. Thiết lập bộ kiểm thử 17 test cases trong `tests/test_benchmark_schema.py` đạt tỷ lệ vượt qua 100%.

Sẵn sàng chuyển tiếp sang **Task 5.2**: Soạn thảo và mở rộng đầy đủ **150 câu hỏi** kiểm thử gán nhãn Ground-Truth (50 câu Lao động, 50 câu Giáo dục, 50 câu Thuê trọ) tuân thủ 100% schema đã được thiết lập.
