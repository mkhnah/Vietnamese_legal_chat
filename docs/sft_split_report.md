# Task 5.5 — Phân chia SFT Train/Validation

Ngày báo cáo: 2026-11-02 (Asia/Ho_Chi_Minh).

## Kết quả

Chỉ dùng **2452 mẫu PASS** từ `sft_dataset_clean.jsonl`, đã so toàn bộ object và ID với nhật ký Task 5.4. Không lấy mẫu từ review/rejected, không thêm/bớt mẫu và không sửa câu hỏi, input, đáp án hay metadata. Dòng JSON gốc được dùng nguyên byte nội dung; mỗi dòng đầu ra kết thúc bằng LF.

| Tập | Số mẫu | Tỷ lệ thực tế | Mục tiêu |
|---|---:|---:|---:|
| Train | 2158 | 88.009788% | 88.00% |
| Validation | 294 | 11.990212% | 12.00% |
| Tổng | 2452 | 100% | 100% |

| Domain (metadata.domain) | Tổng | Train | Validation | Val/domain | Val mục tiêu nguyên | Sai lệch mẫu |
|---|---:|---:|---:|---:|---:|---:|
| education | 440 | 387 | 53 | 12.045455% | 53 | +0 |
| housing | 1182 | 1040 | 142 | 12.013536% | 142 | +0 |
| labor | 830 | 731 | 99 | 11.927711% | 99 | +0 |

Seed: **42**. Làm tròn tổng validation tới số nguyên gần nhất (half-up), sau đó phân bổ quota domain bằng Hamilton/largest remainder. Không dùng khoảng mục tiêu cũ 2.200–2.600 / 300–400 để bổ sung mẫu REVIEW/REJECT.

## Phương pháp giữ nhóm và phân tầng

1. Union-find theo `source_record_id` và khóa Điều/phiên bản `(law_id, document_component_id, article_number, is_annex, annex_title, version_kind, source_hash)`. Các Khoản/Điểm cùng Điều ở cùng tập. Khác component thân/quy chế hoặc phiên bản không bị đồng nhất chỉ bởi số Điều.
2. Gom thêm exact câu hỏi–đáp án, câu hỏi, đáp án và bộ ba instruction/input/output sau NFC + casefold + gộp whitespace; normalization chỉ dùng so sánh, không ghi lại nội dung.
3. Đọc toàn bộ CSV Task 5.4, xác nhận hash với báo cáo audit, và tính lại Jaccard shingle 5 token Unicode `\w+` trên toàn tập sạch cho output đầy đủ, evidence=parent_context+quote, quote. Ngưỡng **≥0.85**. Mọi cặp đạt ngưỡng trong các góc nhìn này hoặc được CSV xác nhận/nghi trùng cần duyệt được giữ cùng tập, kể cả Task 5.4 đã giữ chúng vì khác chủ thể/ngữ cảnh. Đây là ràng buộc chống leakage, không xóa hay kết luận chúng là bản sao.
4. Cặp chỉ giống câu hỏi do citation/template và được Task 5.4 ghi KEEP_DISTINCT_CONTENT được thống kê riêng, không tự nối toàn bộ luật/domain. Điểm cao ở output do footer vẫn được gom một cách bảo thủ. Không tải model hoặc tính embedding mới; điểm embedding hiện có trong CSV nếu có cũng được dùng ràng buộc.
5. Xáo thứ tự nhóm bằng PRNG seed cố định trên ID nhóm sắp xếp ổn định. Nhóm thuần domain được chọn bằng subset-sum nguyên nhóm; thử assignment nhóm đa domain rồi tìm quota còn lại. Nếu không khớp quota, tối ưu độ lệch tổng số mẫu trước, độ lệch domain bình phương có trọng số sau, giữ nguyên nhóm. Tìm kiếm nhóm đa domain đầy đủ khi ≤7 nhóm, tối đa 128 phương án có seed khi lớn hơn; dừng sớm nếu đạt quota. Không khẳng định tối ưu toàn cục khi tìm kiếm bị giới hạn.

Thống kê nhóm/ứng viên:

```json
{
  "base_source_groups": 1112,
  "final_groups": 1084,
  "fresh_similarity_pairs": {
    "answer_jaccard": 11,
    "quote_jaccard": 128
  },
  "key_union_links": {
    "legal_article_version": 1340,
    "source_record_id": 1340
  },
  "largest_group_samples": 42,
  "mixed_domain_groups": 1,
  "must_link_near_pairs": 135,
  "task54_both_PASS_pairs": 602,
  "task54_candidate_rows": 658,
  "task54_excluded_endpoint_pairs": 56
}
```

Kết quả bộ chọn quota:

```json
{
  "all_mixed_assignments_available": true,
  "method": "union_find_groups_seeded_subset_sum_per_domain_with_mixed_group_search",
  "mixed_assignments_tried": 1,
  "optimization": "absolute_total_count_error_then_integer_weighted_squared_domain_error",
  "target_rounding": "nearest_total_half_up_then_Hamilton_largest_remainders",
  "target_val_by_domain": {
    "education": 53,
    "housing": 142,
    "labor": 99
  },
  "target_val_total": 294,
  "targets_met_exactly": true
}
```

Đạt đúng quota số nguyên cho cả ba domain đồng thời giữ nguyên các nhóm. Sai lệch phần trăm 88/12 chỉ do số mẫu phải là số nguyên; không mất mẫu vì group split.

## Kiểm tra sau phân chia

| Phép kiểm bắt buộc | Số vi phạm |
|---|---:|
| sample_id_overlap | 0 |
| exact_question_answer_overlap | 0 |
| exact_question_overlap | 0 |
| exact_answer_overlap | 0 |
| exact_triple_overlap | 0 |
| source_record_id_overlap | 0 |
| legal_article_version_overlap | 0 |
| clause_unit_overlap | 0 |
| split_components | 0 |
| must_link_near_pairs_crossing | 0 |
| non_PASS_samples_used | 0 |

Đã kiểm parser JSONL trên toàn bộ hai payload, rồi đọc lại file sau ghi và so bytes, ID, object, schema và metadata với đầu vào. Kết quả: `{"all_samples_used_once":true,"blank_output_lines":0,"original_JSON_line_bytes_preserved":true,"schema_metadata_text_preserved":true,"train_json_objects":2158,"val_json_objects":294}`.

Các số 0 chỉ xác nhận quy tắc đã chọn, không chứng nhận độc lập hoàn toàn về ngữ nghĩa hoặc luật chưa từng thấy. Các `law_id` dùng chung vẫn được phép vì split ở cấp Điều/phiên bản và cụm trùng, không holdout cả văn bản. Không đánh dấu cặp khác tình huống là duplicate chỉ vì cùng Điều; chúng vẫn được giữ nguyên và ở cùng tập do source-level separation.

Thông tin không phải lỗi theo chính sách đã chọn:

```json
{
  "shared_law_ids": [
    "08/2021/TT-BGDĐT",
    "10/2016/TT-BGDĐT",
    "12/2022/NĐ-CP",
    "145/2020/NĐ-CP",
    "27/2023/QH15",
    "43/2019/QH14",
    "45/2019/QH14",
    "81/2021/NĐ-CP",
    "91/2015/QH13"
  ],
  "template_question_candidate_pairs_crossing": 40
}
```

| Loại cặp Task 5.4 / tính lại | Cặp trong tập sạch | Cắt qua Train/Val | Chính sách |
|---|---:|---:|---|
| answer_jaccard | 11 | 0 | Giữ cùng tập |
| quote_jaccard | 128 | 0 | Giữ cùng tập |
| task54_answer_jaccard | 11 | 0 | Giữ cùng tập |
| task54_question_jaccard | 471 | 40 | Thông tin template/citation |
| task54_quote_jaccard | 128 | 0 | Giữ cùng tập |

## Benchmark và giới hạn

Không sửa hoặc lọc benchmark. Shared source/quote với benchmark từ Task 5.4 là annotation, không loại các mẫu PASS khỏi split. Nếu đo năng lực trên luật chưa thấy hoặc câu hỏi benchmark độc lập, cần thiết kế đánh giá riêng; báo cáo này chỉ nghiệm thu chống leakage Train/Validation theo quy tắc nêu trên.

| Annotation benchmark từ Task 5.4 | Train | Validation | Tổng |
|---|---:|---:|---:|
| same_source | 181 | 12 | 193 |
| same_quote | 38 | 2 | 40 |

Giữ nguyên `legal_validity=not_independently_verified`, `current_law_eligible=false` nếu có. Chưa chứng nhận hiệu lực pháp luật, paraphrase similarity bằng embedding hoặc tính bảo toàn sau tokenizer/chat template của model đích (NOT_VERIFIED). Không fine-tuning, LoRA/QLoRA, tải model hoặc Task 5.6.

## Bảo toàn và tái lập

Kiểm SHA-256 trước/sau cho các đầu vào và mọi artifact/code Task 5.3/5.4 được liệt kê bên dưới; không ghi đè dataset gốc/clean, review/rejected, audit/CSV/report cũ, benchmark hoặc corpus. Kiểm đường dẫn resolve/symlink/hardlink trước ghi. Mỗi file được ghi nguyên tử; ba file không phải một giao dịch atomic liên file. Cùng input bytes, CSV/audit, cấu hình, seed và code cho cùng assignment và bytes; thứ tự dòng trong mỗi tập theo thứ tự đầu vào. Khác seed có thể chọn nhóm khác, nhưng không được phá ràng buộc leakage.

Lệnh chạy:

```sh
python3 -B llm_finetuning_serving/data_processing/split_sft_dataset.py --seed 42 --as-of 2026-11-02
PYTHONDONTWRITEBYTECODE=1 python -m pytest tests/test_sft_split.py tests/test_sft_dataset.py tests/test_sft_quality_audit.py -q -p no:cacheprovider
```

Cấu hình:

```json
{
  "as_of": "2026-11-02",
  "code_sha256": "717d7167e69c159df921efa3a9d16360742ab86a9f28421e15635207ba3cc873",
  "domain_field": "metadata.domain",
  "domains": [
    "education",
    "housing",
    "labor"
  ],
  "expected_PASS_count": 2452,
  "input_sha256": {
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl": "702aecf73b384192ae006e0cd7e0038b4b5a8509a984b010b85fd59b2f574c52",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/law_metadata.json": "16aa11301977e6a0403e51cd11d3dace04d515c19cac6a4a2dd9de7bc442e875",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/docs/sft_data_quality_audit_report.md": "1a9a5a506a3b83626cd81ffb021d487c6a9de6e567ec3f6bfddbbaf00978b9b6",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/docs/sft_pre_audit_report.md": "ef13452319fade19ea519b2a40a60a6643f3e20f4379e747ce52b0002e5a2b47",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/README.md": "5d6031ce1ba8dce20b6aa5fd5f763de7a91724e710789b00702b82eaf40a5747",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/__init__.py": "baeee16453bc420093c20dddd66567b7c63d1b86b0b954736b1e6128ca28b94f",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/audit_sft_dataset.py": "86338a808a3bd738af83f0dda3955cedca5065f36516dbbc3a987cbb538cf136",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/create_sft_dataset.py": "572d9dc80ebd6b2d4cfb1c3e68500107f511af19ad90d5810bf7dcb6d830347e",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset.jsonl": "7cb21b7738873a95b0235c2e10d980f29f24a2bc704057ddbf384b92cec2e68b",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_audit.jsonl": "de2ae4bf860cfb720e1255f5c68e3d485e2616afd2fd15fa100982f104ec5566",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_clean.jsonl": "405537fc7b9535743cba1e9010b2373345d7c42b9bba8566efa258ad22ded3d5",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_rejected.jsonl": "4ecf0bdb181a5da51e1fe7075c557ceaa59852c6c7ec5ac948323701f46a1d35",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_report.md": "43b7664c4ac291e42a097c1dd3f8caba9a117325f925b801677de83efcba3680",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_review.jsonl": "535a55c76bbf29ab82dfa65a3ef90204977d9e1aaf372dba122e07fe601dd0a6",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_review.md": "613e54d22b91132af6526fc2c2e8140a780e9f292887a0a01bccae67c6ad0856",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dedup_candidates.csv": "6fbc796fb707708fd8e869c96f57f98c15b5cd451e344932d9088caf6e50893f",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/split_sft_dataset.py": "717d7167e69c159df921efa3a9d16360742ab86a9f28421e15635207ba3cc873",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/validate_sft_dataset.py": "94285c3bf8938f15569d22ddf82926cfd31ba33341471149177fe9da95b57752",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/tests/benchmarks/benchmark_150_questions.json": "f4a1aab2b96419eb8bca2a6a3b7f02eb61ff003c45aee61dd3958c7f8ea2444e"
  },
  "jaccard_threshold": 0.85,
  "output_order": "original_input_order",
  "records_dropped_or_added": 0,
  "seed": 42,
  "shingle_size": 5,
  "split_version": "task55-group-stratified-1.0",
  "task54_audit_counts": {
    "PASS": 2452,
    "REJECT": 3,
    "REVIEW": 45
  },
  "val_fraction": 0.12
}
```

SHA-256 đầu ra:

| File | SHA-256 |
|---|---|
| sft_train.jsonl | c35a5b1a9b0bcb5f2de7d5e6fc77a7f9a2a96826233378afccd16bc58208f070 |
| sft_val.jsonl | 1df4a3a149deb185242bc3222b0afc5ce144be4a8f918c2d60f25f443146bd6c |

## Phụ lục: assignment của mọi nhóm

Mỗi sample_id nằm đúng một nhóm; các sample_id, source_record_id và vector domain được ghi để truy vết. Nhóm nối xuyên source qua quote giống nhau được giữ nguyên, không nhân bản mẫu.

| group_id | Tập | Mẫu | Domain | source_record_id | sample_id |
|---|---|---:|---|---|---|
| group_0027fd4e785b805c5b7ed0b4 | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-X::ART-136 | sft_040ad1edad2c67d00bdc2053; sft_11d66dc7ee9a70b0622394f9; sft_14df191a7b1df8718161f61d; sft_61c4b47072ef40bf42705634 |
| group_0042518a32aede96a267881c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-278 | sft_0b56749464b7521e6b638b15 |
| group_0056adbb483ec5cf732b7db6 | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-III::SEC-2::ART-27 | sft_5273e4050965610406fcac78; sft_60bff24db14404a8e551262d; sft_6600233695fe579ffb7907bb; sft_72e150a578ee2bbdc904142d; sft_940a53bae9b0845af23d4795 |
| group_0075b292e0af1220684eabe0 | validation | 4 | {"labor":4} | DOC::ND_145_2020_ND_CP::CHAP-XI#2::ART-114 | sft_13fc7a948530bcc4c5eec35d; sft_7ef710542aaedb755b65e6f1; sft_ac0b56a7aeedaf55ea0ebbd0; sft_eb528be8eb4ed0853b7644dc |
| group_0094ee44ec7b4c60a68c6379 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-125 | sft_48450e618396d76338520278; sft_6a3279186649b713233aaea0; sft_f3cb9538aa4a4fbdf8b4bb97 |
| group_00c7a792587c3af3cc9d5060 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-123 | sft_42059032415fadbbfd29be80 |
| group_0155b18876e8f6a2e3ef1d3e | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-1::ART-97 | sft_4ac66abfdd30bfabfb14b189; sft_5d592840157fe378d9cdaee9; sft_ddd217dbd82ae8151a8c24fa |
| group_017b1cb6d366380a223efff3 | validation | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-58 | sft_b512c522215917a622e1e153 |
| group_0183b34a9977cbd10aedd7f8 | validation | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-199 | sft_a99d426c480f442f4b3cb2e2; sft_f3524525e4580b43400e8568 |
| group_019bc05dd7859387210076db | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-235 | sft_43225508911e6f542a88a6e7 |
| group_0208cafc1e0602bb68fd5452 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ sáu::ART-688 | sft_b91e998517506045c28de9f0 |
| group_02a968179a1633a87282cbd8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-525 | sft_d5f50680edea3804e26c9813 |
| group_02be36a935a7e27e7e961c24 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-46 | sft_2c32c338ea6b7ad7834daa7c; sft_90aff7fe12518bc09be8d87f |
| group_032f340d3a55b183c9cacd0d | train | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-2::ART-188 | sft_01dc96ac7dc07e719e3d50bf; sft_26eb6efb06b0928ec1deaf0a; sft_80abb4f2583b297649c87077; sft_9ed59978914a68fbe0776c45; sft_aa54a38388e502e88ecf8904 |
| group_034730211105cb2d0f700760 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXV::ART-665 | sft_b37420cc9f958182afdefb16 |
| group_03569352d96dc4cdd13fa052 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-1::ART-198 | sft_3612b9b40d9f448b7fd704c9; sft_6bbc20e270e9154787e7946a |
| group_038507f12973fa9d3b5e7446 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-45 | sft_388f53a0b0775b25fe9b5d98; sft_596334d386bd0bb2965b042a |
| group_03f57ceabd13fcb652c2d023 | train | 7 | {"labor":7} | DOC::BLLD_45_2019_QH14::CHAP-I::ART-5 | sft_2d0ce16c7f1d2ab515a774f4; sft_2ed9c9d6689bef384f0fb89d; sft_81327ba2d3d925b2c225fd1b; sft_8e4f578c467facc591b600f1; sft_a411c1629b90d80792bad8ba; sft_b557ff7dd0815dbb754100d6; sft_c62ca8bc13bedbd98debc2a4 |
| group_046bf1466cd83954f45a381a | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-1::ART-145 | sft_0663eed9a367c12d84c9e77d; sft_182342fd51e4f606ab794011 |
| group_04ec4ee50d2ba724c640f520 | validation | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-2::ART-65 | sft_283d4ef04f39b0c457f63360; sft_2dca450400ac94d9c0b6fd41 |
| group_05021488bcd7d150d2165420 | validation | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-1::ART-76 | sft_59b5d06a907930e3c7f95318; sft_b1be995b2685ecca0e806da2; sft_e27cdc726e7d8c18cfd396c5 |
| group_0529cad82bac65e621df5c9a | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-439 | sft_41f748a1d183976179828ec4; sft_acd11c1e63d81fb9bbe6ef4e |
| group_05370703e88cabe8acb81aa9 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-362 | sft_699c9c419b3e18940c8e955e |
| group_056fdc6456d2af19231ba134 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-5::ART-56 | sft_880bf9553d99643cbf19adfb; sft_a898ebce042223b666d05f4e; sft_b14a027cd38a74e3ccbabe0d; sft_e1a26edc6ff760c8b8ca2523 |
| group_05af15aeeda99fb5b356fac1 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XII::ART-181 | sft_6557f574011273c312cb36f7 |
| group_05c361a02e7cf51a098e9112 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-91 | sft_d3c885399f3d0610472ab562 |
| group_05fe6e702dade78df5f1e4f0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-312 | sft_10e9a8e3442983b9506a5a92 |
| group_0607265f3fe2bd17cb7dca77 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-614 | sft_340156ff2619eee437715c0a |
| group_06540f1e268f96a46d50b6bb | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-4::ART-141 | sft_1c42eb579b23e8b4cda5ba80; sft_c85665e8839f0b9709a503f0 |
| group_06dc9384ec6c2e58d6a1773d | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-171 | sft_c472c9b954c6216b1160de15 |
| group_07353105a8cf7a1e99c3588c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-3::ART-42 | sft_3469bc10ccd43a90269b392b |
| group_0771622c36a4978d70908860 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-225 | sft_3871eafcab9ec0b1e416c1f2; sft_af1218f25153ad69b194fda2; sft_e6a5cdc4afa1fc509d5b6af0 |
| group_07df51d35de4870f9c18fbd7 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-94 | sft_82564dd1a72ee07b9232d7ea; sft_b6ec019225de82f963815fa7 |
| group_08844945a902bed4d8d68166 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-208 | sft_b650fd186f8cc94a5f7cf77b |
| group_08a3b69873052c52609debdd | validation | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-2::ART-48 | sft_6fb7e466795732e3c6735bcd |
| group_09110f28a4757ab464b82cfb | train | 1 | {"education":1} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-8 | sft_0aaf426d50fe61d35feac6f9 |
| group_09afbe49881e7fbdfa5935d3 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XV::ART-213 | sft_6314c8f1dc7f70548402881a |
| group_09c2659f5e45a077033eedb1 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-51 | sft_62306dc06354bf2a11b21934; sft_99628faec0145a8eba7956b4 |
| group_0a187b7eeaccd03d4559819e | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-30 | sft_039e4772c12ecebef3bddf08; sft_ddc551b8bd6f9bbdd342a27c |
| group_0a2e09b2c124a682d677f5b9 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-31 | sft_03a67f14d3494dc9c80b5092; sft_ec5856ba21e858ed1364291f |
| group_0a6a8e7819ac010054709259 | train | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-17 | sft_39b8fdf1a6cac8e7ece41850; sft_8184407402cf623bcef2280c; sft_81c44abc996e3d0dfed94c49 |
| group_0adeac86de339636ab19d2e2 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-2::ART-64 | sft_c992c9082f79e575e288e46a |
| group_0ae12b4b6c401bee54e97927 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVIII::ART-578 | sft_55d8a6127f4ac7f2afe0706b |
| group_0b023d5be28ad57ca5510b5e | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-98 | sft_1773745f4c4058aa4f9d72b4 |
| group_0b2fae506d9c1b0ea4a80262 | validation | 7 | {"housing":7} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-372; DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-422 | sft_073552695ab68f38a96813d7; sft_5f9920f6d368b7e670f19661; sft_807caa91898adc41aac7c048; sft_b1da22f6301941e7037b2b24; sft_bb212d5946be6cae1d5a918c; sft_bec1fa29b2829aba6d58fa82; sft_c1c7cea442b65dd7e64fd8b1 |
| group_0c9a10ca7a6eaa275d23e197 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-71 | sft_296459afc09a30a3c34d96e8; sft_63465886703aa41dba6142e8 |
| group_0ca58ab4fb376677b15159be | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-1::ART-30 | sft_3dad9e6d837c006cfb1aad23 |
| group_0ca5f96f215cb1ff9c02a7b7 | train | 2 | {"education":2} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-2::ART-21 | sft_252c382e743ce59aa35c02d3; sft_b824a898c124759653e53b13 |
| group_0cf759fa46ecbab70857be85 | validation | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-5::ART-58 | sft_1b13551d575435cac7d9376c; sft_2ffe5652efba0d3a9c4cee5d; sft_37f0cb95e4dbda8f6a5f061c; sft_655cd0cea67b9e34b9b183b6; sft_a61bca6fe85b3659290f1da7 |
| group_0d46d330b8b4c244824c56df | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-2::ART-131 | sft_f72c78b1c84a6d4746cec6e8 |
| group_0d59b61d01a951b20136924b | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-48 | sft_2eb32c8e2559cf1e3bd262ca; sft_a77abd3d7b7800624a128af5; sft_e855517d52eae3309c45720f |
| group_0d845c44b36ac96e95926f59 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-3::ART-20 | sft_32f0f7765993c96104bcef81; sft_35d301e86f9aa9e10958f453; sft_6be158b856f271eb7a89030b; sft_a33e47d84d6c4ca44a5bc927 |
| group_0dac726263ee0d8e93914381 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-12 | sft_c35aa6508ec039ee842b8da5; sft_efbb86d24f31a44a759fa5f5 |
| group_0de607ae83fca2fe381296c4 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-4::ART-32 | sft_605430f3956057cba6efc55f; sft_753622ccc16e6614a233a3c8; sft_850a460fff1bd2cfa1f1781f |
| group_0dff330627d27111a987b718 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-110 | sft_1f9e4b37a488b613a2d8205e; sft_dd0abc33b3151d4f26bc7718 |
| group_0e1a3dc7e804974d2694c2bf | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-5::ART-57 | sft_6d45a6fe54ed949057fef6b2; sft_96902a10ea658023e1038c13; sft_f56bacd0eac457080e074f08 |
| group_0e3f6a458cea70e226c5442f | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-185 | sft_33f99c66fbebf5427b0e752a; sft_48ba030e756de4e221ad78a7; sft_beed97a8874aa235d142be29 |
| group_0e5d9c4c2ff75c725368b99c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XII::ART-185 | sft_db8e79d610f120bc14b8f3c3 |
| group_0e7121ab3d9654a73d075962 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-515 | sft_6e74473def8d42a12f65ac74 |
| group_0e72ce06140838ad85c27c24 | train | 2 | {"education":2} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-V::ART-18 | sft_8e5b36b754024b6ece8dd7f8; sft_c1188a1cbc9279af2d2038d9 |
| group_0edefe7de89528f434815e57 | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-IV::ART-20 | sft_17258704f74b4b52ff299b76; sft_371972a79bbe4efab831604f; sft_aca831e886e5f6dc1c02670a |
| group_0ef6ef2f466f87af4736e9c4 | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-55 | sft_9e9f205412c80d1c705091cd; sft_f268de28ac1f35bd32f61f6b |
| group_0f26690cec95aabb0b7503cc | validation | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-29 | sft_41f37d0885989d059a47fad3; sft_c28d670caa4f3ebf31f1c584; sft_c33a9d9c212fefe987d589ac |
| group_0f68e75fcf3679b605fe52af | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-482 | sft_2ec3f361390da437a8ac7af2; sft_b012cfa7efb835e06e28355b |
| group_0f828b21fc171f0912a76915 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-594 | sft_30a51823e86b74af36b87d41 |
| group_0f8340595118cdfed4074032 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-453 | sft_5e5973866aec3a550f39f15d; sft_d1eebd7972df57d6717a8881 |
| group_1001ea49279602a2626eff41 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-551 | sft_0e2c91221098b31de4e4ffc4; sft_2af053b304dcc2d3ba23c392 |
| group_10078d2f8e7d8bfb98cbbfd0 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-206 | sft_5da761dcccd8f89549476094; sft_e0ba1da47b3eb901e4f8feb6 |
| group_104df78465b06e4c35c8ec78 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-535 | sft_3e3743a849e752670967e27a; sft_4a6de9afa486e87701123272; sft_6a802d0899e9e063d17d6487 |
| group_105ae2a599f1615eecab5d0f | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-29 | sft_1431a0b343e2853381d4878f |
| group_1063d1d5347c6ea88d740190 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-433 | sft_26b3f46e54bece5d5a9999bb; sft_3e1597978f366912d8615a99 |
| group_10738be8502b6c39dc950585 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-7 | sft_1029f1768b108c53fecd039e; sft_4666092c31bcb237bc0e4eee |
| group_10bf36d41e1a928e3aefcc87 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-31 | sft_7a8d4616468f353469fd6b06 |
| group_11069d9e441850c400cb4c77 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-81 | sft_1150a3a80a95dfcaf26797b1; sft_71c4e1dddce80cfbe4492c1d |
| group_1120c1b94f722869ef9279a8 | validation | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-20 | sft_7c895a002cfd93823d28f4c2 |
| group_1126e5d39c9c3602359b8fbb | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-566 | sft_b89f358a5413b27bd0f9e45e; sft_e4773f19e8137ccc1b7a8ff9 |
| group_11338b852ec28be7d34dba51 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-377 | sft_0a7fd91bb1916ca528d264c3; sft_b4690073006714b9aee100db |
| group_11474c5f995cafabec076e31 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-174 | sft_5ef87eefdc96e909e8b73a5e |
| group_11b494c2ca13ca5f161c8366 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-393 | sft_0a9404808295c46865623a2d |
| group_11ca704177a112e46100b01e | train | 5 | {"education":5} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-II::ART-6 | sft_2eea3dedc92b7ee8c1c06e5d; sft_4f5e6f04c8d1ed091b88b14f; sft_67faf720569d959b32a7b473; sft_9667a4f45f4cb9782593c677; sft_ad303cae062e6300958b7340 |
| group_11e6ad65d078ad5552c5225f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-153 | sft_784af698d4dc8651e4bb2728; sft_c1806af1eeb58ea390b761cc |
| group_1213c6f1082b19dddd8393f4 | train | 7 | {"labor":7} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-34 | sft_024aa8e3fad3f55d3e3f08be; sft_073dad87379108905306b041; sft_0e1df85f63080626a0ef7d86; sft_767f57e7e752b35643af14a6; sft_acd82eed10eab71bec1eb5de; sft_d7c451101d0911d31266254d; sft_dbadb7bc294e3d94781dd731 |
| group_122564037816fe7fd8f7c057 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-25 | sft_2c71c7db22b30588b4e24610; sft_dba6803484376fb06952bbab |
| group_1368664c1e2ddbcbd7e5e11c | validation | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-5::ART-75 | sft_2acc5f3d959a79068664860f; sft_6e859aff2c7fe83a1192591f; sft_a6c3a0043ed21c164b4dd903 |
| group_137e41717c10ad41275ddd8d | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-1::ART-95 | sft_244cd29de0cea41250f3a02e; sft_665fbb6e9c30cfa67eade407; sft_959826a29b7d9787ef40c53f |
| group_13f570c012c043071bfee457 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-173 | sft_4061f9250f76b6ec79a6f2f8; sft_d9ff4aaac7ffda895639727c |
| group_149914c0c5c63964d9fc4c1e | train | 3 | {"education":3} | DOC::ND_81_2021_ND_CP::CHAP-V::ART-29 | sft_0d8c0a16954b76cb2a911a5f; sft_66402bdb44e4ece46473cb4b; sft_e2a4aa5a390eec7aac3911d9 |
| group_14a54964ae9c4d5f56d4f2a5 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-I::ART-3 | sft_25f63650e05736225bd1c874; sft_9ede755c84f272b049b2132a |
| group_14fa739bac9ea55fd89fdea5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-137 | sft_34ea7fc5bcf7f8478c358196 |
| group_151b42d071dd6b77ae7d9a9c | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-IX::ART-134 | sft_38b238394a4e39f8f88cd48a; sft_5c8bdd4b38d9f39f294ca28b |
| group_155baecd82875b71f06d1d32 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-VI::ART-63 | sft_53ab37eaccf437abcdbeea22 |
| group_15ae5c34338a95a1548fce99 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-90 | sft_e57dbd75dcfa12b3d451829f |
| group_167e946f92bc1e558e614566 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-1::ART-52 | sft_eed4bcf03294df5caf34a4e5 |
| group_16cbc6ef9cfe8a9543e6b446 | train | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-27 | sft_5d32b3e3195d89f4c1ef0d02; sft_a99fda3aaf14c3d6a2a36ce8; sft_fb4273f43511876dc6d3aebb |
| group_16fef76a680005b9dd908c62 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-38 | sft_0a3d636b7797ca5bc45181db; sft_69f31683e921ed875de8f4c2 |
| group_170875864c3fb4dd0e50b18d | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-83 | sft_c10d13dd5a8afc9ced98c0e7 |
| group_170bcfd1f3a744c3f36dd758 | train | 5 | {"labor":5} | DOC::ND_12_2022_ND_CP::CHAP-III::ART-41 | sft_4634ff7eb16096fa90b1c100; sft_956cbf60d41c4d98ef8dcd4c; sft_9877a1defedf5625b0866b4a; sft_ef4409fd42e6f7c7412e5aab; sft_fe3c8c2faf63bec6eacbab80 |
| group_17143d475b76b2e3de82dae9 | train | 1 | {"education":1} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-3 | sft_9bf2c29fd0d213e86c6fed3b |
| group_1760223ecc634819ad84e261 | train | 9 | {"education":9} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-15 | sft_03810b0f5f6c547fac4b0549; sft_3b58c3fe3ed1afcf3246b23d; sft_701c661c0979a2389d24988b; sft_92ec7b34db0514b696725dcb; sft_b72faa1ebbce4d9988faab86; sft_c741d7f5e115d37e0601fa28; sft_dca14e3a733da9458a351659; sft_de675cb9d874f120b1bbecda; sft_e69c994b6b5005ac89ebf2ca |
| group_177f98c4e9509177ac513950 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-351 | sft_23e1770522cc82e821359699; sft_7a963c59e49f9c11ae3180b9; sft_f6272e00fdf9fc9281d756eb |
| group_17aebe607088acb08f1206d9 | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-90 | sft_3f0292a351eed059eb34b774 |
| group_17d7845adf98b7f7e15297e5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328 | sft_ad856ab6369aa31c296ae791 |
| group_17fcf9964dadaf38a1efde31 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-561 | sft_0ae82e95ab2d2632756df50e; sft_9880dfe33cd7c7e48f3fff00; sft_c8270aef029afd4a66285102 |
| group_18d28263500af64daaa6cfe0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XII::ART-182 | sft_3c6a21ee21d3565c644e0d85 |
| group_190e02d742d3226c2c2add17 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-107 | sft_14e90b2759c67f6bbf2c1a7d |
| group_1930a2513cdf372fdc7a4687 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-135 | sft_4551e9f23fb56a8a836f2548 |
| group_1967b39b158ac51ae8d48a2d | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-III::SEC-3::ART-11 | sft_4a47eb5a3879429241e2defc; sft_80eeac617d7521c963a70e18 |
| group_197f9193a6261030863857e0 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-285 | sft_5eb0b57c7a64e5cb5823556b; sft_dabf14bcac38a7584d91bd0d |
| group_19d64058c907777b51cd37be | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-198 | sft_3552e0abeffea2288b611d64 |
| group_1a9b9723ba350632ce38e9d8 | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-22 | sft_79d18ac9e904eb428771e48f; sft_79e5bdd95ca094236bb9cbcd |
| group_1ab808a4f8acd9d47a66bd54 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-613 | sft_474c8c8b1b9c0f5f10e28fd5 |
| group_1ad5c7ad0f183a014cf3319d | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-3::ART-86 | sft_97919902410853d2a6f19d11; sft_9b29faff705b8b8f9c37e8b5; sft_e956614e77bffd403bb79239 |
| group_1b08ba2204d56038910b9dcb | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-35 | sft_37c50bc27a659747aa38a539 |
| group_1b0c8bb8543ef765ac6e18f5 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-10 | sft_8866d0575085c8c3af2e87a7 |
| group_1b0febcf11adf8457fe07ba8 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-2::ART-45 | sft_4787d14f16e7847d936f58b1; sft_61381c469815b5894042ff95 |
| group_1b2fee9ba5b521712dd20d70 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-520 | sft_48d7516d34ac90e657be6555; sft_625a29e0997cb8f4977c7dad |
| group_1b7ed6f17719a8fabee7bd30 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-3::ART-68 | sft_2ce8508782ce390190914315; sft_6237d4118c7986cd42c2e596; sft_6bf0ab751b71e7cb62f0723f; sft_fcc6fe54aa3fb7879d25fc8e |
| group_1c559b71201cb8b58cc56171 | train | 6 | {"housing":6} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXVII::ART-683 | sft_3c122ff2bf3d65e82a06918c; sft_433c32030f9acf7e6b1da15e; sft_43a6f11124c6674e309372b4; sft_801a8e0d42f615855a189068; sft_b25d502c81940ab9785c148e; sft_c4e551dab427f1a8e33791a3 |
| group_1c6713def9006c84dcffc340 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-3::ART-40 | sft_2f2c8ae1843ef9f585b4d745; sft_45a4d16bf442cd7e85458e50 |
| group_1cc5cf873b00f97fb7aa672a | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-1::ART-58 | sft_2df0b45c6dd679dfe507f537; sft_a3832dd54ca8d8ba2a27bb18 |
| group_1cde75461d7b9f39cfc365dc | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118 | sft_4ff2f28ddcfa56fc22b6196b |
| group_1cfca9f17ff47cfecf6ad732 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XVII::ART-220 | sft_b3c79bd56963b7e2691ed407; sft_d16e67cb943cfa4757da3d47 |
| group_1d93c1f3c363b5fb601d5c12 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-4::ART-35 | sft_900b30ce32fb427e34b721d7; sft_a71bd653a7579c0d3e3398f8; sft_d9e70ab2571025a942bfd802 |
| group_1dfe7bb2d648e7c63bf0f2b1 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-4::ART-176 | sft_388d8a4e213d6317604728cb; sft_45e118ae6e3aa60e70a70081; sft_7d0787874710fadc2f62814a; sft_89f3ccd7cf26f4f47c651c31 |
| group_1e5cb1d620c4a266dce0db7e | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-2::ART-593 | sft_08fe27f50314f0a24b895ec7; sft_6a2781dbb64424171e368827; sft_d9c2025ef4a172a32b195f85 |
| group_1e5e753a466306b86a0117ea | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-623 | sft_2f35f8f46fdca728adf5280e |
| group_1e65d25eef8bc4ca82f924c0 | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-105 | sft_4bd0a97e8c23d62229fe0374; sft_6fd067aa56968d316ca86d77; sft_7b65b62cb9631daab7f43883 |
| group_1e69f6f37677bbdea33d2cf8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-3::ART-459 | sft_8c9810d23f66593377a59815 |
| group_1e87c66e5391ae01870430ae | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-18 | sft_00b435e8d97a7832a9a0db05 |
| group_1f0d999bbed7cc47f1f7f272 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XII::ART-179 | sft_4122e84793d437ce2c44aafb |
| group_1f287f8d31921c1a625ba3b3 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-2::ART-483 | sft_eb9455c04786a54bf2b3d70b |
| group_1f31727f5df2649d502a0cfa | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-538 | sft_350d47ae534510bc23ad0700 |
| group_1f34bcc354b05f5c44f9ef34 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-4::ART-155 | sft_657fc35509c81880cf16bf3a; sft_fd916dbe5836d84d8568c0b3 |
| group_1f7831072fc145f247ec5e76 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-2::ART-455 | sft_872e679fe6ccaf4509f70fe7; sft_9ba721dc1831e378954451d4 |
| group_200a12d4c65ccac92f55406b | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-643 | sft_47c100c49921fe7534b276d6; sft_a349add64bb232f5a09a9831 |
| group_200df4588e63f0be64d4a36e | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-56 | sft_0875b408f0a2ca8789d40e33; sft_ccc9a6ccd472e6f01ae213f3; sft_d87ca2e77d0fdd002bbf9de8 |
| group_201d693c917f45a4b1202dde | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-VII::ART-96 | sft_dcef69fb686328f305b3bff5; sft_e7d4cca152dc0cdd3f92d805 |
| group_20d5e0585a34ea24fad0aab4 | train | 7 | {"labor":7} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-54 | sft_0e4c9d5bca5ccbfa5d7dc380; sft_36afb9bf629872903fec768c; sft_4c69dc661a2ceb8b66912832; sft_66d96079fc1eb6e253238cd5; sft_7ee686180a3220f9a20f745a; sft_889fe94760986119850da7c5; sft_c88de18e836cbb80c352478a |
| group_20f797c70dd19046cb748aec | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-123 | sft_2d3fb5eef6a2d396eee64f67; sft_39928cab4d7e74d066775492 |
| group_213935faaffded3c5d97c8ef | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXVI::ART-676 | sft_f28c5d608d6270a032e1342a; sft_f5c8e256b1677e59b48ffa3b |
| group_216fb4a43f18ca90dd92dbfe | validation | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-53 | sft_6bee61b9f47790537e86bf57; sft_ccbfae113f52a94f0b17e8af |
| group_21f4debb08f45d91ce5779f4 | validation | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-2::ART-71 | sft_09a93fb87c0f97a122e03c0a; sft_5d1eff968c61ef73fe729cb3 |
| group_2206671d18d2f3f321ce8766 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-3::ART-272 | sft_8b1ae498fbcd98265e8bc7c9; sft_e173415969fe5dfb95dd984f |
| group_225360d21c5423b744d4b65c | validation | 8 | {"housing":8} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-3::ART-69 | sft_0d60b82a21f595498207a7be; sft_149ea2c8c67da2340a861de5; sft_2f682d2bd5b367ba8bab57cc; sft_9a75457d5410ce3983fa4b8d; sft_a444ee6e54808e87f7305f20; sft_b03cd1e36434a46b6717ad1b; sft_b8f6b2e131802366e633fb16; sft_da7d2e7e8056d5b75aea2c30 |
| group_22774c08702adbf57b2ed958 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-87 | sft_2ebfc590c6df8f6d4ec05a57; sft_b91b9f38a2407a3b6ac46e28 |
| group_22a6ff82f022f4f455425a26 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-536 | sft_249a8605d3e721094af44bcb; sft_452c2f8da63f30377a987d59; sft_5be05ce5c9a0c3b8307c9850 |
| group_22c58116d994208eeb082f40 | validation | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-III::SEC-3::ART-9 | sft_500864eae09dd238ba5dc7d0 |
| group_2346a23aae9b97cb0898f2c3 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-341 | sft_f33035c3b1b783ecab430ef4 |
| group_2391901a84a9cc528577ddc7 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-24 | sft_965dcf36e501c3211f8b470b |
| group_239d86c40100545592b507dd | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-44 | sft_ad54b8f237491799cbaa07c3; sft_f34b6d306e44853bd281f121 |
| group_23a4ff1e00ee3adc91f16008 | validation | 6 | {"labor":6} | DOC::ND_145_2020_ND_CP::CHAP-III::SEC-1::ART-5 | sft_029dea1eed610499b963c656; sft_17f8ac4e17bda11178a8fcb6; sft_4a8dd272b9bbfac254fffad8; sft_6add3720623872b2c94bc69e; sft_b84612183296621c643175d7; sft_f22b49895b576bee91de82a3 |
| group_23c9a74fe0710f1163c8986d | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-480 | sft_973117cfe322cc82bd4464ac |
| group_243d043930295b87fccd4840 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-283 | sft_5ce45acd050d22f8c0fbfa3d |
| group_247f3beb8a02f0187f02de03 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-364 | sft_f1d848f3e74a5aa85232d86d |
| group_248a22e4ec7cec11b12a9aff | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-3::ART-462 | sft_a15be08941505e8f90e04920 |
| group_248dead502661fbed5b4b0dc | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-2::ART-592 | sft_de3f0b995fc72346d402806d |
| group_24bddb1aa5cf603fd3a006ab | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-3::ART-18 | sft_34bcf58d4b8b94499ebb9883; sft_6a63dff7270a81368f3853ee |
| group_24c8bbd37af20f144609df7b | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-4::ART-36 | sft_912e319181bda34b95285d96 |
| group_250890816c84a4930ef7b67f | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-152 | sft_4c49d482a1c7eb2c70f058c4; sft_ae3b19edc0d3358546d919d3; sft_dcf467f91abafceba7257afb |
| group_250f899ffcb8373ad02f5a9e | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-56 | sft_179fdc63cb8c30fd55547cd8 |
| group_25201d7c844742bf1cf3f98c | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-X::ART-138 | sft_7602f8878a01c76d895fc054; sft_a2c40d62edcc41a98f929dd9 |
| group_2522616264708a53a0d1c58e | train | 2 | {"education":2} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-4 | sft_79241aaff82bc99faf4f1819; sft_e90480612696263698738d69 |
| group_2597f00a5e4da747365484a9 | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-26 | sft_4da6cc8322c8819d00a527c2; sft_5140e72d2a6970f23ec37787 |
| group_26105cec3084ade9f45fef0e | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-350; DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-256 | sft_53430ad054a10832e7c4dcca; sft_71dc31c7e2cb8bd2cddcec03; sft_7f226fc6f482be1cbc08f949 |
| group_262cdcbf73f13ead735715d6 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-121 | sft_de61e8f41836ee68b7bbf2e8 |
| group_264a68729c7cc47a40bb1350 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-401 | sft_bbe4df3d1252af37129627c0 |
| group_266ebe91e0921b06685609e6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-357 | sft_5a6a246023c156ecb5dfe5fb |
| group_26c31ee646565870170f437a | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-32 | sft_2df5e12ff7a32a8ad6e134b8 |
| group_2703ec6475ea1bea2803b7bc | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-3::ART-110 | sft_0686c747962e3ff476a633fd; sft_42be6c7615e823c78ab53d04 |
| group_27104ab68619960403ac889f | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-4::ART-49 | sft_076fad6a7812329d810ec3f6; sft_1dff44edb3b73657a3b5c7ea; sft_78bade3cd2b88378ce85a508; sft_8156a8921e9c605a6b84d28b |
| group_272a8d0a217250393f7587ed | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-620 | sft_04af997a5b6ff56a7d516fa1; sft_d10ce390b70aef1a19e12049 |
| group_27604b91cbfdb54e0af284fb | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-69 | sft_20689a1ec70b5d8699deed7f |
| group_276d84bc85f14ce45ae0f9b9 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74 | sft_5e768b85df59df5a5731bd70 |
| group_27ff307d5a24ccabb797c9b2 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-112 | sft_128134285c7fc29605b35107; sft_97e8d043a23498095a147b6e |
| group_282386c0887d49ff88e9533d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-311 | sft_519bf35338502f9a18fe684f |
| group_2859601faa59b607df5e97fb | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-622 | sft_6d8f9a7738dd73b136f73dff |
| group_28e8b61d072b7cf94ebf5c63 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-306 | sft_c33df3004a0ff7cfbc54e330; sft_c5df5ddfb4961c61cf59e3b9 |
| group_2944e9deb1ddf55050c592ea | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-476 | sft_1db97710d9404b81ca79fede; sft_d82256a3add73f10026a479e |
| group_299c141d45127a1c73e9774f | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-52 | sft_6f452321f4cb9423a176308f |
| group_29ad26bc46db093fd90ada4a | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-II::ART-12 | sft_81984aead3804009a13d38cf |
| group_29bf1ad858ed20851a07a6da | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-1::ART-51 | sft_bae760cbce2d00d9f3fc0c36 |
| group_29e5592461c400c663185d6a | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-3::ART-100 | sft_f8c9a892d72387c70517e1d3 |
| group_29f62a97a0d4e16e311f744b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-373 | sft_d91d6041ebca42526d416a49 |
| group_2ae8e38d7834b44753a79343 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-4::ART-110 | sft_05621ea8399ed998e665edf6; sft_e3967908e06bd294dff6d36d |
| group_2b771a1d829cb6852da11ed7 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-253 | sft_7101af02066d86fefb215ea0 |
| group_2ba156dd61961e9b470bb1a3 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-5::ART-54 | sft_7c92f9f9d389af1f62627f9e; sft_a3d78e929f95f0aace8f96c7 |
| group_2bc3b16510524c6afcc30594 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-314 | sft_02e8bc034a56c17a0267b198; sft_f06cf4f9ed0a94e612744ace; sft_f71ba947648b51d9729f397f |
| group_2be51059cd84c0bad50e8cd2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-53 | sft_b1dc2a950472b1af980a78f3 |
| group_2c2e1fb314c8f1d5d0f3c633 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-230 | sft_3f42153bb8d8439645ca2f62 |
| group_2caca4bfbda7b12046a7e1c6 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-8 | sft_19a2dff6ff6fe9050fc2fc2a; sft_3b9a12f496245994281a3daa |
| group_2d2aa0aaa781d9f412a90acc | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-2::ART-148 | sft_607eb4cd76e1bb5e7ea5dee1 |
| group_2d3a742d8999190add784698 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-557 | sft_5d8a9106fd5a3865192a997e; sft_c07c18a14fa4a2e66c7bbb4d; sft_c1c7d37a52c917fc59da4028 |
| group_2ddfa067f7d01b32e2305845 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-6::ART-497 | sft_8a17b50c9f7c7f10eb2bfff0; sft_b49da69f94ba14ed81d6d004 |
| group_2defa9a8112847d875a6e69b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-627 | sft_9c961a446ba74bd507c65a01 |
| group_2e09d9bb907e1c1c9bcedcb6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-1::ART-160 | sft_2ccdcb5dbc237fdf2e991571 |
| group_2e41291c146b7cc91a186f89 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-354 | sft_0af5ebacc56c1857cd4f2787; sft_14fedaa075322996eead99ab |
| group_2e9decab7b889dfce82e240e | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-641 | sft_313d94e5b2059918955c243c; sft_6128bc17bada2bf90ada3f11 |
| group_2ef56ad6464392a45b2a514f | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-84 | sft_0c351bdfc4bd0ce59994612d; sft_42ebc70febe6ba0aa8fefbd3; sft_94c7a54e72e3538d0e3a2756 |
| group_2f24b3e201999fec445c385e | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-VII::ART-115 | sft_1fcdd9cc5d561f5b87a6d009; sft_34f923d1269cd94bfa41dda8; sft_3722be038b920675d19f0146; sft_fc3cdce16cfd08e1316ab526 |
| group_2fc272475db724e8f797ee10 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVIII::ART-575 | sft_07f9c930f7455be0a6de16d2; sft_78acafb194262d9affae22b4 |
| group_3062d4c362e9f500d379147f | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-1::ART-147 | sft_4678d7ea1db77da17a8309d2 |
| group_30fa0fea8e01fbc2afd0efca | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-85 | sft_18ad9352b796cc5ab603f5a5; sft_ef37b29c1ba1af19e0ecb89b |
| group_3205c79d2ec8d9f13e8868e4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-376 | sft_bd0363c58b7d588b8ec850be |
| group_320f32431240cc82e0efbfa4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-300 | sft_3bf9ef42e1295a2eab762f98 |
| group_321079c42b1273edde7f28cc | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-1::ART-50 | sft_2077caeae2900e5f78036d4a |
| group_3239daccc9e5ee714e13f8b1 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-1::ART-105 | sft_6b2d2b77be3aa222874edca1; sft_d865977f065863d4d3e9696d |
| group_3263521bc095f691536896cc | validation | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-3::ART-85 | sft_95f56d17d8609704e802c47f |
| group_32af3787108d2ae5d21e462f | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XVI::ART-216 | sft_f5fe1b5c2189cce85045035d |
| group_340f8e1bf822f863b048e0b0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-399 | sft_260edf2ead60cf16c1825625 |
| group_342894509fa4e7e03d27db15 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-80 | sft_c6f8755ee4e0006c3fd30b6c; sft_fc861ace38efd4ab927e0e54 |
| group_343ff0bf45821ce680ed3d09 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-569 | sft_51b5e779707ba1a941ea76a3; sft_9135381b358501eb491cb53b |
| group_349bd392812517190c171f21 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-2::ART-63 | sft_dd2f6f3fe346d9f34ca7294b |
| group_34b20926d68273881304835a | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-4::ART-153 | sft_8c28f849e1cefc297bdf2a22; sft_abb13e38ec6ba3b81991af51 |
| group_34f28e2c19c69fcd6e8d1e1b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-556 | sft_d604fd59c5f756a7a5b5a143 |
| group_34f8dc4b7987c2bbb7780165 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-3::ART-175 | sft_73783a1d4ec48f4eb10faa97; sft_cec577c02eee5ac449d6f9f9 |
| group_354e38c7fd502d4ef4a327f7 | train | 7 | {"education":7} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-6 | sft_0d30125eac24a96c144ffe71; sft_0e633c74671be97631183e60; sft_6b5ea724d2a440afffd72128; sft_9e7edce68f2221398f00d571; sft_aee89fd367aede9c6743e4b0; sft_d9c0409d90cb8d2fe08f76a2; sft_e073438b9759a8a9ab113774 |
| group_35672adc58fbfdbc7daa787a | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-16 | sft_6c000289f4d8e0a593de7160; sft_e873bee129c61187ba6b7475 |
| group_35a0340d3e25433c06ed4102 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-552 | sft_1e46d27d18c45bbdd076a80e; sft_4f81af0027799a0c9b8c9b13; sft_804f828b4e842dadb2f15ca8 |
| group_35c97876e9501bc3fe26c7c9 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77 | sft_461be49398e121363f0dea63 |
| group_361109a50919e19a9470a27d | train | 5 | {"labor":5} | DOC::ND_12_2022_ND_CP::CHAP-I::ART-6 | sft_58c068de130a80da87231dd0; sft_8fb30461467ef4716fe114d2; sft_9e7f5bed53bb022c376909df; sft_a91517e7923cf996f16db842; sft_c824ae5b62417663df1f6aaf |
| group_3637e5db77f4a425c11f4efe | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-301 | sft_ee585813fc9e02b7bb17809e |
| group_367a14d7866857b10383c1ff | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-319 | sft_416ae60fbc91f82929c67a5e |
| group_3753c523e5da8266c1f9fd10 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-132 | sft_122dfa9a857c8f99fd2dd2d2; sft_826594a798498aa238241591 |
| group_3767a8ec4edf6db1676b7bde | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-181 | sft_54141afe3e9e640c3779ed7e; sft_d2f5898e0db403e785e5f713; sft_d994a2899ac1c3339458ed8f |
| group_37748d09a0840d0434e4a32c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-441 | sft_e22a057ce33ec58b64bdc07e |
| group_3780bb53bf18e9748ff15096 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-7::ART-501 | sft_5a14651ab8358ac85d615fbe |
| group_37c59a0f14c3c9a7a1b9ca5b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-3::ART-44 | sft_3c42305a8da87222692be8f8 |
| group_381f8ecb1b4e4dbadef17d62 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-II::ART-9 | sft_8353b95a3e5a085cd9c8c30a |
| group_382e0f42fe598bf25f2cdd3e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-423 | sft_6a69d1bb13a049324721fdb1 |
| group_3870a48c31f71c2bbf2ad648 | train | 1 | {"education":1} | DOC::ND_81_2021_ND_CP::CHAP-I::ART-3 | sft_33717dbfa7387d028fd32b91 |
| group_392eb30c6354288d443511c6 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-19 | sft_5c274dd13bbff4afc80b655e |
| group_394fbc59fc540871c9536004 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-217 | sft_0958c1d261b8d15b6661ace6; sft_10bca7f75e62cedebcc52814 |
| group_3a256c647d5cd0808c3d6ee0 | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-21 | sft_8c2a51cf3cdf406e23a29412; sft_d235883d53c0d466e6dd4e22 |
| group_3a51392857f850ead35ac979 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-1::ART-20 | sft_15f6a399f279270707907a0a |
| group_3a8ea62cf50c8494a7c5b202 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-5::ART-157 | sft_5bb1079c1641e257f90f254d; sft_e9da6de7fd5f049208b4092f; sft_f5792ac0c90dfdd72eb7ea68 |
| group_3aa21eb5b04f082f3e951393 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-210 | sft_58101e30c7a41439f6f94e6b; sft_fe4f1a3310470a6f3fc1c430 |
| group_3ae85ffb5c46b198ef0ff5b6 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-36 | sft_2a5e1f89fa69e6e6e1779f73; sft_5575b3f1e9808ef1a75b2be6 |
| group_3b26d452d2d27069b9a165a4 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-428 | sft_551af79b72828c2bd0b0b5e4; sft_aa6cb39556c4b38262381a6d; sft_dd254e7c2149f7ae005b3ace |
| group_3ba900ccf1c7bd4a0066dbc3 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-1::ART-59 | sft_255911f9b2f432cfd5dd7af9; sft_44d0c7aed037e8e2ce578eb5 |
| group_3c32210f59bff17f0e7f5fa5 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-173 | sft_1e09cf9f80e7b7247e3e6027; sft_2930f491b2fa06b915c91c5f; sft_bcc9017661ca3cb1a8636892 |
| group_3c4125fdcc8a0bf2f2bd996a | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-440 | sft_b9104d081bb008d475c0fe77; sft_d65060d8c83cf79a59b854aa |
| group_3c4cadeb476f30e3d040e7f2 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-565 | sft_5ded4c20760a040907634cdf; sft_9ebbd4bf17044b8608aacbf3; sft_f8c2eb97e522643e88ee0887 |
| group_3c51efeb9d8bd192cdf284ac | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-170 | sft_3160a47e42c533f5217d1ff1 |
| group_3d099053e1ef7dca27f27b68 | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-128 | sft_0662931647b1fbce8fa7d473; sft_6ac3ccf464b19df4ca920adf; sft_8da1167eeb9059e0973e41ec; sft_caea26ccb1249cb734a97093 |
| group_3d83321feab59d3b676cffa4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-478 | sft_375e0f731536215960ad7992 |
| group_3daf5fa37dbbb05a03a4964b | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-III::ART-13 | sft_03b179e9e0fcdc6581de08b4; sft_495916ec007becca95042f68; sft_ca847b0f37b87b3983536f1c |
| group_3e1cacae69ecad13303aa954 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-32 | sft_4b2f954729bb46f444ed7c6e; sft_51134282274386ad93bc9e29 |
| group_3e4e9eef293d5ae63dbc773d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-522 | sft_0d8c1701c04bc9e546d7bf6e |
| group_3e7f040a144a6fd7babd49e5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-603 | sft_7587c62615dae6404ca64b02 |
| group_3e80b01914c9405936b7188d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-86 | sft_5c3d1c9b167adf59aff92ed3; sft_6923592e6809849cae24686e |
| group_3eb14e051a39e568034d50f0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-471 | sft_3f775c912ff35de1d8cb475c |
| group_3ee62195e4be2cf082a96fe6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-5::ART-334 | sft_ffbba0e80bb1db2540108599 |
| group_3ee711305e2b175dbc6315e1 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-69 | sft_e0d3a86c4a9fc7000f8d4d1d |
| group_3f1aad60bc9be1dabf3accb4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-617 | sft_31b488f69240b6628a227f35 |
| group_3f5c4a80edd908454aac0472 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-5::ART-74 | sft_9f4aac65dbd2ee633332ffd3; sft_a99ad8b1ab19fd50a215db66 |
| group_3fa328d06eaa97bdb0c67a9b | validation | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-1::ART-68 | sft_78bf2aabe54aa0adc491cf7d |
| group_3fd37c11187dd455087e2132 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-1::ART-94 | sft_629ef09cf43b77be4ffb510d; sft_c222c5c4ddee97ecbb5e865d |
| group_4084d82c30e0095d0bc00b4d | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-31 | sft_421c1579dc58bb19364f6a60; sft_ed1569a64a735d07bfbe3f82 |
| group_40a8c429db6963517695dea7 | train | 7 | {"labor":7} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-156 | sft_0e16b44cbd1a0260c0c327c2; sft_18e152fa65f2a98e44c0ff1c; sft_1cec2d717ba4dd58a207a2bb; sft_346c33811bbebbe7e4bd4ab5; sft_aa21c0b8713718159bfbe574; sft_c9f6389bed0b3686fc9b6152; sft_ca3381a2db502d6c86b1a59a |
| group_413ba742f8145696b94eca6a | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-544 | sft_6953decea05e98d12e459eef; sft_71d18ea9f67686ebf40bb997; sft_eb55b0e399a3fd0948f6c9a2 |
| group_414415884ae458119012e370 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-5::ART-180 | sft_92e92b5710348dac3b1aa9b9 |
| group_41917e9bf963eabe86cc0c83 | train | 4 | {"education":4} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-V::ART-22 | sft_2b52bd0a1b7c3ecc170b521e; sft_675d6d8234bcbbdadd6b4ef5; sft_7ad91416a33aa4a69f73034b; sft_edbdda6a00f7cec179750156 |
| group_42538c29f190fdd600703b78 | train | 7 | {"housing":7} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-2::ART-237; DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-155 | sft_16ff2fa23d512a273ca3bfe5; sft_3784bbb484b3497875cafd9d; sft_4e2dab8162e17153c5816862; sft_8824c200001ce44c37a3f242; sft_9dc465ecf905ac4f9a6de338; sft_bab9677b3c0cac70b04e6e25; sft_bd4df545c51063aa24935de5 |
| group_425f7545a0975be102613374 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-23 | sft_41c8d104ea7292fe3eeff3eb; sft_dcd7837bc750683281d5f1ef |
| group_428fe65b43240bbdc1e0ee7b | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-4::ART-50 | sft_5318439c08cd1483a3d5a97b |
| group_433088db9943c3d079f16084 | train | 2 | {"education":2} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-18 | sft_78bb8ece8400d0f05fbf596c; sft_b64c17bc929bf82030458e9d |
| group_43d9d1f9d390d49178d00937 | validation | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-4::ART-102 | sft_970156974c5c7c97c4d87522 |
| group_44011e2db5db645f18fad746 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-I::ART-1 | sft_91fdc8916125cd8c102205e1; sft_b8e5a22a8a20e841f5965997 |
| group_44133714e43aad50fd83e8db | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-318 | sft_999236eadee582b0fc87400d; sft_a412e33c2ee1a10afbefb5b9; sft_fa7291e61c4f85d60569b3e5 |
| group_441a63ecb782d86bbab0bdd8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-80 | sft_23cf0a84a61d2028604f5ef7 |
| group_44306547e559204ec4b64074 | train | 4 | {"housing":4} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-546 | sft_07229d845fd78866facb119e; sft_a00a5bca8a117b9a98fdf880; sft_bc9b9779107414c25520a018; sft_df4b7c853456e46065f09166 |
| group_4463639c337d79086e824028 | validation | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194 | sft_bd1af79bc5a80f2487bf516c; sft_c9651cc1c01519bcbe48d300 |
| group_44a2f1db8d0227392651809c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-636 | sft_6a8887aa0deef8d5bf999524 |
| group_44bb20434ecaf4c40f53a8d9 | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-118 | sft_879630a631f539b250a63594; sft_b3e499b486d919b2c314c907; sft_dc378da40e07c60075cf7028; sft_e738d7fdadf4d53a365aa4fd |
| group_44ccfab08d010a4297366bce | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-316 | sft_cf1c979dbe25d73076cb4c5c |
| group_450f472b6ee9fc58b5ddaab2 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-VI::ART-93 | sft_886f89d7a10289488501d313; sft_9d71a18e62ee18674d3da954; sft_9facc9cbb1309963fed0b19b |
| group_455d18ce2b9be4788d35c513 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-2::ART-58 | sft_30122d93029380926eef5068 |
| group_4563dff144635f6f4eb307fd | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-202 | sft_02e7f2adddcaec5e900628ec; sft_06e4d9b2002db869af6c1e10; sft_f627c676fb01d4b09f30bb75 |
| group_46133015e7d51df235b6c8d7 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-559 | sft_d907a532464e69ce3d626600 |
| group_46308a1e3b0e33337b653c60 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-1 | sft_d6b58b56833900844d891cde |
| group_469d031f761bcf556ca2e696 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-1::ART-17 | sft_d2fcde2c13b61b04ecd23e8a |
| group_46f3b6468a3d854b61cf96ce | train | 2 | {"education":2} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-I::ART-2 | sft_719e9c3b14e5b6f59816282b; sft_7ce86ad19fb405441e708a95 |
| group_47987cf339cd85b28ac524f7 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-288 | sft_2d76c6c65e3b89a9119af1ad; sft_612dfca091de26a266d5cbad; sft_626abe672634a51b78b8b00b |
| group_47a48520015fb3cf20695a1f | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-2::ART-54 | sft_987aa8e51072434afee1b6d3 |
| group_47fbba31fd8f3835eebf6de8 | train | 4 | {"education":4} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-52 | sft_389fa51efb1de75c7997af57; sft_3a6eba658019d5dfe7e1d60b; sft_4206ea21f88ddcf57473c9a1; sft_f3d6c0c596d274074ada6894 |
| group_49226a234a1632ba1077082c | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-132 | sft_bf9a19276f2f4f60254d5b37 |
| group_4942b6feb4fcd917e675873f | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXV::ART-664 | sft_62ed17da1d8915083938a53f |
| group_4944931e9c8c58f7440404e7 | train | 8 | {"labor":8} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-35 | sft_106b54f119b0f6fba52e74e6; sft_8788c670d945f642057a00c1; sft_ae7c127a6c868af5cb938f19; sft_bd22e86563a136e656989e6d; sft_c6fc3e0630fb84036b80d9df; sft_ca3c4ab2e61dc8959172c794; sft_e2775c723238b9e3d87debb1; sft_f4a33adf7cf59eaa3ae3e28f |
| group_49a0e6bb7b0083a8f939b046 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-6::ART-181 | sft_4df357d2819909bf28246428; sft_c9acb8c2cc103080da1616b6 |
| group_49c59fee340ac1f3b61fe4e0 | validation | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-II::ART-7 | sft_b364bb7218b0aa34f729d595; sft_efebf050a4c3ff2d54db34a4; sft_f505354b4e73cfcc2589c972 |
| group_4a102bc60a31304d125ed523 | train | 1 | {"labor":1} | DOC::ND_74_2024_ND_CP::ART-3 | sft_586571417367761cc69431b3 |
| group_4aa15d4b477280790a25c24b | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-4::ART-49 | sft_bf8e00a3a964b8135ffb578c |
| group_4aadb2307e3561d2c913496e | train | 4 | {"education":4} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-9 | sft_1fff004ed6412944ec071630; sft_58a081f8b3976ab0362ff30a; sft_595247fdbfdea936803fea9f; sft_f44c49f32bc7f1d81192930a |
| group_4b396385e9e2303cacdcf5ce | train | 5 | {"education":5} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-10 | sft_70eca78ccfcd1af78049a31f; sft_bf2abf604095e472d7360d6f; sft_d7a2070862cfc7da218a52cc; sft_e1be1535a243b8aaf435fd61; sft_f2ddce9a3f830feccfe72b0f |
| group_4b498d60c133dfaa7f72ee76 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-V::ART-99 | sft_60e946bf844d2a95f0941664; sft_dc1a5b8acd7c7e7d916bc676; sft_e12809067f7de85e3d7cb52f |
| group_4b5b111c575c165e6d9d3e67 | validation | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76 | sft_1fbcc80744a94a4102159653 |
| group_4b89d0b685e4b2c574103aba | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-209 | sft_93c29272289ca306db7f1435 |
| group_4b8bd225df3d0f1569f9bcdc | train | 5 | {"education":5} | DOC::ND_81_2021_ND_CP::CHAP-III::ART-13 | sft_44636173956e6f21ca9bd68f; sft_5d12b573a38db089ee16d091; sft_827b8bf5fe955ce63ba29d33; sft_a026028ff74065261445f31f; sft_a3b9bf7150a3d5c0ccb3fa38 |
| group_4b90f8978a7d0483ca4fd2c9 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-3::ART-45 | sft_281144ee8e883a044c1ca6b4 |
| group_4bb6357fcf0f5fd522fe2bfb | train | 5 | {"labor":5} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-65 | sft_0c3f7da5edd5b662adb6a4d5; sft_5b98425ea812d3d3a510a939; sft_c7d664f72b4f0f0cf1c4af3e; sft_dcccc1189dc3ca7b827241f1; sft_fbf2107b81397647b18f468c |
| group_4bc7446c59217d7c7d938398 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-131 | sft_6d6a0a638e0b001811859247 |
| group_4bdc2a60fc4000f8d424663f | train | 14 | {"labor":14} | DOC::ND_12_2022_ND_CP::CHAP-IV::ART-42 | sft_11609b47a84b1f1b9934fcea; sft_1b856027c47208ea058dc3cc; sft_267ec90c5294a991c173e262; sft_2f2dc45bb4bc184339a84734; sft_31de59a98bc5c6ff2f270f8d; sft_6b9677c683e023869ef632ec; sft_7543b7c95fbdff645faf9896; sft_7b44ee694ae9cad8876f14d5; sft_7e05b5987af811543e69120e; sft_8c58bfb79dec031be7a320f3; sft_bf2ef2750be8b6812ad95df1; sft_c0275e1ccc01909f373c7a04; sft_c7e9d52911cb59f884c5f265; sft_e34093e52e66fad1caedf0d1 |
| group_4c31363a8e231fe1466b5f74 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-646 | sft_97b66ad0965d63922abfc09e |
| group_4c821794082acdb0164bbfa8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-567 | sft_86d939ced30a0c0d4cf41539 |
| group_4ce0e95ef3e2fc1ee89c65ee | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-I::ART-4 | sft_286230d4a42a271b170da5dd |
| group_4d24b1b181fc8d1ac15dcb16 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-106 | sft_6313b403d734489be08640d6; sft_65341bd5e29d364a557cc3cb; sft_c124410448aaa57fa672adc2 |
| group_4d9b117ef7109cb53f231fec | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-6::ART-183 | sft_237497981891a874bce138c2 |
| group_4db91add6924af747b41794d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-221 | sft_3d181c16767a5b6b365c920d; sft_ebfce3360462db9cef3d2cce |
| group_4df60c361811972feba17466 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-14 | sft_2bb5a48fb0c1a7cab4a4878d; sft_4e90aa7d643de4a67ea5b0f1 |
| group_4e68be4508cfa33666a74e19 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-X::ART-139 | sft_6b2115cee558f76277d1287b; sft_b4c14bdf1fbf00c0600acb63; sft_fd0085e783aa12854a97345d |
| group_4f75c27f7e2498b7c01d6f3e | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-2::ART-488 | sft_50447294d1e2738b757ea6b0; sft_969200bb2d5296cf4474c40b; sft_d8d7db0407ac1dce5093df10 |
| group_50367fd2b7effd1e63909e7d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-325 | sft_3ee48adc3b9440389a3cef26; sft_6fff5283386fb41f711ad2ac |
| group_505b5cf294f62b66ed51cce8 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-211 | sft_3cb2234e9944c81de10d6cf5; sft_c210bc4d96a66086e05bb68e |
| group_5064fba1dc19f1520251191d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-82 | sft_3fa9c6ab1454c7dd78934e0a; sft_e96de60c1db6e9a672c997c9 |
| group_50b7f3e8c22978b9012a7946 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-4::ART-104 | sft_f25b515ae7ce1b408f58adb0 |
| group_50b964f43f76932fa7bded45 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-335 | sft_680f0edef34657b361d2c272; sft_fccdafbdad31fa908fa2b19c |
| group_512c14d4ecfbfee93ed93b12 | train | 6 | {"education":6} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-5 | sft_45b4916da50f9c2965618882; sft_70fb45cd97a6161ea44c851b; sft_77ac91e63de06f7a1cff0014; sft_b93c7cc05e0dff7aaa7e913d; sft_ed9537ae09872d49435ac07b; sft_fd70794c980a31f721815fa7 |
| group_513f0293f4457756700d5376 | validation | 4 | {"education":4} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-IV::ART-16 | sft_51c15beb227df2c6806efd62; sft_78c131d7ade9e79f9bf642b0; sft_ccff31aacb13491c889f3827; sft_f715683451838a444a83db94 |
| group_515d76a2c2fc5c30163d9a40 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-481 | sft_1554054de4602a2bff050235; sft_93242a6719aaf9e40cb152d4 |
| group_51cdad1a0d234862df4956c7 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-3::ART-107 | sft_d183554239bcf47ca17c427b |
| group_51cebbbda158837152c40815 | train | 1 | {"education":1} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-3::ART-25 | sft_2895ef2748b54c50905b7c0c |
| group_51d4186d99d132fddd708a69 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-149 | sft_bb2ad0d54a933f7175f2938b |
| group_51ef0a57549703fe5eb7a178 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-41 | sft_088ef18520a17d8848b10095 |
| group_51f3beb35803732701a83a3f | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVIII::ART-574 | sft_3a98ea8849259e09cff534e4 |
| group_527d08e33069b30846e6735a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXIV::ART-660 | sft_ef1857153bea34b3ce18a0ee |
| group_52afccce89f1d6d9540a4cc0 | train | 4 | {"education":4} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-2::ART-19 | sft_44d3f4c9a9955d1afadadc52; sft_463a2e414a5909015cbe64b3; sft_c28ee04582da72dc6ecc01ec; sft_fda90aac3a1dee4efffb59ae |
| group_52ceacd714200401482326fe | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-254 | sft_1182433830aa928863e9cb3b; sft_48771524725023706848aa70 |
| group_52dab42805efb9f3f9bc117c | validation | 6 | {"labor":6} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-102 | sft_1ae12ea3f952afb10d240aa5; sft_2100d196dc1cc6c74007d29e; sft_46f592f804cfd2a286447830; sft_50e5538093dcc9f462bff755; sft_52b9428e180aa0fdf690f7d9; sft_bf7d4c772b42ac3d8148be0f |
| group_52f378504660daa5a4ebd534 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-93 | sft_8bd4ed2c719cf6ca902c9dcf |
| group_53331a00d194ec9b86369e12 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-8 | sft_b9cead6ddac5b45dcd1a83a2 |
| group_539f207a93cc61ac41c6600c | train | 1 | {"education":1} | DOC::ND_97_2023_ND_CP::ART-3 | sft_3052ccb3f81866ada6bab5b5 |
| group_54b869b2fb0a7bc6bc35b240 | train | 9 | {"labor":9} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-2::ART-189; DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-193; DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-4::ART-197 | sft_120f418c045291ec75153de8; sft_2efad846941db59470662e5b; sft_6449a6bbce4ad4700a4480eb; sft_8fd47e6e19519d4dc09ace3d; sft_a81fe868e568dd9dfd673605; sft_b5d17c8e91171c21db709948; sft_c465e4c0e58afa4986eff970; sft_d09ad8066e977de294cd42d9; sft_db96492f74fff8d3fdb0e4f1 |
| group_551a48792c1c4043fcd08464 | validation | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-2::ART-125 | sft_3748f5ea15a90b3b15f0c7b2; sft_e8da80d0ceb052ea576b2a97 |
| group_553a9b3eecaa982442120626 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-222 | sft_e39b57496c8f7ad8aa3f660a |
| group_5548e7f81106d0886f6be8d9 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-1::ART-67 | sft_1f95a1764e6b3fce58994e75; sft_272e5e49766ebeb8c047ac3c |
| group_55cc1f3303c1d20336d3bd6e | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-2::ART-167 | sft_ec2dddf545007229ef74fcd0 |
| group_55ce439110f0e0a1e078ec40 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-167 | sft_f6b43bf531b33177d8ed1ec7 |
| group_55dfeb293f3d1c3fb8ae5cd6 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-143 | sft_69ee4ce2343df304568690b1; sft_6ab05f05dac1538738163bf5; sft_c54dcfcf1216fcdfefad285f |
| group_5601410315ff1d31d43032a0 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-4::ART-106 | sft_37c6315d5d37a3145684d4d3; sft_6af39dbe91c6431e87356384 |
| group_5678ae957cbe7a8ad6a6117d | train | 4 | {"labor":4} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-25 | sft_46f68556f6e9fef693a9acd5; sft_784207f18eec47d11883fb2d; sft_a05e6106809034ce7ce093dc; sft_c0f4cdda154a3e816aff73b6 |
| group_569c02fbdfe632ab3f39895c | validation | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-40 | sft_187d63c84280095315b35d9e; sft_4dfed0cf9fb8282e015f287c; sft_d751571f379030bba1f59467; sft_d86ed704ec5749c11d22c994 |
| group_56ad86399e880c26bbfd9de7 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-2::ART-205 | sft_528242461cea871d0f8c36be |
| group_56c8bd4e82dc7003d6bb4a76 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-VI::ART-92 | sft_7a0e61fa0349ec01df2da972; sft_f32cc652a1512125a7c50cec |
| group_56fb2356c6736f2a9705d0e5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-5::ART-367 | sft_efbaa64209a3fa38a90d78ff |
| group_5740117e7e0cc7ecf72de538 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-78 | sft_3136b8d3d67319f7ad6c51ab; sft_713ac552bc911b5e8ed9ae85 |
| group_575bd8e5304b175cd59fc87c | validation | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-1 | sft_10563df0c4ef911889e3e510; sft_754519ee923f7d0b03c8737f; sft_fbe22ffc686a6afca4ff22b3 |
| group_578195b414daf5744893a910 | train | 2 | {"education":2} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-III::ART-11 | sft_70b57220dfc52ee1151f55dc; sft_a20ec907e49f59d033cdce59 |
| group_581cd4f5e73198d8d75840d2 | train | 6 | {"labor":6} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-2::ART-81 | sft_17b7608fa17ecf49f5837dea; sft_4ca023ed1f19cc6ac2cb9d38; sft_90e0244bd6e5cc277214717d; sft_c375b098df1bbed3b4839080; sft_db2512d77cb9b4aed5c8e4a2; sft_ea345991578315e28161daae |
| group_584733d35deb4d459c806e15 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-247 | sft_92a1ee4aaa824ee50a7c976b |
| group_58932071c45928c94418d4a3 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-178 | sft_520d7cca3ffa2227213974b6; sft_9f0380a429e7604f0b71fdb4 |
| group_5947a2711fb4d73258de369e | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-2::ART-127 | sft_120a5b2e0f90bf2099b5a9a1; sft_59db99ba70fd3999b970ae89; sft_66eedf7cd1e868156d00b309; sft_bf73f760711c661c4cfd98e0; sft_f258ac0d4291f402e52713d0 |
| group_59ec5dd019ca6aa62b41c3dd | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-75 | sft_bccf5c4c4743ccde123a4e88 |
| group_5a521d3063a041c7f5e7b2ed | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-358 | sft_e7e61dfb6427d9b8abeb3d1c; sft_ff6cc17847364355218a7c4d |
| group_5aa89298fb649000620e73f2 | train | 5 | {"labor":5} | DOC::ND_12_2022_ND_CP::CHAP-III::ART-40 | sft_46eb269d936370c6a42c6fa6; sft_48d91abeb1f05a0a3f7d7cdf; sft_b4ef5571e6139b9e2bdad8d0; sft_e3ae79666e4a62c9b78023a9; sft_ead26e2a3046eb1286cf2afb |
| group_5ab64da3fe616fd145ad4a38 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-54 | sft_67b797874e18d957094a31d6; sft_6eaae5040efeff5460bd1754 |
| group_5b369b87346f1805064b8f69 | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-28 | sft_8dbe9620bbcecdfa8e5f4a1c |
| group_5b98982352ae428b8837914b | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-618 | sft_a7756af973e16deefe69d282; sft_a8236d28fe5c7f0aaf0de9e8 |
| group_5ba97325058bb82edc1b300e | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-214 | sft_a2388396b48c7cf6286e58df; sft_e7c843ec3f91b33a7f5a9c16 |
| group_5bb120dafd9cab0782dd660f | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-4::ART-112 | sft_402a3898cfb68cb9fde4976a; sft_a2c38a8346f62b4a769309b2 |
| group_5bcb3c04337ae4c8187026b1 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-3::ART-36 | sft_4a2ac52d83491fd686bc86b9 |
| group_5bce757378dbbd8496b55f86 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-14 | sft_0cec1304b83cba7a543831df; sft_1bd114ac4705c14eb0caa413; sft_1cbfd6c17120cb63e95508c7 |
| group_5c29d31633477ae92140b502 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-517 | sft_12b6374688c823697eabe79d; sft_cc5aae0fc1f163534a5a357e; sft_f88534b33d5ea22b1cef238c |
| group_5c5f8bc676c949fcb0cb0f9c | train | 6 | {"labor":6} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-1::ART-39; DOC::ND_145_2020_ND_CP::CHAP-V::SEC-1::ART-40 | sft_186fce5855da8b4e804399e6; sft_34b8ca34211b23232536b795; sft_4e3b4e24f279a375eb5af667; sft_5dfe4f5b45d71d73147ab4f3; sft_6d35359f97070428c3dfc8d5; sft_703ed0b3a0992db3d39a19ce |
| group_5c6407aeb6d1f54dab49f5c6 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-248 | sft_419c3fbf49bf4710da09dc2e |
| group_5c85e8711884afd6367b9c07 | train | 4 | {"education":4} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-32 | sft_179762f7a87be67d7abf0063; sft_26f6eafc49c056abddf32676; sft_d80fa7b447ed1a90f68c3458; sft_e257218ea22bccededeb6a60 |
| group_5c990f635a00bac25a7f7f7f | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-VI::ART-64 | sft_18d8a93df4596fbb16bb177d |
| group_5cf725add71c295497c4ea53 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-2::ART-190 | sft_deade56935a7e6e7a136bf9c |
| group_5d542f51e1725d8161f6987b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-76 | sft_4aa73a448b66aae4237990d3 |
| group_5d6f5fa2a34adcbc6c38980a | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-58 | sft_2959eb0ef5390eff46cd2ec2; sft_cabcef999fcdc80960769739; sft_ed01b71e42da24902fdfcb51 |
| group_5d7609fe1b644a5e6ac0971f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-57 | sft_542f306a3dfa3c6bb84e7273; sft_810b86c109b46c6441a445ab |
| group_5d8c5d73b22a90af25ff2f12 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-204 | sft_26c9128cc141599905bd5a94; sft_6afa77deeec22b0b3bd6d911; sft_affaa5421ed731fff1f8b58f |
| group_5dcf507fa81ca18532c789a8 | validation | 6 | {"labor":6} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-35 | sft_140b88db701b30b3c60b1b06; sft_14e7b74b772e77d6ab4e7020; sft_1f4efc19202ba17f6569eda3; sft_34a69568da1beb375e103db1; sft_9c30dc3b13fca67e00ac81db; sft_ef9ae5b2399ba804a51c93f6 |
| group_5e1f4cfc2ebe3108d3f78e55 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-134 | sft_4ffd73773f207488ba57bf20; sft_fbdcb401061749e1de357850 |
| group_5e33c8c5cc904b816a45d076 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-442 | sft_fa38305e2213aaebe36c7403 |
| group_5e5723b871aff7bdb349f6b2 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-5::ART-111 | sft_4e7e8880c1158e41d7c414cb; sft_c326dd99b7e88746c84bc115 |
| group_5e9f86461d29f90c680b207b | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-133 | sft_c82bfe5ee6910b16c98ef6bc |
| group_5ed36b0f21784dd8a2f381ff | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-10 | sft_2bf21bbdbd88776002c274ab |
| group_5f18db935ac6f8e1d2565e53 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-1::SUBSEC-2::ART-191 | sft_b386aa5d6ccfc86782573217 |
| group_5f266e90857b52ab3609100d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-642 | sft_354938ffeb8788c4d5fc325c |
| group_5f429b15f8c459e50d7fea8a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-157 | sft_10cd7c0b7f2cc5faf56257b4 |
| group_5f8734cb999df7d7417bad34 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-3::ART-270 | sft_182d80269124d6a83436ace3 |
| group_5f9a29f8b5ccf91d98e40745 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-360 | sft_53b3f4fab51394495afc7688 |
| group_5fbd314b2a1fd124ed47e44a | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-3::ART-174 | sft_1bb2aae8c12acca21fa43b09 |
| group_6003e01a6d597cb816f0bbb0 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVII::ART-572 | sft_d046600b6aa0e9c4edee2c8d |
| group_60041539337c13a8e3bcf3cd | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-100 | sft_1a0d922f44b645df0284dcf2; sft_519b225f0e0a3f722db9aaf8; sft_a144e336390c24616c41dd23 |
| group_600ab1446703cf8de8df37ea | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VII::ART-112 | sft_006a1548305c6a66ad3ef3d5 |
| group_605374680d1590e8cab73aaf | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-58 | sft_beb741b281e93cbed8339341; sft_fc6a92c04eab3e1eec159871 |
| group_6068a6f385c1d3c37cede4f5 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-150 | sft_4023acb9b7c70989408f0434 |
| group_60d4fc41d20d4e2b051aae6e | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-74 | sft_450036c6eda533e4ab91cf39; sft_4b4c3bdd2d014f726c8ea090; sft_d9fb2ac848803ede8f9dbe47; sft_e81ab35ee8057dbd072ee353 |
| group_612bf0b06e31000f6dc3703f | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-157 | sft_2c7453a0bac2acace7aa4e1e |
| group_617ee115ac46dc35deabfd73 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-297 | sft_15756e58a3848fe99d3fba59 |
| group_61b94e03650d38bc51ca3848 | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-IV::ART-19 | sft_e20b8937b18676ee21154e9f; sft_e2660457929a12d06e7e3bfa; sft_e92968271e6db08754ae2f7d |
| group_61caff60ebcf803026d19344 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-1::ART-276 | sft_af41e24e3bf0761291b8af73 |
| group_61d662d53994c3216d753d88 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-I::ART-3 | sft_8ff5320626ade5c1fc0059c8; sft_cdba720ea5c24497362bd54a; sft_e679d3b33c6253610bbcbbfd |
| group_62439cc3b14e21a36ea63025 | validation | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27 | sft_1fafc6e6386d0a0c135ed457; sft_42c071b06a77e9fcda74a45c |
| group_6250c7ae993bc50a1b04015a | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-122 | sft_328c69f53bb9a23496e82acc; sft_c4f9746be1e6b57b073efec7 |
| group_62671e7e3fff82c1133db554 | train | 4 | {"housing":4} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-626 | sft_77ea6ea560cc3d303a50d912; sft_95823c91bdcd937dc123fd1f; sft_a3978d533eacbd4cf6d5a501; sft_dad04eec2986106a8893e068 |
| group_62979fab25f6aa108a94d410 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XII::ART-183 | sft_cccbab7936aeebec216f19ad |
| group_62eac54fd53a8d559d94ac78 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-2::ART-17 | sft_81cbacfb31d27fe1c30240bf; sft_83b480635b0588e6bdcba142 |
| group_63479c3ec9d56df2ed6ed25f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-477 | sft_4c9ff78f4fed3f0da5fc4649; sft_a5d1202c2f24e527b5deeb5e |
| group_6356eced93e36f37ce75df49 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-234 | sft_df145a9e6201d3435f5475b8 |
| group_6368891b2b8e8e21c3429813 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-634 | sft_cfd8f8710d970b332ff5e73e |
| group_639c6bb5d0f4bd7cb17a5f6f | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-26 | sft_b301adeef5578be4be2d3e82 |
| group_63bd2d2058ffe83ed50fe418 | train | 1 | {"education":1} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-13 | sft_5183de9621ed4878db4a0652 |
| group_63eae7d013a0b05515fca1d5 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-20 | sft_37a81f2430db56c8cdb40144; sft_964a3af0fc475d7cb2032702 |
| group_6418b4c811f5a6b4f9ac9795 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-162 | sft_3ea14bc5943d1988f53bfdf5; sft_9eeaab85b1350c9e9f6a9787; sft_f4ec2a9db667097c90257d38 |
| group_64a58ec7950022f09779388b | train | 2 | {"education":2} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-16 | sft_13fb0fcaad2a498a633c4d78; sft_8aa53e24ece82b666a3375b4 |
| group_64c56b8d57502bd63e71de77 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-5::ART-156 | sft_8399e399fb726346dfccd031 |
| group_64f19e0c578d85ba9b6e6fb0 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-109 | sft_e83797f32ba7209de9f4dba4 |
| group_652f031f2524f803e717930e | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-1::ART-60 | sft_3d773ace05abe701c2d8f51c; sft_9e9bc42865c02cfd68612822; sft_b80466d92abd71316a4a9302; sft_e3834e946c23af771d42847b; sft_eb7df42464884975f6d8e851 |
| group_6549d6c6c4acb12a13106cc9 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-172 | sft_7abdc6976cf4204c17d1bf0a; sft_902723b380df7a143acb157c; sft_c7712de751a7dac93b15fa88 |
| group_6578df1348d4525854a31d87 | validation | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-III::SEC-1::ART-25 | sft_a9c2d51d9fb3cf0d0dbebbc2 |
| group_65843f1181646def3595e9f2 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-4::ART-70 | sft_465e6dcac1caf2734781202e; sft_675d196aabee883f0054ad7a; sft_8545b47b8a04114d55e53caa |
| group_65b1c1228d2650607053ecba | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-3::ART-84 | sft_ec74327588e1a71a84520024 |
| group_65e0ae6facb0ce5dc4e28ad2 | train | 4 | {"education":4} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-60 | sft_3d41107243b421aa27b7ca2f; sft_7a5120b2b21273c7c2bd5b2e; sft_946319cd37de57b97b94c37b; sft_a8bbc08280aff610278dca45 |
| group_661beb25ef8f97423922a1fd | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106 | sft_61ab78c5208a89a459fd6aa7 |
| group_665302c5a75b073fae5985d7 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-33 | sft_3e306eae7b69fb2c314b79ec |
| group_66dc3880244e73c4c202ac54 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-609 | sft_b210494d69c4fcb278b530ab |
| group_66ed349fabbbfcad1e258ee9 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XVI::ART-217 | sft_7e0a12cec34b052de6707193; sft_7e687f81c0e488180ea46f46 |
| group_680e00102f161bd963a3c1bd | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-2::ART-61 | sft_eebfc440d69fb7a08d691cab |
| group_68768d60e1fe8d9737ef951e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-394 | sft_0e3a9cc698332458a8d6987b |
| group_689c6e44f5e11d8f2853b768 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-88 | sft_d684666e6d51a97f178a789b |
| group_68d2c2eb85072aef45d23626 | validation | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-279 | sft_01f00637775cbdbf0a96063d; sft_142ac0f15a8b7adea43f7df9; sft_395de1cf1404f03e72769639 |
| group_698469920d3a604ad54df6e3 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-540 | sft_0714036b25fd253ccf588749; sft_5d1a3cd56667b0d2fbc25425; sft_f77fe29805ffab4f7ee5b831 |
| group_69c06b85c073185c62f54a56 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-415 | sft_996513e8305215d03a9d7757 |
| group_6abde2e2f44795ebd6e25f6e | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-1::ART-96 | sft_6f0388a36d984e3397b42dcf; sft_df184fd2bb3132fcacc161b6 |
| group_6aca061525dfc4114cde4a54 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-444 | sft_98e43946b5d15c4ffd3ef57c; sft_a61d1fa9dd8cf12c4a120bb0 |
| group_6adf7c8da6ca33aec6668dd2 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-64 | sft_6468b514a3ac293aa245d9bd; sft_aca367813aadabdb2ad144f8; sft_b84965a03b43ec8883068886 |
| group_6af7b989d3fc5a583cdab6fb | train | 1 | {"education":1} | DOC::ND_81_2021_ND_CP::CHAP-I::ART-6 | sft_e2fc85bbbab2e59f2ba723b7 |
| group_6b1b05bb91489ce16953ab65 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-XI::ART-189 | sft_85abfc9ddd44992754a66794; sft_ceb451775d7cbc007c235a8d; sft_d41c5a52d3a206920be8cb70 |
| group_6b59d1986f2013598ca5e44c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-555 | sft_c113687cef02da0ffd88b4fe |
| group_6b5ffe2a5dff19c1d10d384f | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-102 | sft_29d00a88d87d9b1e1804219f |
| group_6c16853a7f6a7adcb52c1246 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336 | sft_c731d8d0e4053215d736ff06 |
| group_6c3b657fa22796ca2590ed47 | train | 8 | {"labor":8} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-5::ART-163; DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-5::ART-164 | sft_6e62ed0be8a19362865463ef; sft_825e3ce4e92f4170e9fad412; sft_a9541f778c4b7327974829d3; sft_afea4a47d4e5bc1a3cfd850e; sft_cef211b4f87269f924dfa41c; sft_eb7c161141bd7a0abc9cd158; sft_f53361d5f78919bc51d08cb6; sft_f90584b9b722bcf1675bf4e0 |
| group_6c51b732cd088af6d29bf330 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-72 | sft_9bbefe5eb3c5919c8d1c852b |
| group_6c581f0e0f627b160b3a244d | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-1::ART-35 | sft_99c9cdd3d366d59dc940b836 |
| group_6c700f47b2063aef67d31a6d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-516 | sft_7636a7fe67ba453f0ce302b5; sft_bba1f89cd672548b6ebba177 |
| group_6c8d8f05575dc1dc4200393d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXVII::ART-678 | sft_c49b92f461cc5d508f739c2f; sft_f2fb7b17ab449a35fce4e572 |
| group_6ca4d0a593fd78a2e0d83a83 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-8::ART-505 | sft_7e70fccc3fafcef9219cf239; sft_c14d4d13b93ac243f4e99e4a |
| group_6cdf0a37059c78564e83c587 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-X::ART-142 | sft_22f468e93f913b76e17b341b |
| group_6d40ed6586e382c5a7631994 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-5::ART-333 | sft_47a60d822d565850f5fbe692 |
| group_6d8b4f35727d8f28ba7c5d96 | validation | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-3::ART-111 | sft_8b0df5b36320189d92b4f8bb; sft_aac45ff740a08ee072584b6c; sft_f74f2d94953f0e950f8d86c7 |
| group_6da8a89a33264450c18d4c3c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-286 | sft_51c9ef7722a202b49de56c0f |
| group_6dd2ad6adc311355538059a6 | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-4::ART-51 | sft_75531bb33e4c423b415f1661; sft_78b2d3c88683a49c0e24a746; sft_8430f19d7881c91eed6f2e98; sft_b16909391075dc9dc031ee14; sft_ee7de6fd1d7fef7966900fc8 |
| group_6e5c8ff551524bec49994ef3 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-186 | sft_8986838193c26b59360b5378 |
| group_6eeacd67c105cd0f09995d2d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-434 | sft_05af4ead77df259e1fbb3fea; sft_d410498c21c56376058f3bad |
| group_6f46b23764b7d3e982386cde | train | 6 | {"labor":6} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-5::ART-56 | sft_018fd27d973d985df51b319e; sft_295830ef0588dc2294d4c41e; sft_30db271e714555525c89b999; sft_6b9c47298c0579b4af1dfe3f; sft_9a26e01d5dc1cf889dca3559; sft_ba74df8c39b3e1c505ff25ce |
| group_6f4afe0e6bc19df2c6ae2bc7 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-355 | sft_39903a2465182713e36d3eba; sft_7f6c021da53f6986a5dc55c7; sft_919d798074d8cd175277f5c4 |
| group_6f5dff4e93d4dd019a6f94d3 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-120 | sft_868215361cb90c3ee6350fc2; sft_bc508a070475ffcc70874c0f; sft_f6440669e62b9dfe5f92ad9f |
| group_6f66586c273f2f3a3c9423f2 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-615 | sft_9ec9020216c44439484ae255; sft_ded79673c8d0bcb444bacd36 |
| group_6f6d20b40d6bb2695db10ce3 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13 | sft_24afab2975b79d12b64fd574; sft_486447aa808f478f72c385bb |
| group_6f780699560ec8d93aa8a8ed | train | 9 | {"labor":9} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-2::ART-18 | sft_1caf0329cb27bc50ecc119ce; sft_40cae5b86dbb2390a0bf6edf; sft_418067c1ff12f4c24ae4693f; sft_9677a849780a77ba6214940e; sft_d97dec233e686ad97efc0834; sft_dc299c584d4190950b3b6f04; sft_ec46f4b937b761a5a178cc9e; sft_f25a62e150b66356687dbbd6; sft_fd5d0e9052c0b4e3212cb154 |
| group_6f7dd83d7a92af889d640052 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-89 | sft_1d9adaf9d9d511de111306e7; sft_1f848f5168cc1262cd108828; sft_6a16f2de1a5403356aedf0fd |
| group_6fe2317f3857f4ed398e9e86 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-1::ART-33 | sft_446e0f3701228a3e410d12ae; sft_ac2868aa0a7ad593c960c3c1; sft_d5d2ffa1ae77d3fbdc7ba6b6 |
| group_700b3c020889b8be81d9d54b | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-229 | sft_2472f0a4001be38bf0c08822; sft_fdf4a51d5a6ee9dc17879f81 |
| group_701827deb6df8ca05db32c0c | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-451 | sft_aeed39b660bc36cc3b88cbfd |
| group_7030a9dfbfaa83c42abd6462 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-416 | sft_a9c2addfd984fe00cdd6543f; sft_e7a9985e95d4bcea93006de9 |
| group_7055957e25e45a1f9144134d | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-41 | sft_004c4c349b1414414b6b67d5; sft_1f361e3e01d72c166dc68848; sft_4a0d7af5f88060dee7efd91e |
| group_707a8ad3c8fe4d1132b2d860 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-82 | sft_94a15fbce6514748a210b884; sft_a10ad9dbb961cdfca1834199 |
| group_7107df864ae29a8ec3fd1bb7 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-3::ART-105 | sft_726f0082d966aabba631b00b |
| group_71c7c1a9c417b521f5128fa6 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-299 | sft_a085b3cead4dda0a22a09df7; sft_d399615e11f4c4d974942516 |
| group_71d28e615e68d07c7a8b7ec5 | train | 5 | {"housing":5} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-77 | sft_54e93c683ca51d15676805b4; sft_8eb5cca8400631c50bbce750; sft_c2ad150b9f5416c8f105528e; sft_e575ae01454b50a961df35cf; sft_fd716491076332a51c257e0c |
| group_71e78cc3de4348c07557b96b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-92 | sft_d935533e954daee385865860 |
| group_71ee409ec1f1c2389708034c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-96 | sft_d728c542dc2051833301b6c2 |
| group_727237ad60368a879566adc7 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-85 | sft_242d417caa550f239b06fedb; sft_396e082101a7f7ff35134dc1 |
| group_72923b9df8eed5198117539b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXIV::ART-659 | sft_c8d149bb968a44364464be87 |
| group_731139029a3316b54f67d92a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-547 | sft_68f067a640af13561396576e |
| group_7328c5c260feaa72e1436d3c | validation | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-9 | sft_89f908a8c5ee43c1451b43ec |
| group_73f7e90f0ef352ef203547aa | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62 | sft_42ae7163a8458b9aeb075b28 |
| group_7405c442620fcdfa3cc5b9e4 | validation | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-1::ART-142 | sft_14ef28af22ad7a6ca9f684ba; sft_f50368302c9e18e498f292c7 |
| group_74475b94ec00792378a691de | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-3::ART-151 | sft_2b2d8e8bd8cf184cf4bf0c92; sft_3b3b6ec470365dfcdeaf18a1; sft_e1b2f345ae5a5e89b6296af6 |
| group_74afcbad3c6f73643e914e65 | train | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-IV::ART-44 | sft_00e820276aa30e142546ae68; sft_446a3d33d1204aeccbb6a868; sft_d072d38117b9a5a916278343 |
| group_7537fa012c4c9f4c68d4bc0b | train | 42 | {"education":12,"housing":13,"labor":17} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-47; DOC::BLLD_45_2019_QH14::CHAP-III::SEC-4::ART-51; DOC::BLLD_45_2019_QH14::CHAP-VI::ART-96; DOC::BLLD_45_2019_QH14::CHAP-VI::ART-98; DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-113; DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-5::ART-57; DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-3::ART-150; DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-87; DOC::LUAT_27_2023_QH15::CHAP-VII::ART-117; DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-27; DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-4::ART-77; DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-4::ART-79; DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-85; DOC::LUAT_43_2019_QH14::CHAP-VII::ART-103; DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-108 | sft_03befd43cd14e2a46aef56c2; sft_09c37e5ddd0a93f1fad3deae; sft_0ec258c7b814a119b14f21d2; sft_1490809f614a54afd545c3b4; sft_16da544abfc519cee8dbe955; sft_1ab16193002faf8af29194c3; sft_24370696d0370ee25499b599; sft_28f51de24bd36c5a950adbbc; sft_2afa2bb8e81cc9a272b3832b; sft_37e524770449e7268183d661; sft_3989d7b2a252fbc99bc2d4d3; sft_39c9f7577eaaaf0be35005f1; sft_3f5fe4b1b567256587f9f534; sft_4275e3b876e94019e0fecff8; sft_43814bca0dfae739e7081f77; sft_46e653d683559ed9fbeab5cb; sft_48bd6edecd8ab17199b97daf; sft_50609ca24b253c9dfd6a7671; sft_521680ec56dff4da07677e43; sft_52602307b9aba078f267868e; sft_55288edb921163e646554a48; sft_566b85776e09ce3a59d83bd9; sft_5bb55787005ffc766a989e2a; sft_7cc4fafdbd003bf96978fa8e; sft_80550fbe8366126d1d3e244b; sft_81e759a1bf459dbaea0d6f60; sft_8308506fa0165fd31b2ee761; sft_86d499acb114a01b288d04c5; sft_98a6db6be12305f626c2de41; sft_9bb9a54ca856eeb08380e946; sft_a6207f60de1d892dd7f9e638; sft_a8839527fff8f3e411045f2c; sft_c9629e635f66cf0cca37b57d; sft_cbf86f767b54fd77957ca738; sft_cc1b72164683466091e75aca; sft_d4b29a6eb42e4c2a8dec300d; sft_d6dbb6627232c10e2b548850; sft_e0220131d28b3ff48cffff87; sft_e9b5bff9b257a6a2cf0df296; sft_ec95263098ae6d2ce300267c; sft_f25e712c7606cda7170dfd6b; sft_f4836505171f5e77b27b9464 |
| group_75bd2ca6ed701dd9419c9374 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-443 | sft_cc6576af95e640803feea6b5 |
| group_75caf2edd860e92d73ffd289 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-23 | sft_0f22dad32b2ee78d4984b0a2 |
| group_75d92b1d913e9eedca43a5ed | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-165 | sft_45ea3ce865cbe1bd7790c93a; sft_5a5903f911d60c2c1e3b281f |
| group_75dcfa1c0938e8337c546bda | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-231 | sft_e83891afca7558ef6e2a4e25 |
| group_7609c53e4b0cf2937594c261 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-183 | sft_22c4523d490fb970e91e8f6b |
| group_76254333ad3810529b02f937 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-4::ART-34 | sft_4979a92c068247b1b51aaf31; sft_d94e2a812796ce01fad9bd3c |
| group_7653b6f9297c257b87d69e9d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-1::SUBSEC-1::ART-186 | sft_d238a77d72215f1e52b58e32 |
| group_768f0a614681906d03de441a | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-28 | sft_10d7a632eaac82fef49bf911; sft_e193965f3e0955088d4f4b17 |
| group_76c0415394692d1acd04783a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-553 | sft_8659430b6f548be375538a45 |
| group_76eb544897294f5f7d8d0d20 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-5::ART-162 | sft_01c1f9a1d07bd06465d3e9c9; sft_c48f47a568888eb879277604 |
| group_76f068ff84226c6234af203b | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-2::ART-57 | sft_fae522f829e4471ded00f82c |
| group_76f238710724f2b971c5da3f | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-5::ART-179 | sft_6f750e6ac10e5c5f3788e403; sft_bcc30d49da35aae1e4865d16 |
| group_771a1b22cf370e9f782d0590 | train | 4 | {"labor":4} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-19 | sft_3fd863889df6eb92b6c53888; sft_444bd49ca0d780343b1acc76; sft_6ca1663e377c0d3f56c18a80; sft_dbf2208814570494609c38a2 |
| group_774926dd7bd407f99cbfb6e6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-425 | sft_e06bc0a61df0ddf272d9f8fc |
| group_7762ad7e66b8d6d7d9aaab5e | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-21 | sft_0a6a332260de2be07035486a; sft_176d6f82f972c5c489e173f5; sft_342fb605cb6c14e0f91dbe03; sft_a65893143eede36c2bfb6c80 |
| group_7764bdd824d82b1cbf884f4f | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-129 | sft_7bcaf22a19bbb2987f5ad871 |
| group_779fda42e399b8e2ab79dcca | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-89 | sft_d932774d09cf16cca9c05506 |
| group_77b49555e7bcac27749294b2 | train | 10 | {"housing":10} | DOC::LUAT_27_2023_QH15::CHAP-I::ART-2 | sft_1a8cebae87afe1299ca9ea41; sft_1eec0e07ceec6f3c06a3e884; sft_2a10ccc2fc7443fa7b435eb1; sft_654c5f56816252e041de94cd; sft_7a65d3c5cbdc9f7f20d99c25; sft_936eefcabc8a1a67742352da; sft_9d3789e3804e2e831953706d; sft_a592315f0fbb8dba3159b981; sft_f4202ad2b62e2fbfa1374d9c; sft_fe2662e28c342aee8883b52b |
| group_77d083baedfd1e3004a28912 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-III::SEC-3::ART-10 | sft_c85aeca2378ad25749531cbb |
| group_786ca12c89afca41a301b259 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-76 | sft_4ca31ee9a3a1b8dbe5428a11 |
| group_787987bee566f86f048a46c0 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-1::ART-61 | sft_204da8c1342a64a6a41d3a45; sft_41b027bbcca3b21d5acaf2f2; sft_661387361e4343d5b6d3d36f; sft_ac51cc5171dbea73f845af23 |
| group_7893e742a11bf80419078a9b | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-4::ART-152 | sft_1594ea2f9c4dcfb9e055131e; sft_587172fc8e018a3d00593d42 |
| group_78a610531c83dcb64eb030df | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348 | sft_57ec75ec066ba9ba6f1362ce; sft_be3b5575b9bc13a319b47df2; sft_cb41884e96697d223d17cc7d |
| group_78f1b579a4e4b153ec68fc9c | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-3::ART-16 | sft_17a2d7e09484ff726c29cee2; sft_998f0d66e05d783c4ebabbb3 |
| group_78f2111e22964c8d48f8b30f | train | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-52 | sft_36d6d7ca01e14609fcb9da33; sft_61cb46ab83e118198be60587; sft_e51a23161db0e674edd0dbaf |
| group_790133efc6fe33e32049ae86 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-164 | sft_5ac5a87e2e9ad5097248327a |
| group_7904163cee5d2a5abadcab67 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-396 | sft_2a3c97d644402ca3ca3bbb9f |
| group_795220a71ede4d5073a211f4 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VII::ART-100 | sft_4e6b5a92dc9c02778fd06a74 |
| group_7987f6b11e30880def2a6a71 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-1::ART-63 | sft_2dcfd6d08d56befc27c19c93; sft_a77c547856527e5815a50fbb; sft_aa9b7d27837352f7bd55eeac |
| group_79884c8c080a84836265b9e0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-251 | sft_242224dbec9a00f82cf9f287 |
| group_798b0d3fc057b34831426218 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-2::ART-240 | sft_29ec154bb92442c7a66e46a6 |
| group_79b552022e0565e943b61a9e | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-4::ART-174 | sft_188f7e2c38c4b582fe8edd67; sft_85ef490588e6b6c162f70df7 |
| group_79c5a0fc077b16b56fae1717 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-111 | sft_01f8df91b5b0d445da03bc1c |
| group_7a114b7abbe90f10b53a3307 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-46 | sft_85a4306d9f59e66d976df0b9; sft_a2ab264d4eee9fc8fe790dcc; sft_d2a8d9f53dcdcf1c9a5e39f5 |
| group_7a3795a2b4af1400430385dc | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-8::ART-509 | sft_b286c36883b10fc3eb874dd8 |
| group_7a3d66777b63eb3402173c99 | train | 4 | {"labor":4} | DOC::ND_12_2022_ND_CP::CHAP-III::ART-39 | sft_28d0f5f81ce12cc6a863c9f0; sft_6315818cc5b612370123f76f; sft_8cad91b70b13feaa039602ce; sft_98982ce0f25d248b382a5edc |
| group_7a3da1d39e434b391351ba0e | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-155 | sft_7e9d2632652c4e3d5855ba89 |
| group_7a46b412c9b185ae8afdc60d | train | 1 | {"labor":1} | DOC::ND_38_2022_ND_CP::ART-5 | sft_9702ce0f9486f432e3f18eb5 |
| group_7a90c583bedc769deb413026 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-119 | sft_a00d64954b20e65ace14d62f |
| group_7ab2e8a72b59d15003bf7169 | train | 7 | {"labor":7} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-36 | sft_3ce842a1ac7e3be90ba0caef; sft_42ebdd5a7ea07cb9775c3a8a; sft_49bfca4f88926205c9782f05; sft_6182d67b43c04c845d844141; sft_754ad4b9a2a4255a0118bb28; sft_8b75f3cafc17d556fdd4eca4; sft_cf707b013006afd95ff2749d |
| group_7aba053a2b20e30c773ea4dc | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-III::SEC-2::ART-8 | sft_6264db66fbb40db34d9f20ae; sft_98e5614d1160cc0ed78ab205; sft_e9f450bc13dac7d358016221 |
| group_7abe9f836a903679acda3f9b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-5::ART-371 | sft_dba282c038bd719d53c662f6 |
| group_7ac694a1254387d2c38ad762 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-105 | sft_cfd7e6c7fc90cabdba1bf64d |
| group_7afb152d017cdfc9993d8c02 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-2::ART-83 | sft_33f02b140084e7dc0e23ae0b |
| group_7b81541e010dc881b5836903 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-66 | sft_2d91cdfb0f38e49a76d0cb07; sft_eb13fd1a5f6cfd66962fac94 |
| group_7b9d50d43af1b7553386fd7f | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-48 | sft_02d291e937bcf26b74f4d142 |
| group_7be5284ec2fd8f8551a365be | train | 6 | {"education":6} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-54 | sft_067409731c1edc4628029c83; sft_4740db9af56b2d67587381c5; sft_6c494b20ca1e3eb33523e6a5; sft_b23beca7838ab57032d515f6; sft_dc6007b9ad5e1469ceac22ac; sft_f6a24aaf4f4327799ec94130 |
| group_7bfc402614cb945c02436b85 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-6::ART-496 | sft_4952ea9d6ebf8fb23a50b33b; sft_893a906787b8e0ea7b331ddd; sft_f5f6a94f8a2bbe7a0c00de0b |
| group_7c4bb74741d10f816aea7995 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-226 | sft_7581b317af926a0f3d9d3944 |
| group_7cb7b5cf71ea2c360ed62b29 | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-18 | sft_305f780d25a3a7f509445804; sft_c80ba399423e70e285256a29; sft_e6d1583b5b166eed59796051 |
| group_7ce23f7c8f1a9dc0f8562977 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-379 | sft_6c7368ec78d0a31f041dc8d7 |
| group_7d05e03c30d3b8a8bef881ff | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-630 | sft_b08ae4cd5b239dc2a1cdc4c4 |
| group_7d188eb0925169117ca1f00f | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-612 | sft_7685d8b94f849bbaed2c69f5 |
| group_7d33c689eb50d0c2817f136e | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-323 | sft_6490368e744e4edef23e741a; sft_a80c86650f01baa02333c676; sft_eee66e2f1533e8e630ba93c0 |
| group_7d340e5894a3fbdf79b248bf | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-156 | sft_786c4f4673f1a98e700b33fd |
| group_7d4474b52ef6a0c026eaa98d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-315 | sft_85300fec5b3fd41b9a0ef6ea |
| group_7d47435fdf315c04843688b0 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-405 | sft_268745296754cfd4e9ec3591; sft_a2b8ef950733cffcd191965a |
| group_7da395ba5281cf8dc61be1b2 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-186 | sft_2776d978f790e5a228b86850 |
| group_7e5f76bfbfe72e0c5b459658 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXV::ART-668 | sft_dfc5c2b03259af53c3cc8968 |
| group_7ea4e5c20d9fe68b01430963 | train | 8 | {"labor":8} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-1::ART-37 | sft_0cc22d08e66ff0fa5ce20f9d; sft_2ef2336992fb025766e53449; sft_3857357991165481f759bc37; sft_6919d395c96e6f5b80e693ee; sft_a0e69ae22c64a40d159e792e; sft_a482d1aec0d57073f1737496; sft_a5f490e8c0381bf8b87c6362; sft_b445238c21877a28d8168ac5 |
| group_7ed28ae76e5c0fae8906c696 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24 | sft_1cbd2a77d2d3a1f34bf10275 |
| group_7f25ca69350d5783e06dfd17 | train | 1 | {"education":1} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17 | sft_0c6d999e39c4544f299d6ba2 |
| group_7f79e947340c8a24660579fe | train | 6 | {"housing":6} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-55; DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-56 | sft_0c6f9b38e2efd639645208e3; sft_4c9d67d008b71807ad719c07; sft_51bed804c3d611294f7c783e; sft_8cb4e99cadc9b43599bc5fea; sft_cd76f0ffad9f21a31e5a8bd6; sft_e98f4c3a1309a23fae8a8199 |
| group_7fc5495c6e87c21510b3c184 | validation | 2 | {"education":2} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-4 | sft_47a1d1b4920bd9a1a5b46fd8; sft_8b4e2de28bfe948be69ef315 |
| group_7fdf70693b98f93b61eb62b8 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-359 | sft_bd0421036b00b4ccfc065d12 |
| group_7ffc1f58cb88c0cd2c7cea71 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-VII::ART-95 | sft_2468bdf7cf33d3fbc34fb45a; sft_6d8ada61ca214002ae27dc3e; sft_a2972170600c23f552553e43 |
| group_803308e4162dd52a9d2398ce | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-120 | sft_2f74419fe54c773359cff398; sft_4d9faff647e34a3d3e40cfca; sft_5ce24bf3790a821e2dcf01c7 |
| group_805ed58c3322aa6541129a27 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-II::ART-14 | sft_3af9ce68411b92af53e4a40e; sft_501e0452cc1be9ad86234778 |
| group_80a52da96baba70a37ec55b1 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-7::ART-344 | sft_5975d5617b14e95289570478 |
| group_80f75abf05a184560f7b97fe | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-518 | sft_3b716d1782dbf3e47e9db110; sft_4f2036560c11c6f6e1a294e4; sft_a7217c7ad1c8c576231164dd |
| group_81b6bfaabfa6c3bbddc3dee8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-382 | sft_d428783dce9ab4583286c7b2 |
| group_81f4714fc745b512a8e6178c | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-30 | sft_041b2348b81c7ddf5e2e4759 |
| group_820314d41e51051a2e975006 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-529 | sft_8c2580bf5dd48503ea612adb; sft_c6ca62e2743cb7eb139b7e95 |
| group_8233fb3e259782a208181bf2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-554 | sft_05b73289b63b9322270b9cf2 |
| group_8278309b231ed537318bc855 | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-203 | sft_7f54091cea7f430aba1372b7; sft_843819d2d0aa713a9d8388f1; sft_98fb1fa2702a95b6333580fe |
| group_8293171ed95ac25adebcb9e2 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-44 | sft_2ff4c437b3d5975527aeea71 |
| group_82b0037e37e565f5e1cd76bf | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-329 | sft_5df4e638433abbbb80bca156; sft_a88e48f1beb9cd157e4104df |
| group_82d39faefb93676e30c923ac | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-598 | sft_18366df51f36f9e6ea8876da |
| group_82f816f362564d1a1694b98f | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-236 | sft_db3ede75a0ae27235470678d |
| group_830b091840fa5b6aad95c5e9 | train | 4 | {"education":4} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-IV::ART-18 | sft_013dfde7ead5f8f8318f02c2; sft_1d08c3f4d4a3b4fe3e0f6262; sft_bd851bf4daf7bbf3a2c238c5; sft_d97b0a1e00495d64c88552a1 |
| group_8339b27441287d5b5f521f43 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-519 | sft_02249cf891975d2c4dc4b415; sft_9722352dadbcfe155e968547 |
| group_83417f669e3928d1698b1958 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-12::ART-558 | sft_0a34f60d8fa67f4970dc417b; sft_0a46ec289649e32702b007e5; sft_dea2bb1da67d58e7b4e5c900 |
| group_8386e2855359884ff7e395df | train | 12 | {"labor":12} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-49 | sft_046a82527ca5538418d94e26; sft_1db083e1d7332eef6b7f45d7; sft_25e2975f383febc369a8dd25; sft_2962c468d00132700b035e2f; sft_5698f8caf5d655a39a4f133b; sft_5dd22353c0cb69bdb8477188; sft_7881d77c3cb5fd436e541c12; sft_c99c460138cf50eb50955988; sft_ca1029d0ee63bb4a83955013; sft_e50a370f401c4bdfbf2fbea4; sft_e930584307e67ee5d45168e6; sft_edbc4068844eaea4324de826 |
| group_839f4fc356993a12c343d609 | train | 8 | {"labor":8} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-25 | sft_000893fb0f745f25be9118bf; sft_034a2e2f998bacfd3d5af46d; sft_38b0597048dfa0ddb92db76e; sft_407b840472d6fa534499fb99; sft_515ab68b95bc50f5fda1836e; sft_555d491cbd914b201db468c1; sft_9748707dc4f26879cd929ee5; sft_a876449daaf2227a547f682b |
| group_83a31493f82e5e3898278a02 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-2::ART-43 | sft_5ea205bb2fc974dfb1e79d2b; sft_7d107bca8972a973acff1b65; sft_973839c3fc5dc63717401dde |
| group_850a6c118018f86798c4f100 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-4::ART-109 | sft_dcf15d8d5fb312b6ec95bb0c |
| group_85659b83723dd4d4dd5383fd | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXV::ART-663 | sft_fdfbefb0f5e888d55fd3b0a6 |
| group_85dc8df3bc6d59ef590538fe | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-88 | sft_2b86a7eac01dde77a2695c6d |
| group_86dd1ef2a63d7d543c40a1f8 | train | 6 | {"labor":6} | DOC::ND_145_2020_ND_CP::CHAP-X::ART-89 | sft_11096d1cf81c16f98824bed6; sft_1d3e81207659cae8170b043a; sft_36f9be5e6ccced82fde3924c; sft_405a3c41858c36a74aa7bee8; sft_adf8ada08c834f607e24eef5; sft_f2e036050b12ad6ef4c9e6d7 |
| group_86f540abc35f5b06d0f91863 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-258 | sft_32823f1b98a739988235fd3e |
| group_87a28caf5999edeae79f34e7 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-3::ART-17 | sft_9d4feaf9332f86a0a5600379 |
| group_87a7cabbdbf2b64e117ce34a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-264 | sft_fd5f4e25ca71d651d5006676 |
| group_880dd5be3526ed3fc4b4eabb | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-4::ART-31 | sft_4c8e021e9e28069db810e327; sft_cdfc3cc61b98fb15a07c2a8c |
| group_881bdf2e1e0e4bbd499d4d5a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-139 | sft_13c1773cc2b5cd69fea95fd5 |
| group_8846b83c9b2b76b370153dbc | validation | 3 | {"education":3} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-IV::ART-14 | sft_4075dffaba817cd353026627; sft_a163e0f84baffa5a81083f6e; sft_c897843755c90e776bde378f |
| group_887731804db2c8b51d4042e3 | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-11 | sft_32ae39c2b4e0d61df3d75f91; sft_49dd29d869b14fbb03358437 |
| group_889930ef14cdc594252d37fe | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-67 | sft_685b5fdf4dcbf895b450ecc9 |
| group_88b4b1ba1d16c80d94f257e8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-347 | sft_bf0c55d565a176e4df8e5c69 |
| group_88b707a584ced84d6e87e841 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-2::ART-146 | sft_0b6b79a49e7ffebb5ef4dcb0; sft_65e81fbaaa9c804c52fc6e1f |
| group_88ff8f5ffd3335ee1ad82f8d | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XVI::ART-215 | sft_1f8666c98c3fef54262f67b2 |
| group_89021eee3d641f4dc8ce3a93 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-30 | sft_0c1a2f3a8d0996a8f21dab8f; sft_43f4db09c8840c0f58953971 |
| group_89234e3363a51103d9d9532b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-2::ART-241 | sft_9c9240bac80a315d2530af8a |
| group_8999703a40449203fcf5bbb4 | train | 2 | {"education":2} | DOC::ND_81_2021_ND_CP::CHAP-I::ART-4 | sft_23191e246eb3282f4ac5325e; sft_8180355b1047d82dd5813413 |
| group_89a13849aa2091edb7a75f78 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-1::ART-203 | sft_20436804349ffa54e64f60cf |
| group_89b61c5b293b1f2d59395ea2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-464 | sft_611031d078aa941133307b03 |
| group_8a183b8be1268451e339d30f | train | 4 | {"education":4} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-22 | sft_9232b29c92ee7c1ed36758ae; sft_ae79bfec55cc05a0c3d0a892; sft_e14fab9e9b70be23fc6d9a38; sft_e929a57f7a9683675b236120 |
| group_8ae56cad0288297413cadeef | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-97 | sft_150802d0383907e37bf59b6c; sft_b9566d8499dfde10d8c3b00d |
| group_8bcdd109646307cae63331e3 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-2::ART-69 | sft_1e3ed5eb4f24b10a00802bae |
| group_8c2740ee81aff4cd7759819e | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-III::ART-12 | sft_21917c54a868430f7c3eb0fb; sft_78151f78b600b9ee1ce3b532; sft_c8c8bb1275e70b7d6a87d2ec |
| group_8c46199809b04c8208333292 | train | 6 | {"education":6} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-5 | sft_1afc6cd5a2355f0b06bb6366; sft_3b1e4d20df07c089daf61caf; sft_7743812960f52821981ae2d5; sft_ad00e47f37dc20ef8919e732; sft_f90f247119b9788f531a4130; sft_fa6a970b2f2d9265abf78f23 |
| group_8c989e37f486920e0a0fd50d | train | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-51 | sft_244902a6fc4e2cc66bcf26db; sft_301c9b981b24d107b845d615; sft_5db504e82b67b9ec54b1c6e5 |
| group_8ca8ab9ea19c3e61ee7645c8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-469 | sft_5ca63116af6d9c61f566f8e7 |
| group_8cdab8540181b18cfc4fdf64 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-5::ART-53 | sft_1494ee05db91af5542c1462f; sft_ffb5e2e03a048e9304b755f7 |
| group_8d5e1535829c0ba3c2892b07 | train | 10 | {"education":10} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-III::ART-9 | sft_04a2a953b220d8c2a41a30d5; sft_080155832f144a3774f54e39; sft_2ac9ed7d0bc16bab62c2dda3; sft_6602c22642e3e8ec2c77ec7d; sft_82c793e44cc503792033b98a; sft_915f7455832744ebbd8158d3; sft_bd6430e57d698ec5225408ff; sft_d8cb0eb9f62ce06c0958f9d8; sft_ff2f2b0e68708562bdd7d079; sft_ffb63b5a0c950f929c9ea439 |
| group_8db2eb0d1a486e9409ff4e41 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-122 | sft_a8a04f7a3ccc6f836f4ac6f8; sft_da234eb6f3a1b681ca817bd4 |
| group_8ddb61d6eeeaa0204a829dfa | train | 5 | {"labor":5} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-2::ART-80 | sft_5592ccc62657991c0e0d462a; sft_855c9be6ec59cb2b2a992b2c; sft_b6e824cb52aaa42baa0ce50f; sft_dea4e5fce28c384d248a3961; sft_ef8db8b3761684e41131bb15 |
| group_8de5199ac2292beb1342fd4c | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90 | sft_194af89022850f2d2025041c; sft_ef152267a7e809b23c1dc828 |
| group_8de737b31124f220ea45abd5 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-227 | sft_dfd9008bec52140bad69810c |
| group_8e40ab06cd2221d54031ecf7 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-70 | sft_93d3984c53a69a03be6de110; sft_a7405b4d60c645cf4ad3b1e1; sft_c4e1789952774d76597d4c32 |
| group_8e5c41fad69a00b240641571 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-537 | sft_6dcb2890944d38f6d4a53db6; sft_8b82751ac2cd52fdf9af5b57 |
| group_8e7599ff70426fee787d6337 | train | 5 | {"labor":5} | DOC::ND_12_2022_ND_CP::CHAP-I::ART-3 | sft_527a4f26e6156932084f325d; sft_6662e6b088c71e226e1a24b6; sft_82cde6d97a71456b71825fe4; sft_84ec1c9bad7ac342886228cd; sft_a53ce01250280a1d2fc09c17 |
| group_8f006c3472959ea6e1743fbd | validation | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-X::ART-90 | sft_ba1e02cdb9199af51749d57d; sft_efd0744894e5264bb6698d88 |
| group_8f4d4ea6e3c88043b0632fab | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-601 | sft_431be4c026b2880152c58fbb |
| group_8fad0364695f724db38fd8e1 | train | 20 | {"labor":20} | DOC::ND_12_2022_ND_CP::CHAP-I::ART-4 | sft_2fae330c87ce8a48d3a62d5a; sft_36bf42ffaf58d063a4ec5587; sft_39293156797b984efd4d3dae; sft_3bc3ec4770363c1e402e79d1; sft_3bde0a92a7522d026a38e23c; sft_5033994abd07c1e28d75833e; sft_56060071c3b94c1bb91d9701; sft_61fcf4fb73c8b130eb8a79ed; sft_67629b958e0716b97227b2e9; sft_6bb746f0a0fa512dfabbea74; sft_6fa71524c8751bb1a278fb09; sft_77267e371c5a6693e95ea2a9; sft_8029d2ef61fa3b21782272a6; sft_894b42ae1eab321f2a9eaa45; sft_9d858b82be25b49958ed7886; sft_a615288fd91fa6bdc3bf085e; sft_aa7e6e570ce621978218f30b; sft_c0a921f9848e50317f4b0a19; sft_e0be827c5bac4436d21134ea; sft_fd15d603d50bbe84464f8dec |
| group_8fd077db2fc1514d775613e9 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-3::ART-67 | sft_33615e62d63c8acce5dd3b7f |
| group_8ff83c329e73c4aecdac69ff | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-619 | sft_41f871415523d1e21c4aff86 |
| group_904847286de879336ab7bca7 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-90 | sft_df83c4124bf36807af004263; sft_e6d67090adba7f494ec73f77 |
| group_906593875597ee7afe5091a2 | train | 8 | {"housing":8} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-47 | sft_228ea5dc4526716b44177aa5; sft_3ae21cf3c1376b5a76395615; sft_61acdb98af122c65d418a5f3; sft_69f24b460a9aa49308fee203; sft_ce5a9e0b44ca7f8a40a825a9; sft_e27b2540b5e4eaf3b88f1226; sft_ec1cf3c9be6766c59cc4d646; sft_fc3ad299802314bf1b557a16 |
| group_90671434f687a7593af7086a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-599 | sft_323082475c552448e333fd79 |
| group_90c9351c81b0b6da8bfb7cdb | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-2::ART-47 | sft_ab642ea64f6abf73ec94e517 |
| group_90f3430c5415fa7407ea2f3d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-47 | sft_1cd1e9e7f4212e767699e37d |
| group_91577656dcc0072a4849b2cf | train | 5 | {"education":5} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-III::ART-14 | sft_204807f9534ecec618406af9; sft_39c494b6b12c8ca39dd0d72c; sft_7e5c1865cf126b9f27f86426; sft_c37ffc0434bf6321d0e3892a; sft_f219fd6dead2fa786423a97e |
| group_91c9c0f918fe4493e24dcffb | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-I::ART-4 | sft_70efc86ee6b54e87865cbfeb; sft_77aa4fea8682b022a9f1cefe; sft_7828dfc3ab005b0eb5451d51 |
| group_92001746c7d3aa6f18556345 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVII::ART-571 | sft_e0e85855cb2201425a3a0e7e |
| group_92156c06680ea65a1837a77d | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-125 | sft_4c6a03857b631b81094156a9 |
| group_923f36430369d8f5ea75076c | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-3::ART-72 | sft_0cfd9e470fbc53e3007f06fa; sft_2fa653026cdf6545ac90941d; sft_a97663b8f04158a31eca7930 |
| group_929cc996c19d15792c89b9a0 | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-100 | sft_3823375b8c0575b4fc655505 |
| group_92bd17f4f14ab10fa76aac65 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-5::ART-165 | sft_642044ce4b10af349967b478 |
| group_92ddf2fc4453c3b598124b7b | train | 11 | {"housing":11} | DOC::LUAT_27_2023_QH15::CHAP-XIII::ART-198 | sft_07b4723860bda7ce956f4d24; sft_0e93df8006f83b82ede4278c; sft_1b9b9aeb291c4ed54314a850; sft_2953e689d39f654a2b5bcf0b; sft_54e2888168079d13fa11f309; sft_5975f90a82f048e07a4abfd9; sft_5acd1ecf16e75f8558f801a2; sft_6814a3c49baa1a91fb405dac; sft_a2f9b9e5692c6ad219ee6551; sft_c2aab5b24ae0caa95099d552; sft_f34f465ef9d8d9071f6c3ff0 |
| group_92de241c0af9475dc394fbc7 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564 | sft_24c43ea15c6bb089572af8c9 |
| group_92f9ca0c2b3b1ea3c7ff6f65 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-466 | sft_2c26d02c17510c0b7ceb672d; sft_b7f9d4a852ee0f7074743c59; sft_f7142305df4c3efc8dd476d0 |
| group_934537da9f2f91d61b10d5eb | train | 1 | {"education":1} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-3::ART-24 | sft_4a50f586f2e7c33c812d0a87 |
| group_9361b531aec5aa15f2321072 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-2::ART-14 | sft_53f9eac4c632fd8413e0d8ea |
| group_939475cbaa375d33b5a2c2b5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-549 | sft_511089c56d38b97b6b8e7789 |
| group_93d15ccfb2d0094f8fd740da | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-66 | sft_e2b3cf37ca3f9e91620040ce; sft_fee51c353ba1e4acdbb54fea; sft_ff2b51580cef161d78ce2cd7 |
| group_93fd804f85bc9d459db02c36 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-X::ART-137 | sft_73ce1597e3c277d44bc4d578 |
| group_9434075a1b38c1ad71cff15d | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-29 | sft_e07f1321d34abaef67cb47fa |
| group_94a15692a3fd33d0224f9d61 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-18 | sft_80e1277367afe730a677c58a |
| group_94b83eb498408c8f0a4e8bc3 | validation | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-3::ART-74 | sft_be1756aefc6de9f68c262ebe; sft_cef95e113e6553059b96e1de |
| group_9521e4de91a657b354fa209d | train | 6 | {"labor":6} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-176 | sft_16e5597b3659802000f34cbd; sft_2f25476829d938708b71cae7; sft_43e2d37ece88d0c7a1f065a7; sft_5f70e6047db09a9790c1e692; sft_77211d4e21e3e3263f9005a2; sft_c88bdfa1ab6df8020d4cd892 |
| group_952cfeadde226d25b82e10e4 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-3::ART-35 | sft_e93945a8ae3885679a74c50f |
| group_954af5eb08945008e6e17aa9 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-2::ART-590 | sft_b5f81ccda4dacd0db8508e2b |
| group_956139ac861edd9b14c6108f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-431 | sft_0d87e5f81546034d2ef01b06; sft_c90747dc3a76e37dc5e70f11 |
| group_9577fc3b48ebfe2df8dc1fe2 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-4::ART-137 | sft_69fdf44eaf51255a5f170d8b; sft_c4ecbde091ab4a9b822d10bd |
| group_958e860df046bafec360937f | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-138 | sft_d6085a7441f643bace112d06 |
| group_9597a6e97ee65e19f264cf7f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-67 | sft_669249940cd56ea52af10280; sft_fdfef030d72cdba832503f47 |
| group_95e7561ef2726f7405ec93f2 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-26 | sft_36e71fab0982dbd6cf4f5c07; sft_6b9c7f171f8af61888ab518c; sft_9e85d7f4808c8437b5ed26b9 |
| group_96121658866e5f7545fc9fad | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-6::ART-185 | sft_84e4929fe4c902a9ce9977e9 |
| group_966b6e36cbb865950af1c42c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-224 | sft_f49f9875a059b645deaef77d |
| group_96a82cf9ddfa667ce2f9f89c | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-321 | sft_515c7092dc7b19816fa83f0e; sft_a06e2b5d79579543f5792a71; sft_dee997d8ed9241f951b2e3e2 |
| group_96e3de55074dfa43681bd0e1 | train | 4 | {"housing":4} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-150 | sft_042aeac1d5723a389b5a83fd; sft_4173b4af7d609fb90f2309eb; sft_67fdf57d13a6ea3017442a60; sft_ff3563840d6f27316fa35267 |
| group_97c8daa0eb7811e4ce3f89c1 | validation | 5 | {"housing":5} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-534 | sft_28d46c001c15fc568eb4a382; sft_29fa8ae6ae29850106c03e5a; sft_2edc5d4213abdee8f2776587; sft_a322a5504ae1f553d646109a; sft_eabdb888ec1ec5a94d0c2a21 |
| group_97e00527eb0e93d4d951616f | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-356 | sft_4e1a91a42d854d8ccab2df76; sft_5a9ffc7d2e95be0fba4e64db; sft_85bf08833b81a0ecf195e391 |
| group_97f1d83d5cadc4e41ae46771 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-3::ART-271 | sft_2750657ed0c6aab3a26bf2c0; sft_ff27d8299b14c531b18023ee |
| group_9829629ac9c6acb0ec6e6236 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-115 | sft_3003844099b7538f2266cec1; sft_f131c26d5118a75ea76e82c5 |
| group_9878634528fe133128a12a9e | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-545 | sft_c13c487ba12726a1683c1c3b; sft_ee40e5908619dc08a8fbd6b9 |
| group_98984261751206b7e46fade2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-403 | sft_d39a882fd41709d95985c0c5 |
| group_98ae320cba950757c2255dac | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-III::SEC-2::ART-29 | sft_649d079c461846789540fa7d |
| group_99032b8754a21a88a3e6b065 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-IV::ART-59 | sft_b84d710f71f66ca8beebbf6a; sft_c7a5eebeed23cc8a6bb6894f |
| group_99069cd73dfb253dd3b9a757 | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-4::ART-111 | sft_56279213ae4fd48dbc6afb87; sft_b862b286c5ba481ff3f9098f; sft_c51d8789fca921bc9ee46d64 |
| group_9909ff56f31b55484d22acdd | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-521 | sft_167896d96b97669e5ed9b3c4 |
| group_99356eb9bd7ab44fd85d1d53 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-8::ART-510 | sft_04ce7b0b9804f12ca1c056f9; sft_ad7ba5615192db8242cd5370 |
| group_99b0aa61cd150c0aadc08efd | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-160 | sft_11584e28cdb8edbd70a2fe51; sft_66b01edb1f589108b7664fa1; sft_aa6d5f00e1953eb27b11281e; sft_b551ae0eb8f3765bf03ab78f; sft_db783b38c6733cda9186127e |
| group_99bcbf8266feac16e6642e4e | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57 | sft_7507c21803fe8830be7b751f |
| group_99d7e3098f6e375b6d624305 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-291 | sft_68dd63e5b1affce6ec946230 |
| group_99e96e3929578166386cdab1 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-400 | sft_ee5712630bd36c084e0348bf |
| group_99f7961fae2dc62fc711f36c | train | 3 | {"education":3} | DOC::ND_81_2021_ND_CP::CHAP-III::ART-12 | sft_59afb6862cea20a64fb14f13; sft_8fa40e19b0f151812f029677; sft_e87c031014d5d06ca5e3c416 |
| group_99f817ed4ee3719791ac8826 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-1::ART-200 | sft_e49de2e026c132acce510cf7 |
| group_99f904ae0fa35229988400a4 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-34 | sft_56ef16bc007715c5d33e19d5; sft_bf6458d1624d5ef21788e2a6 |
| group_9a0734eeefdef3cbfad98616 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-I::ART-1 | sft_a73a0cdc8d909c8de7cda0e6; sft_eddfbfbb9f36f396fae9a390 |
| group_9a7400be5600bea620cfe965 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-3::ART-60 | sft_4146c589aad5d0484c6a89b0 |
| group_9ad3154b94747a6a229f5a05 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-541 | sft_15d14714fa02fee158ad95b3; sft_1795fe5db158df9f05fa9394 |
| group_9aebdcfb9b710204e7d80f7b | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-119 | sft_79097d887756f635f79b30f6; sft_aab0a97d184184bff90d9dcb; sft_c7126e1b1969e8f0b29a8a7d |
| group_9b35a27d409e376b56ee48b4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-2::ART-206 | sft_a7a705f92c57e97465df451a |
| group_9bb6039e8ef89aa826130da1 | validation | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-3::ART-93 | sft_2d64bb7208ea8ae189c5c982; sft_7442040a8a18847ac2b01ebd; sft_7c1e57078a6d0fa4a7302600 |
| group_9bc097a95d4c6ccb60ebe327 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-X::ART-135 | sft_5bc6fc471bf374cbf0b2f866; sft_62ec1db3cd40ecfa90b066e5 |
| group_9c524d3781cde1ccdb23b8b3 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-398 | sft_5d443c88c2f071bd59b9e9cb |
| group_9c6193e5bb85118c5a0c813b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-168 | sft_726cbce48770f56a8796c0ec |
| group_9c62dbf36357765ae48fc5ea | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295 | sft_f522d70ee27c4ec2323ed0c5 |
| group_9d0ee8063addbc0c47f7d81b | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-62 | sft_0facbb7981c140e226186a18; sft_6c83bdb27356c2e241fa0aed |
| group_9d341f5d08f60903d514288f | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-83 | sft_624e5471752066db0d681419 |
| group_9da9a93d5827606f50b461b7 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-153 | sft_0f455b36231b89efb6058e10; sft_6a453da3528f52051ce5e451; sft_935086b472a440828cfec08c |
| group_9dd530aec13b4c076115e354 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-III::SEC-1::ART-6 | sft_a5373be9760d90d50c6abe88 |
| group_9e15cb627ab1bdfd435e609c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VI::ART-103 | sft_1ac496a1025ed99b8a9ff318 |
| group_9e367496b656739efbb292be | train | 7 | {"education":7} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-1::ART-104 | sft_4679c1f5b32823a07edf68bc; sft_570ae29ea34730d5b0ac46b7; sft_78e38d2fa16f8498fe44f0b5; sft_b8e36e26f0e427c7b3fcf3ca; sft_e5d4ff093421fab4bcc92531; sft_e9af9e5e6d76a91282e94f7e; sft_fe1424de32f85cddf5eeae50 |
| group_9e3e2a7b53a97dd2c0ab0da1 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-37 | sft_8931a7ff1c98f00d54d631df; sft_eb601f7b16879be0793614a6 |
| group_9ec1987a6e031c2475a97423 | validation | 4 | {"housing":4} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-524 | sft_67818f565dc0a9ecc0827a8a; sft_7cd41ad142615ed97e711daa; sft_a3af489cfae7788f6dbba0cf; sft_e863900075fb6b20ef508905 |
| group_9f4691e62fd975804a735883 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-6 | sft_70aad3d198a752d8806a5b53 |
| group_9fa5715852ddaae62f424e9e | train | 4 | {"labor":4} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-4::ART-33 | sft_5701945e860e04d0ffad0e8d; sft_72f1ce3a87c366ac8bf98862; sft_900098d5830c272479c10271; sft_a97ef04ffd0b128c4f18719d |
| group_9fbdbc248623f0cce9afaba2 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-4::ART-38 | sft_c4cb6d2c8dd317ffc25562c3 |
| group_9fd3ec6bf01c18ec767e243e | train | 1 | {"education":1} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-V::ART-21 | sft_aebb49a094e0d5ec31c6f15f |
| group_a00baf9d584aa1a35b5be9a2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-245 | sft_fbe946370bc85882582fb146 |
| group_a02a7299379bbbacacf5d434 | train | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-30 | sft_0c259e835401af0e9e19e82d; sft_14d8e54b3963a1005ef5097b; sft_47f15cc48316b11d8ab0c00f; sft_a61922ed50ac815cbe03f4a6; sft_d36987c511dde20485f748d8 |
| group_a0335bdcfb5a8d9ec9d39944 | validation | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-12 | sft_421c4125e39cccaed6f7d56c; sft_e639caa4bd68e22fc2481249 |
| group_a057064c1bbb14a15f976553 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-3::ART-461 | sft_a85eb2ebfeae7897e8c804b8 |
| group_a09ec3d4272ab9bfd1495e9a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-2::ART-456 | sft_a19a0c2b38c72085ad30f1b4 |
| group_a0d7bacd1819a9a7c02bafd7 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-1::ART-163 | sft_23403d86f01261bb1ca55a4d; sft_8f15f3b343bc385076870538 |
| group_a0fe1fe5e99ee5f884905b26 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-468 | sft_4f97879eef449f2d6e848bf1 |
| group_a11302f017ffb2aa261ff503 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-527 | sft_98a40ffcdc1c21d2ba845c5c; sft_ee9721767e30e0a865276dda; sft_f474a54232bd1daf672027a7 |
| group_a115cf6fb6b028b4584e2ab6 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-1::ART-159 | sft_97764c07f69a08c2c962acc9; sft_addd499c1290ed41c83dcdfa |
| group_a14e33ccfa4575524441406b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-1::ART-588 | sft_c0862e460056bc779bce7a8e |
| group_a1826c071a0454f3ee6bd2e4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-37 | sft_a7dfda8b070fc548b23e754a |
| group_a1913a5d87e5fe7487622bba | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-154 | sft_6daa2073e001712487f097d1; sft_7e521ce673fb1fc4f2adf034 |
| group_a1d910b7db9b8d84c9dd1993 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-438 | sft_d513abf6f3ff479daed5b2bb |
| group_a24adc8c72da53280366d0a5 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-4::ART-175 | sft_bed3a20dcab38d273c3c6eaf |
| group_a24c6925817dd7168f874126 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-4::ART-113 | sft_2a48e834b5353f161d9fda93 |
| group_a25138482d2ba68a7a69ae86 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XII::ART-184 | sft_635c2491553534f60986bf6e; sft_f841211ec743ca61af3c294a |
| group_a294c96a8a7f151a2876b6dc | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-126 | sft_044c70215ab32dcb7df0c9d6 |
| group_a300125bff530586db18cc5e | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-305 | sft_7e5d50b838e7ee967829d966; sft_978df23e8c56fa3e2d33670b |
| group_a30cecbcfd023fed2d11615e | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-326 | sft_a829f87815ea0a3db76977eb; sft_c531d300e032b8b8ebe878b6 |
| group_a38e049aa9a1e6c35324cebf | train | 5 | {"housing":5} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-27 | sft_3ea3a67a8e15c79d20f6fa9a; sft_619d41ad604812f5332187e7; sft_7d9b3a9a06c8b8eb429582c4; sft_d36dddee3b784a0879ab6e2d; sft_e160fb6fe5cd02c46f8ab91e |
| group_a3db6945b21d375abd586b36 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-5::ART-178 | sft_e34175d11a63206c944d9680 |
| group_a44dd682fcfb6ee43bd31243 | validation | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-130 | sft_022aa08b7c1279993b0fb44b; sft_d912756d43754e74de3d00ac |
| group_a4565845c9577d0ccf4283be | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-70 | sft_09ac449eec2047bb65be09cf; sft_3edc25d7fdb0e02af22b33bc; sft_78f020a292677baf6b427330 |
| group_a48ea4d3f51f8ed4d89e5d2b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-1::SUBSEC-3::ART-194 | sft_feb02a8c13cad26226bcd51d |
| group_a49d3a51d1e658589aad8f80 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-7 | sft_8b717d98852ad85ebadf9d20; sft_b9545442b019dabf0ffa73b4 |
| group_a4c18254764f6a581e5334e4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-449 | sft_31261bfc29703a4b652c807f |
| group_a4f7472ab4c0188e48476288 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-645 | sft_ec565e54342cdd63cb20d9c8 |
| group_a53a53bccc64e5892154d90e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-122 | sft_409ec3b5c57ecc5e0bb2746a |
| group_a5555105af4c04112d810103 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-380 | sft_950d305d12511f6da11346e3 |
| group_a560a3f470d6b74b499cc3d2 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-1::ART-586 | sft_9a1b3ad12c9fefbb86575b1b; sft_a0a9790161088ca36da39219 |
| group_a5977ba765bb394ae92ceba6 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-2::ART-168 | sft_3ae0a8db861cb44ff7299351 |
| group_a5a76f49041916ad871f0a42 | train | 4 | {"labor":4} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-23 | sft_078b2338b06450857a7787c2; sft_39cfb7af155b29f2746ffe5b; sft_62f2f7df02ad1bd6aad69283; sft_a18fc4e1bd339cd9b3b3f4d8 |
| group_a5f7d1ab5f5c6adbb610c12c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-250 | sft_bf35961fb1d8be3b420ff54e |
| group_a611ffa1f2a08d4b59062cd1 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-533 | sft_0cac78535c1f6a5c5cef7328; sft_1a4afc221a4187ac4cb5b531 |
| group_a74030855759476d0300f08e | validation | 19 | {"housing":19} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-11; DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-2::ART-39 | sft_00a1dcf45ae3e9040a2daa58; sft_06b3130fc0cf785e476129f5; sft_0fc4ace972865a2025ef83a9; sft_1727c8d41c05cfa3276259c7; sft_2a2f84207fc4c94f0e59b58a; sft_2d4f98596bce570c9e4156bc; sft_2d9f272809a298ccc918da51; sft_60d6bb4c4b838e9407cdf7f3; sft_638310b2f407bb68d45959f2; sft_6c6cd0eb04e45d2dc67b47b4; sft_6dcb92c43da3e252a9b0c0ce; sft_708e97d14bc7c6d92a5eba8e; sft_9bdd50c2791b02c7400f303d; sft_a5990ebf2b384c2d395d45e7; sft_b8a4d571242415a1cba59f0b; sft_cb9db41cf04a387a18ba6cfe; sft_d83e38d236e368a860a44e5e; sft_d955d78dbfc1bf720b2b44a8; sft_dc643f3de5168b13f7394207 |
| group_a763a8f8d0ad88e3cb9b0708 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-212 | sft_aa3e311dedbcea141ef74946; sft_b6031a74475e02ddbbadd803 |
| group_a79def94f63efa8006f08856 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-3::ART-269 | sft_8212c9d00c95cb237a8e1f9d |
| group_a81df914ec08b2df020192f6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-404 | sft_d317c59ed391a1dcd1f89736 |
| group_a83d8fe3c0a927bfecd9b76e | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-5::ART-73 | sft_ef86e7890e0e15fdb6b33ece |
| group_a88a22e527ea36d6858fe21e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-409 | sft_53f4233ddd53da55568befab |
| group_a8f839b3798adf9e686dc5e0 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-86 | sft_5aaffa020a069472a0af4775; sft_7091fa74f23f70cb8fed5e73 |
| group_a922c470537f55f4e88dac39 | validation | 3 | {"education":3} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-VI::ART-22 | sft_1558821226fe45d92789930a; sft_ab5b62f8764db33b7a84d361; sft_fa1057e18a5b96488e3bc81a |
| group_a9322f811361e9840668b922 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-353 | sft_38016218811328d246c29b35 |
| group_aa09158798d4f2f210a1ac20 | train | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-175; DOC::ND_12_2022_ND_CP::CHAP-II::ART-36 | sft_285d46c1db6ff914cc69e4ea; sft_4117fa65ea1f8a178150c3c1; sft_862e2464aecb77c65404fe66; sft_87b937f839d8cedc8a237641; sft_afcd5cf5df02fda85db19fb4 |
| group_aa4e09ef37d694ebec85c974 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-IX::ART-114 | sft_55ed69cc158e4be58fee2180; sft_dd3e9ce45e84695cb5c74f62 |
| group_ab3ac2033e3300e316b8cb72 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-338 | sft_82bb68bc1dbb8032decbdb44 |
| group_ab4a1625f72149b2f51f61d1 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-277 | sft_1a9eb1dab9fa50159d8c2ba9 |
| group_ab54c63846f8a5ace8cecad6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-625 | sft_153e3d473af313db3a2b4eac |
| group_ab5d8bd8c19431954f1a875f | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187 | sft_66187b0f6115b470233d0fa1 |
| group_ab69d5c78687e3836cce0212 | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-70 | sft_1afd1dc4a6afda194e309983; sft_60f8a87e87c01f63e45b7f1d; sft_630c38761355e58f719702aa; sft_b08645d28424194a08cc8da2 |
| group_ab9976d2b057ef8313749af8 | train | 3 | {"education":3} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-11 | sft_3c63b1d5dfb4f0314004c0eb; sft_8f444a21dd354b5127b91098; sft_a1cb2d07495c091c76899123 |
| group_abb525495ec6bb95ca731194 | train | 1 | {"labor":1} | DOC::ND_74_2024_ND_CP::ART-2 | sft_1f999ad90208626b90837f16 |
| group_ac45569d2e86fdd7d50eaa9b | validation | 1 | {"education":1} | DOC::TT_08_2021_TT_BGDDT::ART-3 | sft_2bbff7976ff3375bf185165e |
| group_ac62e5c458cfde23da608f73 | train | 3 | {"education":3} | DOC::ND_81_2021_ND_CP::CHAP-II::ART-9 | sft_05283bec05bd8a4684cf464a; sft_3cad6fbdca3b32ff73b61282; sft_c6e9d92281005ba43b9572c2 |
| group_acf1990560562087e20d6fa3 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-424 | sft_0cdac21816537bf57a54800a; sft_3e0b41d66584777538380c01 |
| group_ad0c73a161f6fa459e8fadb6 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-419 | sft_632593fbc7ce6adda7798191; sft_68591a9d4d0d0df86e13ce0c |
| group_ad3e16fc991c10fbbcf3b82a | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-5::ART-110 | sft_15cc7a0fec7885b61db435bd |
| group_ad69a02b9c644ecce131897f | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-42 | sft_70e0c35af5e16c59f3901db9 |
| group_ad754e26aa4caedc751a25bf | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-2::ART-489 | sft_109ad7033e38500d8bacfafc |
| group_ad7f2be8908515be1e0c7efa | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-647 | sft_c2c7f35822f2c3a388befb85; sft_e866074045d6a6678cd0130c; sft_f9edbef43f5ceed42c2355b8 |
| group_ade0ac6fa8e20b5b34428558 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-170 | sft_1973d7e8937367c28a638c4e; sft_c3471552fc535f750df5e777 |
| group_ae511769362a33ca072be018 | train | 1 | {"education":1} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-IV::ART-17 | sft_5f9746ffca383d7fc13cd854 |
| group_aea517199bba0b7c926d159c | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-65 | sft_24eb092bca3648787db296c3; sft_c388b53a04dc6df7ac646ce9 |
| group_af1757b4c3639089bdf2c5b9 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-87 | sft_5fa984b524383eb3e6dfc705 |
| group_af277a9eeceb60f55b237e69 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-1::ART-41 | sft_38b5435df58c9c5059dda940 |
| group_afabcff64a54a7b9b893cf91 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-59 | sft_ed21d5d0426bc49be534d5d6 |
| group_b032513c3afc520f7ac2bfc6 | validation | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-4::ART-196 | sft_b08f3920df1ee122b85dec26; sft_ee07cbe4136c08b4fc1dcd1d |
| group_b0a6c636a3c023895599f280 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-621 | sft_4d904c29eff4d990d38b4e28 |
| group_b0af0e4ab442db924dfcc4a5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-472 | sft_004932f8c6555406fa285932 |
| group_b0bc1a0e14c2e3ea320e8b0c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-1::ART-24 | sft_a89bb31d83fbde4490ef583b |
| group_b1066a90a7990ceaa43f609f | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-I::ART-5 | sft_6fbc88e00080d2d25061d871; sft_a89637b9648024da803ec2fe |
| group_b11ec35928c9bf06ba23b39f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-3::ART-458 | sft_1d676ff9833e2ecac42dc813; sft_5f1db95144b312cc8fbc391e |
| group_b1248090dd4804feac7492e8 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-1::ART-53 | sft_484f4b069042582c4a60ae8b; sft_e565f4d3a157f00e8013a750 |
| group_b14d36ddc43fa5b8caba16e1 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-2::ART-16 | sft_210e3c9101ea831d63db0c19 |
| group_b168c3751b3966569e83abc6 | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-88 | sft_0bfa18e0317271d43462355a; sft_21c19aa3a2b56cb7d5570de0; sft_7da0b95af6f4c16d96f56d2d; sft_afcdd6916e2ccc8a8a6476e5; sft_bcb2bb3057e474f3c9073865 |
| group_b17bf4dda3b1d342a2c4156b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVII::ART-573 | sft_02084b6f1ee5f53590261fac |
| group_b1a88cfb4f825ad4ab5c49ed | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-200 | sft_cbe0d9d65886b4c169b30752; sft_fe8673e82dbf18b8c9214fd0 |
| group_b1dbce9cf3b9cf0d7aaa80a8 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-298 | sft_149e1622a89131e2c0f3216f; sft_9563f5e5f008554aa29974e8 |
| group_b1eaea36b0553905b2976f21 | validation | 2 | {"education":2} | DOC::ND_81_2021_ND_CP::CHAP-VI::ART-31 | sft_23837542912cdda3dac2a012; sft_700fa4e843b1781d2740e430 |
| group_b1ebd422bf1969735e5857dd | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-11::ART-548 | sft_de69970931fec2b8d57b368d |
| group_b246a273438f3eeae3375fee | validation | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-68 | sft_476d17a549afa0d6a33f0e82; sft_c75632ee69d5460bb6d1962a |
| group_b2bfab1f6251cd776f4dbe27 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-1::ART-162 | sft_08147cb7423cf1e4666453dd |
| group_b2db2e2e9018f8fb5e83a985 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-596 | sft_e3b801481d965bcb354d1ddb |
| group_b308631d986570f7d08b41b4 | train | 20 | {"housing":20} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-2::ART-15; DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-2::ART-148 | sft_0b081685dbb075df4e7f9d8c; sft_28927df2b87638915d4fa28e; sft_47499356a719a4a192515174; sft_5c244d1f6a870da95282458b; sft_5e45dc48b63f6260f8260c1a; sft_6691433a1b5bb7d465b5a51b; sft_7db6e54815b4d4a1bb1d9406; sft_7e38091e44173077d225f43b; sft_7ebc0601ce175955ae410827; sft_939a871beb759f6055edabeb; sft_94a740ccd21ed3a0be083e53; sft_a384cec35ffef94ae3ba370b; sft_a899d87ab929c01252cb5eef; sft_ab1ffb64ed0e2b75b6152882; sft_ad6a6376ec1ee294a8a22a9a; sft_b5e0e7d9d4406c749cd3a818; sft_ce8a63cf68df0acb517c832a; sft_dbe534091ce8bb2bb938b404; sft_dd7b253dc6eada49ac053ae5; sft_f091a3a4abe7ff3a4b646fcc |
| group_b31a1e6b8543f8da56f2dff8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-219 | sft_0e6ced3e713c6b27dad9093d |
| group_b3dab4a6bd33939cf587e5ff | train | 2 | {"labor":2} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-50 | sft_814090f4c1d89f84fc9e31da; sft_a1d91ecb9ebb0f90cf4f9670 |
| group_b3ec9a1f8ee6ada712144f7b | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-402 | sft_9358a8dd6551e0f0e751209a; sft_ce0688c3ab65b61d17c12d8b; sft_d7bfad68268235601598a423 |
| group_b479e81dfa7fa278873a9e6a | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-378 | sft_434dcbe44e845dd5291eda39; sft_c2a295aeee1a96de0a31b4ea |
| group_b517482c79d0a1c62376f642 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-130 | sft_7521f54dabe8eb4d313db120 |
| group_b52fc9ba12e11df96117359c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-528 | sft_aefd8fdf68075dca19acdce5 |
| group_b55802ef629644342bbd9be7 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-330 | sft_9c507179a71d2baab0cd230a; sft_c1e53567b954f5278e486fcf |
| group_b597fb8c513e7892c4d3cc83 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-207 | sft_0fc22f03230dcd2faab70346 |
| group_b598afb3e20dcfeb5aa3931b | train | 11 | {"housing":11} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-10; DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-2::ART-38 | sft_2365119ebca340069426f8a4; sft_2bd2e45e012da0a684901922; sft_3882848454978aeac671c256; sft_60af6b3efcd62685073d9e28; sft_616a22bf4453b87fa0081614; sft_947e2c30df62f279e45e648c; sft_b47086e95bdc51fe41014eb2; sft_ba6a9004f149d32f84431803; sft_cf17becc6e5fbf021ab2ee64; sft_d8ee3b91e89a0dd2fe5b2686; sft_f1c23242ef5f7ca65a8ff76d |
| group_b6682442abbdcc8827212f30 | validation | 5 | {"labor":5} | DOC::ND_12_2022_ND_CP::CHAP-IV::ART-43; DOC::ND_12_2022_ND_CP::CHAP-IV::ART-45 | sft_1dd02b927085622c2a6c7cfe; sft_52adf0728db1d6546efddc7d; sft_675f150e80811efc94db3d6f; sft_6d80f205054fb3b17b3cdd8f; sft_e079ff35e334534750779b37 |
| group_b676554729bbea8cf29f2815 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-2::ART-37 | sft_5884d30daec073af6e33657e; sft_cd6d9fc9257a91f0fb292d43 |
| group_b69370402e27916be3802275 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-340 | sft_af92ce5ac3248555a981d68f |
| group_b6dd34a1e7f65d2d0a29386f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XIX::ART-580 | sft_37d2b96ce7e76eb6922152bb; sft_81a9f6412d03b752bd449177 |
| group_b73a5adc7aa2d21eb41e67cf | train | 4 | {"education":4} | DOC::ND_81_2021_ND_CP::CHAP-V::ART-28 | sft_1ce353c87fc59beb55bb1b4f; sft_5f5de678a59ab055d4d6b7f4; sft_b07575a0597f511d7acfb3ea; sft_e4df7efa331b68338e0b0b6b |
| group_b7645da0bc50f5a7e97d0716 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-322 | sft_32f14c1d11d4ba51038149e3 |
| group_b766f8cf99a7ce36ab52f047 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-435 | sft_a22b7b5340839998e78f4e63 |
| group_b7703b89c8d4ecc7dec8e6e7 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-218 | sft_c31361ee4a1e3f3398ed41d8; sft_f38c05f8b65012f4a2882c73 |
| group_b7b2aabaf603bdfb876f06ea | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-104 | sft_1b743e9fbb48c04a4b649c13; sft_9a544db8926d4abcee6a91b7; sft_c856659658c39f2876e79551 |
| group_b7edd8473c7c32e67ee840e1 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-408 | sft_3a5fd1f1625da8d7838efa41; sft_a6b17bdc4f01cbd9cfbfc915 |
| group_b84f2eb69da4789c633b31f0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-414 | sft_1440b28aa9de309acbce598d |
| group_b8981e86b60cd9d6b6867d9d | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-II::ART-3 | sft_8a4cfef5ac34937b6a75d73b |
| group_b8f664c8b1b77c5aa98f04e9 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-2::ART-42 | sft_d63bf427a3c2f99c1f9c1c86 |
| group_b945ad1ec5734f234bcf0673 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-VI::ART-89 | sft_6e39a87029ac05c9eca48141; sft_7274069954394b913a7f3af5 |
| group_b94bfe17e869cb595deb7538 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-III::SEC-1::ART-24 | sft_ad91d28cd4c1b2e2097c2f22; sft_b881b9c537bff6bddad2b323 |
| group_b989a8902821f0e6323acd15 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-1::ART-585 | sft_c52d1dcf101f020c400a325b; sft_dd3290ef3f5df0d400b69042; sft_e0240dd7e7e4ec742b189c2f |
| group_bae2288b7ad8fa55a881509b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-3::ART-457 | sft_533fc36de178d24c3330e4df |
| group_bb12192c076f2db59495ddeb | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-4::ART-105 | sft_068cd2230bc16b3333464e20; sft_6073a20c1a4a6428e8a8b6db |
| group_bb73536ded8a30f3c77ea5b2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-2::ART-485 | sft_45a698c5902d3318c8e8649a |
| group_bbd243d49729af9f63a90e78 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-454 | sft_0782f5904daa4b5f02b37340; sft_b6bd24511d91d78a6b94965c |
| group_bbe0ff1e968bd9bfb72e88bc | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-207 | sft_95cc19cd1e561e5728c69bdc |
| group_bc3ef68b39ea3a25bd5ae2ff | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XII::ART-168 | sft_810e9ad821e4d12bc257a95f; sft_8e66d5f33cacd718f1d373b6; sft_b4bbf19dd6e8db1ab9f9f142 |
| group_bc91a79ef4040de405dcd540 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-1::ART-161 | sft_3572f0d7b297247981135c7d |
| group_bce22fe3d8c14b386332d3c6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XIX::ART-579 | sft_8f21994cbd63dc86632363d0 |
| group_bd0b6f14b9c1f2d1feeba7e6 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-539 | sft_42f0b3f89278423c4a659e17; sft_afec16dd2a514df2d5d78cec |
| group_bd1e8073a84ff517790281be | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-2::ART-80 | sft_cb93b25abc1e21c9b372b7b8 |
| group_bd6924afa586041d1699d7f6 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VI::ART-102 | sft_3941aef5fd84c6b1a509bd81; sft_92fbf4cfc6c6258360d71923 |
| group_bd9baa7a9395b7c2b159b3de | train | 10 | {"labor":10} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-27 | sft_0ef2787ac46e057e61a566f2; sft_16ce0772a509130e8235232e; sft_1819b1f63e2644e28a9b3e45; sft_2c4c6d037358af9070ea2fe2; sft_5193c03eb593a8da8a77d48c; sft_84f9b4fa1d4adde85f8f9584; sft_9ea9ad9b5e084667d35770ae; sft_a825bc7b6dd674976050974f; sft_aa782cc18984f1374a5052a4; sft_d08945c23dbba86164a7d31d |
| group_bdb144e456aecb1ac0f44e59 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-9::ART-514 | sft_e3ba24befad084f892b98a92 |
| group_bdb2d253828f44a0ffa19fda | train | 3 | {"labor":3} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-4::ART-109 | sft_064a7141b81c9283e02aae49; sft_34d2649ec211d429b36f1ec8; sft_b54cd088b1054a44b51e8a63 |
| group_bde02d25dce953e4139fa591 | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XVI::ART-214 | sft_7c76dd7238cf57af0fede0f7 |
| group_be35b330e0c441f022012100 | train | 7 | {"labor":7} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-28 | sft_0cbed41c2b9ea336a29e503d; sft_3487d24e4dac957d72fce031; sft_4f4bd8cf3d52e14ce2c96430; sft_57fd73a97a8a9c8fc7ebf9a5; sft_5b9ab65dad6a48168addca4b; sft_f5b424e1db04fba1995a7f9a; sft_fae9ea34bccebc34e5bfad5a |
| group_be4daea6af31ec32d4e88f3b | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-151 | sft_b48bd7ce2d2b2e27cedcfe1f; sft_dae9b7a82f14489c3967d09a; sft_fa54a12bc3b3372bfc0fdfc9 |
| group_be66bc54276e946466d6874c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-342 | sft_7fc37797c0658b4e64b1c826 |
| group_be7897beee56dfaed3d93ff6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-1::ART-18 | sft_957a52513a185897886cc622 |
| group_be7cd35b1ce0129dd3ead9be | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-1::SUBSEC-1::ART-188 | sft_37b2facb8d80abd3cabc649f |
| group_be934ff165ddd8cf6937dfbb | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346 | sft_f1002151d3ff5cd9f6cc151d |
| group_bea4cf8198bccd691ce9b8f8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-296 | sft_124a9c17121b9003e1c45e1c |
| group_bee212d803e17a1edb12f08b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-413 | sft_d2e7fd4e3cc785331211d7c0 |
| group_bf0145da40967318603953af | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-4 | sft_c42143ce260492b3bb38df83; sft_f57ea76b788a038d8d6818f5 |
| group_bf13e4c491204e77ba1d2e8e | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-166 | sft_99a11461b4b230c3b7b3c75c; sft_b79fd0364f84574b0eadae37 |
| group_bf434970780dcf2fcea7ce3a | train | 11 | {"labor":11} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-28 | sft_077d16b4784a89540c654aba; sft_1f77632bb2a3c7e6b9124862; sft_32cb8d9ae2856914cf6dbb5a; sft_69ad78a52c9d3adc571395fc; sft_78895ca47905e0b16c9dead6; sft_9ad27bfae5d92a1dec010e31; sft_ae109d8feb91981dcb16bd14; sft_d452ea5692fe95f7e2c22d67; sft_d6cfac1fe2885bdcc19364dd; sft_e4fea54d1c9e5cc74375b72d; sft_e9d05b25aac35b593b21ded0 |
| group_bf6e1b05d53f739f4f59828e | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-43 | sft_78ffc54089898328e3645bfa; sft_856ebf13004fb33724b57972; sft_ef4e1c735e7b7328f9252407 |
| group_bf736e52eefa3cf769290bd6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXVII::ART-680 | sft_de96e04eea4166817757363a |
| group_bf77db4f657c585a18c8424f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-280 | sft_561ee6d60c0a439966928134; sft_ace7abde23d947df465896b6 |
| group_bf8f970c1ed5fef45fa4060d | train | 13 | {"education":13} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-II::ART-5 | sft_04cf61b9669633392c72936e; sft_08ae0bac66d4ad20889c84df; sft_2bba9a7af5b6f6db9375b248; sft_53b88769a88cf57fa04b95e2; sft_5bb90dbd66f03743ac8e6f89; sft_a88b60f5dbb2c1099ac3ab32; sft_ad9c874db9d69529c4ba6279; sft_bed9a7fd5bbf9263b65e6ec5; sft_ce1b52e953f40cc3b63ad631; sft_dd54ae7774ff95315f0effc3; sft_ea554cada5eadad56227cf44; sft_ec94a149aeb9f5920a04642e; sft_f259c777a10615c078564477 |
| group_bfbc444c63f8ce2293874f2a | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-24 | sft_306fc9e85730e280e8670dd8 |
| group_bfda9b9dd42c2302ec9eaf11 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-1::ART-255 | sft_487f063e72a3a2d514261cd7 |
| group_bfdc320024e299657f7f2059 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-1::ART-32 | sft_83c81423b225f622229703d8; sft_a370f76511b9ba13b6a96d7c |
| group_c078f10fdc5ae7c1f65c2bf5 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-437 | sft_342faacbf4434047279caf43; sft_6ba86ed1471e09eba8d27233 |
| group_c09b2e26ac0143a5995f191d | train | 4 | {"education":4} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-V::ART-21 | sft_1137535bc8d8cafc96a31bd1; sft_12d95692a96e601ae8ddb981; sft_69fa4af110a55f6b770e8550; sft_b4609832e2fab6305bd7a38c |
| group_c0bcfd49c89c06a93e319a51 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-213 | sft_6ab274ddb27d321c3938b763; sft_b387d8c855299056827a56bc |
| group_c0ea13bc8594a812cc169a37 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-47 | sft_3deff53cf61e692501e40b58; sft_497d647b2605870b50686862; sft_c55c4d0258bab710d59d58af |
| group_c0fd3ab5daa0cb877b451f49 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-82 | sft_01c05e2f5c7ab4c6b91376fb; sft_2054ecb0143a33105cfe25bb; sft_24d4424442bba927a9018640 |
| group_c10602784dc40edd56036f2a | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-88 | sft_66c27663800464337c5042fa |
| group_c12f87776495777e6ccc01cd | train | 1 | {"labor":1} | DOC::ND_38_2022_ND_CP::ART-3 | sft_3e3e687b67f3d6449cffea7c |
| group_c1420494ce207eb0d54dcb41 | validation | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-6::ART-499 | sft_6ab9e8a27ffc09f93ee46863; sft_84ba3935ce2b4442e580d01a; sft_b5af63b28b8590eed3cecdfb |
| group_c18f64657aab1136a6be8660 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VIII::ART-124 | sft_c5d7cd9267a9143584f9a41f |
| group_c1a34fef932462e87a6779d8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-595 | sft_3edc0c6857be27d404000306 |
| group_c1f829cd9e83601af4e72620 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-470 | sft_142684e22d830a244198162b |
| group_c23aa247e88a154f84fa7082 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-232 | sft_c07ead6a0bc3d46a02274d0e |
| group_c25425af594db69102a4bfe4 | train | 2 | {"education":2} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-V::ART-20 | sft_188416cc2d11777f47df8545; sft_68cca923dcf9f61e783bcf77 |
| group_c287ac913d39c4919d2cd6c5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-II::ART-10 | sft_54fbe7b46cd03d88588b66d2 |
| group_c294a304c904593dafd61f16 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-I::ART-2 | sft_ba7ef6c4bec8e13bc5d52a45 |
| group_c29dc94bbc24319257effc79 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-34 | sft_fa2adf078102cbd5a1aa4744 |
| group_c2b6172cf26470405877339b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-307 | sft_55b3fdd529a30564fe077bcb |
| group_c2eaa31ea61f657e3665396a | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-V::SEC-2::ART-46 | sft_7f106067b8d710a88432c01b |
| group_c33dfedfe2e2e8371147b8d5 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-92 | sft_d1aaea500cb4664cbf973f8e |
| group_c38db9d97f8713c2cae198d8 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-313 | sft_bd1f2fafd274a659caf79355; sft_fbf1d90f6b361da723b6d81d |
| group_c3ce2e923c75568fc7ba957c | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-1::ART-21 | sft_818243c53b5ce90685fe44d9; sft_94546099494e3a1ac4ecb508 |
| group_c50c1c81e1bff91acf0a536e | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-131 | sft_4ab303d2680fee05b3e8d563; sft_65cd9a012e0107d1483b7b8d; sft_94699d8d1ae830ec23ae47da |
| group_c549cdad65f3e3bb2bc45aac | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-39 | sft_4def12fc5fad7159818b2dc4 |
| group_c579a09ce365d9a6fd6dac8e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-83 | sft_328bafaafb5f454f24e61d95 |
| group_c59674eaf3e715547ddd62f4 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-2::ART-129 | sft_45da72cab41d513f7ad3b8ab; sft_9ad1149cd3216e579b5ec7b1 |
| group_c5b3bc3de32a5d71add04e03 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-3::ART-21 | sft_367cf62758cfd2d151462dd4; sft_8da80f2669720a85f5aa26ca; sft_a2f09a583f0b625a408af958; sft_ebcba908e4f94e4c32ea8a30 |
| group_c63d359ed3d788fa1c03562c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-446 | sft_56e095528016b0ab113db2b0 |
| group_c698b26b8927355a6cd0b3ac | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-317 | sft_2cc8ca16f171b5b419b116ad |
| group_c6faa9ee066d73e210b69981 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60 | sft_69751e56467a7ba1f2460f7a; sft_ed1722f14a1af3bb2faae986 |
| group_c74a98db136d1c0892fd2b26 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-49 | sft_15f14098429a08c42f28337e; sft_c6f400a6054460ab9ffcbc0f |
| group_c754bdcddb31cf939d131520 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-1::ART-78 | sft_24de1196e8ef20c6f900a6e0; sft_ed315a76ffca432bc7fb240d |
| group_c76c555cc01b7671fe094707 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-644 | sft_5381d3ac97297c69bbfd339a |
| group_c7ea9d3455f2ba7d596b9172 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-261 | sft_48bf4b18673462c722087f9d; sft_5f6f5c9a7ef10a95d524f2db; sft_fe7374beb1ad0d520addb34a |
| group_c82d86a0b965e50211b19f0e | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-3::ART-73 | sft_48ea798440ba566af7d9e9cc; sft_6faf725edd69469d435e54c6 |
| group_c84db0479c2ea320db007cf6 | train | 8 | {"education":8} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-2::ART-20 | sft_41bd56f6f679e6ba44cc418d; sft_45e3084500bd30ca5afd8dc1; sft_4b22a280b028ab5587f2c701; sft_7ee3a2b6d12f6c5a8409015e; sft_9fde16cdc05e6a2137ce8afa; sft_a7a8aa4f1446719a608d570c; sft_c8c885d68ae9747192526c2a; sft_facefa99b3f360eba55c6662 |
| group_c8b5036e1ed90531b9cafd14 | train | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-I::ART-6 | sft_0b3ffa104bc389bce1083816; sft_1f5be4014df4a35b776ccdf8; sft_3dba5dfc3d76a8efb59b1003; sft_c640f3946f20ee45dbae8995; sft_f3329ab8637fdadcb397ec94 |
| group_c8c1bb40fd8eeca898573db0 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-141 | sft_d2ce9c3f979026c8fcca7708; sft_eb39d5f16f557ade863669e8 |
| group_c9930aa6f2088c132c548dfa | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-4::ART-71 | sft_7ceffa8896d45719ad883e45; sft_c7baff0a1b6552ec5e53a20e |
| group_ca2e9379d778960f8361f4e6 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-2::ART-31 | sft_f37f1c64f562a79f12529137 |
| group_ca7ee092cf77919585436ed0 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-103 | sft_bc6a9b8cbe494644897f00a2; sft_e300f987331ba3a4936c6bfa |
| group_ca81bf3c313b1ea40d45cb89 | validation | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-3::ART-112 | sft_aa37e7385e0ac129bffb31e4 |
| group_ca92469afd0833143a828445 | train | 5 | {"education":5} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-80 | sft_1fd1b8f095ae1f6514f4aa69; sft_902472c202dd78ebb6f36b59; sft_b1684604763a80e88dd5757d; sft_df98c51078383137a317624b; sft_e28243ffe3f9a0d5d9a9842b |
| group_caa399d887aaf833fcf4b874 | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-67 | sft_be8c951057afdd3b55ee9e15; sft_d3d1ad8815fa6bb8ef07157c; sft_d54e42ffc35e2d5a5d92007d |
| group_cacf17e5e7a5c477fb66ee0b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XIX::ART-583 | sft_c8479b708625f643bc73ae79 |
| group_cae2b6847ec9dc5a1be35fe9 | train | 5 | {"education":5} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-2::ART-70 | sft_3f733863f6963ae1ac81c85c; sft_8a69656b5b40deae1a14b648; sft_8de8ef402d5e92d29dcef47e; sft_ca26d31aabc80d9120da1208; sft_dc04cff0424a79e35fb57912 |
| group_cb436c52b97a94a7913fa520 | train | 4 | {"education":4} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-2 | sft_6626a241212e83bf6429a914; sft_6722d9f26bbfb8875c447fd9; sft_6e9b44c0c8f6b4977e5f0484; sft_acb8580268f8f84e87b7bf86 |
| group_cb5896722ffaac981123b40d | train | 9 | {"education":9} | DOC::ND_81_2021_ND_CP::CHAP-II::ART-10 | sft_22c30b8c911879bc9519f96c; sft_41e631854eaa7683e78a1773; sft_548fda472c9b6772cddc40ca; sft_57722d6dce26a5739650380d; sft_9427892975ff07666c2c8fa8; sft_a541e59b70cad9127f156b3b; sft_aa475a1a1fe997a1daff7b0e; sft_b6155cede7dfebf6d6fdfe84; sft_e859a6dd5ad83dbfb78551ae |
| group_cb673d9576eb2fc42c72a8b3 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-5::ART-370 | sft_5eeb3aa89303bae47f90c485; sft_ca6f829722f9c8cecbc0a4f6 |
| group_cbd586e13dbf665afe4a6519 | validation | 4 | {"education":4} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-2::ART-22 | sft_ed8d02b6c54cca3a5b583a65; sft_f8e65367d44f6ae99d00babb; sft_fe51030ffe73425b7fa9d9ba; sft_ff96966c6a9d95a225f3fadc |
| group_cc3097180c970cbc6dbb0ab0 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-407 | sft_5b93cb6886ce84378bd5b406; sft_b305bc30c67020a01ecd0ef3 |
| group_cc6616fb14560a9a2b4fc157 | train | 2 | {"labor":2} | DOC::ND_74_2024_ND_CP::ART-4 | sft_223a1510b848ec1494b34c6f; sft_8548d54f34a14ec161670836 |
| group_ccb6169cf8ad125bfb6f486a | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-2::ART-490 | sft_54af361cc41ff5c034029830; sft_f5cd82c82ae4fb127f0aa0b2 |
| group_cd09a8cac29631a2f3c6880d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-68 | sft_bf9df2ba3e02cc32d8acb049; sft_c81b32ab2a58a65fd39716d1 |
| group_cd0c529f992c8a992e6cb4c9 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-2::ART-147 | sft_04b0762a0672ad96e949f862; sft_3035683ccfb3dd9f6e0b5038; sft_3d4147600bf67bc2463d4965; sft_bbd9641268c1cd34c06faa25 |
| group_cd4211df6c0d360fcb0d2a25 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-281 | sft_02466900cee4eba6f50057fa; sft_1c8577134a1ac344bbc7e776 |
| group_cd45508bcc9c5e85d43336ba | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-184 | sft_1523b84d5123e90b0b239b33 |
| group_cd5718f481a8c72421f939b5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-X::SEC-2::ART-154 | sft_d0e27bac1ba878443ee88851 |
| group_cd5d08ef643a2c75a21ed3e3 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-2::ART-15 | sft_455a8de41d845d258e896e1b |
| group_cd885eca12a52bc9071f81a5 | train | 1 | {"education":1} | DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-14 | sft_1d1170174fa1d48e5aa222f5 |
| group_cda084f7ef833418c08f1fc2 | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-73 | sft_4ad8bd28a29d62045b9a0287; sft_923454904860ad747598f6b3; sft_d248acf746148d62a81b7c98 |
| group_cdc33eb6a6196307f26e3e51 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-48 | sft_2e602b8f2137f0e69037425b |
| group_cde57ec41b64b642201f7c05 | validation | 7 | {"housing":7} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-320 | sft_00143a6c2f365100485f28e9; sft_984c4c2b127777746650ec96; sft_da71ab4a12b79b86a12dbd5f; sft_ed229d7d0005aedf33e7d86a; sft_ee97ea96741ddd92a206664a; sft_f80a91289e81bf1106d2b295; sft_fd2df49adde5d9d87598cd1f |
| group_ce0d1ab7079fd8583335fa6a | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-182 | sft_bfd7675fd079d95ea5452685; sft_d714f700844b6095c9c18198 |
| group_cf05d67fa6b0f7e2d7b82e49 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-406 | sft_824b5b55ccd69a544a020085 |
| group_cf15225069bdba7aa2fca414 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-1::ART-202 | sft_a9fc9b1a125b4f8e2e6f3251 |
| group_cf545e5151d7f4fb2db1436d | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-IV::ART-46 | sft_fa95e67563755202df938b6a |
| group_cf8b8c5613aa7754e1378229 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-84 | sft_e4b4e7b447a95c5f62788302 |
| group_d05e3e6a92469b438e799e9e | train | 10 | {"education":10} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-83 | sft_19af415a97eba715df729e46; sft_2428db8f6948fa5caeeb7ef4; sft_2570a3d27f113589a5096952; sft_5f2e6a6bda1f9210c87de3af; sft_86c5b43ed2f5bb71be82c39d; sft_a116e93e7f7794cf2d38d5b2; sft_afdadcd8b1dc08bf41cdae63; sft_bb260e8dc1a1709b7c6f45fe; sft_bbc406503f9858b7e92ff82f; sft_e0e15a120a88b1af79af1531 |
| group_d06dc636313daeb0a9f5cbcc | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-266 | sft_dcd2d64a91be744f6f3cd230 |
| group_d0b48bbba154e4ba9a55a9af | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-2::ART-78 | sft_912fa1ce60414ce9da6baa3b; sft_ee2d8eb314fcbb94098c5b62 |
| group_d118937130a3807c48ed612e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VI::ART-104 | sft_7a29f3c4a19133df80e49b88 |
| group_d223e5f7d064f15f29cd47e2 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-119 | sft_05206611b68a45d9d184800c; sft_b610ed4d209b11d44509e471 |
| group_d22d51c4803d39c4c18a1f5d | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-427 | sft_5bb83da4f236d671c95626ea; sft_b9bdebca86eb803bd7549909; sft_d39a3a399695e6b1f976eaec |
| group_d2548af64dcc876418019931 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-III::SEC-1::ART-23 | sft_8207f5791e3a1b356ea20c13; sft_8aae09a25dd88cba5f15b005; sft_bbea4d48b6af9b1ff903338b |
| group_d287cc1b8cd8b7401e241359 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-363 | sft_c541f9af815ac856746e6b50 |
| group_d312200a8fbf743cedfec25d | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-5::ART-55 | sft_4eb32acace78b3e698c2888f |
| group_d3b38372b655aa6130fde77d | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VII::ART-98 | sft_ee1a20ca649e92ea3124a1f4 |
| group_d43675822dfe5fa9fdd51fd9 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXV::ART-667 | sft_2a26f93ef54c54a5fd7cdac6 |
| group_d4b8689a7792b7552fc2a163 | validation | 7 | {"education":7} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-IV::ART-16 | sft_00d149f253fb53180d6818b8; sft_4daffe290acac43b39e47739; sft_7011caa0e3208bdfa9517063; sft_72e859d62a96edd48be469cf; sft_90dba32220ec6de5104c3e3a; sft_c1c797c0f833fcd6c9dceebd; sft_f32d1681b7a855c3ac5dca43 |
| group_d4e00f47b1d46925b61352d7 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-530 | sft_8e63f8d00c3fee0ebd9951b2 |
| group_d556c241e9c588aee3fbf22b | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-3::ART-178 | sft_9d1770519104bef4ca24a9ec |
| group_d5d07683f09cea44e8b3f93e | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-411 | sft_15252a58df871504973b341a |
| group_d5e99a0e340c83e7dc0b31a3 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-71 | sft_1d8da1aa97d2f986a75fabd3; sft_dde0b7371a8eb6211e162c06 |
| group_d5fcb38d5cbf23e5dea40198 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-51 | sft_7bf909997fdef3934a366460 |
| group_d614b75ee95472de2bcda0d9 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-1::ART-79 | sft_40091efe1a7def4751c69d0c; sft_9ce47af83d99766232ba833c; sft_dcf2828ca7b87e20d0104e6b |
| group_d6391d6bcb66f925ac6205cf | train | 2 | {"education":2} | DOC::LUAT_34_2018_QH14::ART-2 | sft_52e8ba9cf21cacc7aa76dcd1; sft_f3d0288eafa856f4a88dfb2c |
| group_d662bf58cd34f2f8f431b7f9 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-140 | sft_c58cd81f9f74cb0410e7c6b5; sft_fb8b63026886d7463f17b29c |
| group_d72a8360fc32682faf322220 | train | 4 | {"housing":4} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-262 | sft_3b50d63634f08c3ebc684ed0; sft_56a48788b0f3d8dda2502ab7; sft_c82e12647786407408c1935a; sft_fbc42bbf1b8795cd4c39eaa2 |
| group_d749792ae529a4ae78c5cf9d | train | 7 | {"labor":7} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-53 | sft_2838fb544c4a7cdcb990276b; sft_4642e0bbe7960b56c9f1042d; sft_47d7b3c00c034919ac29e107; sft_b0c60ed02090b35fc40b001b; sft_b895b6c3f11a78e0bc9b46d8; sft_cd5b0f0f559dbf906d1755c7; sft_f1e528cf7595a1c43298fabc |
| group_d77cbc2f1de901dc872f26e9 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-6::ART-182 | sft_86c6d1ae0ce545605679ded0; sft_d45e6251371cd426e0fcfea8 |
| group_d7978d736902fe9582a0af02 | train | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-9 | sft_afff4a4726f23fab55520fc2 |
| group_d79af3e3eb7b2ad0bb880eed | train | 3 | {"labor":3} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-15 | sft_86383be1271baa911c1a83f3; sft_b20b3080166c0ac9f3d58e4d; sft_e49cb46265f13504a4ecc3c5 |
| group_d79f09d30d1f2b1fec4db09c | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXV::ART-670 | sft_3b3056e98be9539a833cdefc; sft_83e73a30a35b1cb9beb1c62d |
| group_d7a8f807306f99a4e02cb623 | train | 5 | {"housing":5} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-28 | sft_1701dcddcd5de4bc4bda15fd; sft_20c131bfb8d094586eb8e3c0; sft_381d589353506cd6aa790f38; sft_a135ad3736ca929a56550c57; sft_ab678b41500d7d315e1b9de3 |
| group_d8063eaf40e7851117cf9dd6 | train | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-42 | sft_aaddc2c751b34043d6573e40; sft_c2966b97ff9b39e783df7b39; sft_cd8f0ed80584fc9a71767014; sft_e64579da7155ec89fd87e823; sft_eb1557e5ef033c612f329c71 |
| group_d819b36089cd6d9df05724d5 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-43 | sft_4cba2db608fde09fc6051979; sft_6c7266e5a4eff72258170357; sft_e12b49c8a48f4c48a9cc3e76 |
| group_d8361e33edfc8ce9bc079aa1 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-2::ART-36 | sft_32a9870ea18b84ffcefc88c4 |
| group_d881b842991051f1d1cccf21 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-99 | sft_351f6c5df7405601e40cf58a; sft_ab98ae7b71407f3077c831ee |
| group_d8bd4c6df7684731f5cf8f7e | train | 5 | {"housing":5} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-II::ART-11 | sft_00a164a4af17aa677d1ecdb2; sft_8794d0925598c1f22f3023ab; sft_92efe093ec43ead05d3b967c; sft_d21318d34e3e8080d9f3ba57; sft_d5225ffc29b568250a3e8d91 |
| group_d8d2c558c008a2b5c0c72ffc | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-5::ART-369 | sft_37b29daf004f2818e2e4ba53; sft_809122b607e1347d7bd68233 |
| group_d8ddb0fe67f218aeb530c238 | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-1::ART-143 | sft_9ffe16d83de960bff66eb41b |
| group_d9115f0cb59d98b86f187700 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-135 | sft_bee66c02d87d23682252bf13; sft_d304e0606e23b3967feabcf0 |
| group_d98fcf943519ba6e49e43f5d | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-5::ART-158 | sft_1012ce0a7e1e86ec3f2e7f99; sft_be0893acf86a124ff2d63b1e |
| group_d99ec30ccdf119141728e6f8 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-2::ART-65 | sft_fc84146b8337d3a4ac354fa2 |
| group_d9e08acbd960644a11b8fc34 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-1::ART-81 | sft_6ec3125ccf80904c598054a1; sft_e83df271bc6831c8170ce03d |
| group_d9eed06327ecf19fa48af903 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-447 | sft_536fde7fad35767742ade081 |
| group_da575b169aca6855a45c3597 | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-IV::ART-15 | sft_284c4166addeab925436484b; sft_a0b3097adc58a9db8aa601f8; sft_f0535d242bb1518f0840fa76 |
| group_dac2e71177a18b2648ac562c | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-32 | sft_1750710830a359200f3fed53; sft_d05036d502dbc347cae649d5 |
| group_dad838a446e81d61701c6e4f | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-2::SUBSEC-3::ART-220 | sft_66c450c3644940b02a79924c; sft_fff892b4116ff90418176d08 |
| group_daf5f1bbb96b925a131fc5a2 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IV::ART-84 | sft_95262a13e919102c5ea11d9a; sft_9f68719e307aaa999f4cd9dd |
| group_db3380241a24bde06cb617fd | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-113 | sft_e0015652ddb9342ae7e56539 |
| group_db56ec03897343990df65b25 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-XI#2::ART-115 | sft_75efb671be9b9a57fe43216d |
| group_db63473ac5b75456be35fd27 | train | 5 | {"education":5} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-IV::ART-15 | sft_3652aa1c5edef9b095fcc5a0; sft_38486aba131a77b3466a3760; sft_606d0653dd7e2256115bfcec; sft_d57d80e6f1c7be49addb265e; sft_e39d53696840077efa1d412c |
| group_dbb0646ae9f99900370de4dd | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-8::ART-508 | sft_a42cae93171982f703a12209 |
| group_dbbb0e82c62605da8158cee0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-260 | sft_0477624a1a8657b6b4cac4fe |
| group_dc1706ac67e48e0df84269ad | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-XIII::ART-197 | sft_65e288020e294f07b5a218d4; sft_e93d9bd53603514d7c26b6e3 |
| group_dc2a6dfb75fe16d429ad8ec1 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-395 | sft_b33ca38ea3da1c5566816e34 |
| group_dc43690977661ebcae6d691c | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-1::ART-144 | sft_54c3617f6142e507c67fdaa0; sft_e45f998ce40e86ca87e793dd |
| group_dcbb8c2df0925f6aa57b9bfc | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-3::ART-608 | sft_5ac76795d47b5a3a6644c98b |
| group_dcbdb5bc6868270b6cdf15aa | train | 5 | {"labor":5} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-24 | sft_107dba31584d4ad558beae71; sft_73bafc163471defa3bde7b9f; sft_9d0c53ced020216811b4cd36; sft_ef1ab12b4f8aa24d91d7b78b; sft_fac3407c14d4184b2c566ebd |
| group_dcd8ac861db3d9dd410b6bae | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-2::ART-62 | sft_427c712bc0959e89a965a856 |
| group_dd1abff332ae08126de4ca45 | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-25 | sft_25dcdfcc581f4f2c00696cea; sft_353e9e1cab1ba4f29252ac9e; sft_914a1b92166e02116f657fbc; sft_ed9f186a74b43bbb12d13cd5 |
| group_dd75c15c098f85abc14be7ef | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-26 | sft_10a08b8e0aee2ac56483ce10; sft_672aa4bb69aa2aba017e3959 |
| group_ddc125222b8e6381a09d6560 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-8::ART-504 | sft_b2b2f03a0becc25bf2395c25 |
| group_de366b575a0bdc7478f49990 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXIII::ART-649 | sft_a8a89791211146a90444c391 |
| group_de4696d0fce80ea19e1d93fb | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-4::ART-139 | sft_61677a6af0669e91347921c8; sft_88e46b94e77786b9877c8153; sft_ab2b4896a7ae28993e045eec |
| group_de59e51ebf7411345844a930 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-475 | sft_58c99d9a37e93b2cced93a7d |
| group_de7565c6af8cf5d2d000438b | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-4::ART-52 | sft_085dde8c9fec016d59bda3de; sft_dbfdd1a98881cc73c576c0ef |
| group_de950006eb65a4112119fd6b | validation | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-VI::ART-91 | sft_49a533e2609bd6bb26383aee; sft_7db4d1b02750e6269d5af223; sft_82abd30c5607f47c6538431e |
| group_def2951747fd34d5c0c197f3 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-4::ART-40 | sft_d89f78389e02aab8c894bf3f |
| group_df5ee9a0fafafbd7bfa86b36 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-XII::ART-194 | sft_76d7273416005168b6fd78eb; sft_a33a7c458e2116278ffbc31d |
| group_df69d4a5bbc9502ef23d5dd5 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-2::ART-130 | sft_c39a3140b87b10d9aaa99bdf |
| group_df6abf34815162bc60000bc3 | train | 4 | {"labor":4} | DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-4::ART-87 | sft_438a8b657e28fec82f9b4568; sft_62597697f6e509d558f570c2; sft_ef4680348b8e5e8715ffda28; sft_fb72050924068ced244da96a |
| group_df9e3f4845b8972fb9d1d9c8 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXI::ART-611 | sft_2005df392b46c5e389d60215 |
| group_dfd4e9a3be9481869cf2d97d | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XVII::ART-218 | sft_0b60539f9ae6b2cf9bc529a9 |
| group_e07c491a75bd367080eb7a9a | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-2::ART-263 | sft_033241b2b3bebc6e275719e0; sft_7ed3d08d8fa772013d72aec1 |
| group_e0851bb298c51c2d7df5562e | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-2::ART-149 | sft_25997511ce87f1303578b3b9; sft_b46e5039230d4c1492d966a7 |
| group_e0889378bd6b28e1695366ce | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-2::ART-13 | sft_2d0a88e7ca5d69fb331b68a9; sft_aac059cb6c5daf1b6a8fc1e1 |
| group_e0fc350d00b54e1e9a5fbc82 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-3::ART-21 | sft_be51ef538e29e0284bbd340c; sft_f5734f074efbc1c0a99397de |
| group_e21f2906dec0c594bce1d767 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-412 | sft_fa0b6f6f805c923c6b9d3d07 |
| group_e2d3470724716bcce0c77774 | train | 1 | {"education":1} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-12 | sft_0ff282d6e2d863e4e473b79b |
| group_e3877c3c245a0624845f7094 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIII::SEC-3::SUBSEC-1::ART-233 | sft_1ee8dc825b3dbb6687d7055f |
| group_e39114c82c2fe9a9b5fe8963 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-1::ART-275 | sft_259213dc848758022e238577; sft_a11f21b2949607fb844f3430 |
| group_e3bde5e025ef3e1bb9ab561b | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-2::ART-29 | sft_161c9987872f0ccc72cd81bf; sft_7c6ee4fb3a4645e24464ac1a |
| group_e3c22d988d9d8b4173b42296 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-303 | sft_e7a8084ca376a6a567a5384a |
| group_e3db329a5a3bf4d2e0e23934 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VII::ART-97 | sft_6ea1361f78c2b0ca6184ed2f |
| group_e45cefd8804d5455f47a15c4 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-2::ART-484 | sft_c05e04e5759f45f00f012222 |
| group_e5200f9dfe694a72ce903f83 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-V::ART-100 | sft_e6b84f4dc96c25b2ad5ab834 |
| group_e5232d631082229bc3d0eb54 | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-87 | sft_95aa2db3aef59cf360688af5; sft_c52c41018b1323f83ecfc69e |
| group_e52a4d5da9fa5e00ac3b230b | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-136 | sft_57df4b37c4bad1d2c40dc3ce; sft_e531885dd592e51776f45fc0 |
| group_e576d99092c3426f1ac68480 | train | 12 | {"labor":12} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-13 | sft_03b1dbe2b40b8c16bcaca00b; sft_1eaef071fba44c4f4d48c4d6; sft_42ce7ae9bf52d9751b7c43e2; sft_7051aa1e8c8d4a2cda103cff; sft_7b20a426cacbf7f69a558907; sft_7d5068305c32bb8d0f316ef9; sft_8269b4dab816d5db48bc83f1; sft_cd21ed3d02940187aed73f97; sft_d6cff1939913ba3ec4366132; sft_d8aae2792600000b9a46f125; sft_df186dc0e175faa16256618e; sft_fd3e3f79c5749c4abc4939de |
| group_e589682730808c318acf2ab9 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-45 | sft_212d1a70e7296e79dfb9add4; sft_7398d82e0cbfa42aedc3cb94; sft_924000c51de7293499472144 |
| group_e609a941963c37bd9a6b9ac2 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-50 | sft_285918d4ca8d103814bef951; sft_4607ac6fb42b1f401a261b60; sft_8649e1324cec25ec803bd3c7 |
| group_e6411d049402f535717d2183 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-1::ART-144 | sft_1091ddbc974305b3bbe4620f |
| group_e66148f21df9647a49121af3 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-294 | sft_f6821026b921092a3a3aa0d2 |
| group_e6a23a4066858ad915be3fdf | train | 6 | {"housing":6} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-2::ART-126 | sft_102e56720a7e4053a77b6e2c; sft_278d0f19d1b088117ae6741a; sft_30d168db9d95413874bd2bed; sft_9266f42cd61b833c4218f130; sft_d7aebc96a4e63eb038904461; sft_e026541e11dc5db74c8e7c2a |
| group_e71747c7263f02baaae1a931 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-479 | sft_2529c12cb7933d7105c245dd |
| group_e73e4ef6f2afe2a5b86e658f | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-5::SUBSEC-1::ART-474 | sft_cf26bed8126d23608b4de6e9 |
| group_e74cf7a402622cbd1b696e03 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-2::ART-531 | sft_166cec80051fba495e0fb2c8; sft_28b4031a21b370a8488ff763 |
| group_e77bca54854e465998669255 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-637 | sft_11950a1a0374d4530b1fa3d4; sft_73e4096075e58e3c965e1de4; sft_f8f8a92870e8d5cc1bccfcf4 |
| group_e7c775308983616483a707ca | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-562 | sft_e80b3ef7849574682faa3255 |
| group_e89d15bd8b1e98b138f93540 | train | 5 | {"housing":5} | DOC::LUAT_27_2023_QH15::CHAP-IX::SEC-2::ART-145 | sft_513ece23cf264720a043bdd9; sft_5f003a0f4e71d36f978abc7b; sft_94cbd012768669a3825e8cb9; sft_9c6debb60e116eeaac124a5e; sft_a29d6d92d81997382fe2f302 |
| group_e8f9e62c05fbfe0f2f1d76e8 | validation | 1 | {"education":1} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-I::ART-3 | sft_d81dac506555b5f4885f9fd3 |
| group_e9819f503b73a93d79720540 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-II::ART-11 | sft_2d0323fa8c5f62ed8bc5e78f |
| group_e999c8bce82629f207d0de41 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XII::ART-169 | sft_b9edb5720066820503544597; sft_c18d7ce5ca38007ae1237bb8; sft_e39db4140260462d8be5c9c5 |
| group_e9e2474c784d6ad4b15f3f7d | validation | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-15 | sft_561472ff369474439bd501a7 |
| group_e9e5fdce80c853d7a3629cab | train | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-107 | sft_1533a35e5d6c884068e234c0; sft_4a1030c37c12cc99a8cc4c57; sft_4c72a7f08c753f9a76a6a525; sft_c99887d201b19cf046a234f9; sft_ef707a603fd4f9bbc427da57 |
| group_e9e9ec600795680d7758ddd0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-463 | sft_25cbf75da7b61a059d5779a4 |
| group_ea0c79891ed22ce02b30bd88 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-59 | sft_44eee440c3c51f4c80867324; sft_d21beb4012a254f074897441 |
| group_eb79e5802821e8c730694fe0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-6::ART-498 | sft_21ea7b55f59abbd83f7c1c53 |
| group_ebde86ba8b549ceb60fd0a48 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-5::ART-365 | sft_5f48ebc6a4ef1a7c53d7e252 |
| group_ec1ddb2acdeb37ff351883e5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-5::ART-332 | sft_cfd2b6651459d8f6888b52bf |
| group_ec3200f488d5eedbc63a06cf | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-4::ART-39 | sft_2e9cb5bd594a731bb3acd836 |
| group_ec383ae7dc0a7040b044e703 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-VI::ART-94 | sft_9e415affe396fbaa175a436a |
| group_ec47d2354a345418aca6fb79 | train | 11 | {"labor":11} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-101 | sft_0381bea459edc61b0f501bab; sft_3481c95952b5d4f93fb13533; sft_3f650e58a32cb8d11c115396; sft_445ebb84283569c2d1821447; sft_695b316c68e09d5bb09cb127; sft_6feebfa917e82c74ead238b3; sft_718bd8f0ed76e47591eca026; sft_bd6d9f245c4540d0ff89e844; sft_e9bd01a60f50567d9242c735; sft_ee1202662db2a1c665a58104; sft_f7f7dc16cd97c7d21f6f693b |
| group_ec4afea8faf042c3ce86cb66 | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-III::ART-10 | sft_378e89d65631cf2082959e5e; sft_a7a307aa6551d242757a8f80; sft_e733f8c106e39464512e47c0 |
| group_ec82090f38639581a4b804b1 | train | 4 | {"labor":4} | DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-69 | sft_118e364c74aec152de4d678b; sft_41dce2d34a747c25e06c1cc0; sft_69331f771f5c0ca2e70d2e2e; sft_83d89103b9cce532d1362e2f |
| group_ec8543816be3d4de26ad01cc | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-2::ART-111 | sft_3ee341ec83fe36f2163b8402; sft_9068a1943b248a3302f1b150 |
| group_ecac7d4fff3f95b94201414b | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-2::ART-68 | sft_26b5e8388ebf1e86931f8ecf; sft_484f702b7ac8b27d58df69ea; sft_99ea2e9da4d26e4a1bcb5731 |
| group_ecde35aa8befa5a014e124de | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-3::ART-172 | sft_208ca06c4a662cfcf56aa5eb |
| group_ed0631dcb5a68a6a024b32fd | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-2::ART-64 | sft_3319c22b7b8eeabb7507cd2a; sft_4c9669508567e548051b623f |
| group_ed21121a3084fedd92b85eab | train | 1 | {"labor":1} | DOC::ND_38_2022_ND_CP::ART-2 | sft_3a2462d2ccf5c0b28362b9b6 |
| group_ed23736fe99c2e8aeac2befd | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-129 | sft_0beda9b2f910ade061f423bb; sft_7ff82afd1fc622058c6b208f |
| group_ed757e3389f238835396385e | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-177 | sft_078014b299b3a0bee5797389; sft_8748e81a2c2f8427fa0df5ae |
| group_edcd3d854aee0a0176165afe | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-4::ART-465 | sft_ba8a2f3bbc6decb829bd64e1; sft_cff8f82338581c3d49118fac |
| group_edef307bfd893d639e4e522d | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-1::ART-179 | sft_96c43686a2a8dafc4bfac4d2; sft_bc2c1b18e09e4c651469c932; sft_cb15191f5eb06fe3442c97c0 |
| group_ee01696fb57e085e1dedc434 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-638 | sft_0be29045c80edef466ff25aa; sft_a87d41f00296adabc9640192 |
| group_ee64a5e27ff73a1edee6c63f | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-109 | sft_088537817685baad436e1bdc; sft_6d45dcaf267fcc2bcaeb9b79; sft_ad3de985afb85b8d66ab149e |
| group_ee904f496b555c6278bdfad5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-10::SUBSEC-1::ART-526 | sft_a99c62b9c86c87316d67e5f4 |
| group_eeb75fff7517f2d3a7c9df90 | train | 5 | {"education":5} | DOC::LUAT_43_2019_QH14::CHAP-VII::ART-99 | sft_5e168212328dcdcab88be0da; sft_6a40881882b7f28901465a75; sft_7c134cf94db30d0d985c568d; sft_bed8370b90f670794871cc99; sft_e70ccdd865014aa27f55ad41 |
| group_ef398f94ead56461432a6cc8 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-3::ART-171 | sft_05337f586eae2c90047ec8d3; sft_202149ea26a8d926067921fe; sft_faf2142a7c451863ca9838b7 |
| group_effbd53da3998fbca1c0ccce | validation | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VII::SEC-1::ART-108 | sft_07000d72c19d4db85211442d; sft_5f008f90708e1268b2aefe10 |
| group_f096bce3274d166691bc9c9f | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-6 | sft_5769338ced71b99d7750bf3b; sft_9a5d489275a1466a2c95d2cb |
| group_f0b18770da063dc14db4d31d | validation | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-55 | sft_123e29ad084584f3e0e39b48 |
| group_f14643e1dd8e5e7faf2fdcb9 | validation | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-387 | sft_780bcc0ca9f50481c74447af; sft_ce4d9284321cf23de624bd06; sft_d99edfd944b0bfdb269d9a9a |
| group_f154faefb643e8020059115c | validation | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-40 | sft_ab0fef812fe84f17b8a1b1e1; sft_b5217d412e78cefad7a1679d; sft_c40240a70b07256110c867f3 |
| group_f16edc1f9a67607ed91b4cbd | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-324 | sft_68ea42999eb7e80b63615a45 |
| group_f176165b5deaa9ae0625623b | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XIV::SEC-3::ART-273 | sft_838c64eee2c1a5cce0d055fe; sft_dde0aaf513feeaa717608269 |
| group_f1aa3ecce7699f9ff0fe573c | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-388 | sft_237b99ef46d4e5d59f3c53a4 |
| group_f1bc85a243fd18dcc39bcb7e | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ năm::CHAP-XXVI::ART-674 | sft_11695121d4b7a2f40b205e80; sft_df09b1d1ccdb269c777daf6b |
| group_f1c8c20aaf5eaffc342008f5 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-192 | sft_1293a7f475f7a846766f3bd7; sft_2b624971ce7a23278fee14c8 |
| group_f1d45b6e5983aec959c57cd7 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-304 | sft_2d8fcad633480593dff17a28; sft_f37065f32b025e4b5b99f549 |
| group_f1d7fff1f3ca3d2e7e4d9a94 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-79 | sft_542ef7114ae19ef21e9f5c27; sft_7594966e54f62615e9044dfe; sft_88cb4c091c059fbb9497c788 |
| group_f1e8678cb5fdb00b7bea5547 | train | 1 | {"education":1} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-III::ART-7 | sft_3af3f17488f52c8392ae32bc |
| group_f234b27e66f393f7654e6959 | train | 4 | {"housing":4} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-9 | sft_088e13c43e0baf65073d45a7; sft_18cf5bbfdff53dff3722ae34; sft_a1a319a2647bea049a387264; sft_e03f785066b2de3e6cc754f8 |
| group_f29e21c1ffa63eeccf6bfe79 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-171 | sft_45848253d6d440c49cf1a63e; sft_6a5e51124c8023a2f84748c4; sft_a372da1eefa8c4413c7911a2 |
| group_f2bdf983e930524d68af0674 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-60 | sft_914319e094b7c4085fd9d2a3; sft_d1121d21b81779229b579275 |
| group_f30acd157fb8189ada7da238 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-429 | sft_1559fbf58c27fb025e27b0ee |
| group_f30e8310806c0ebb975d0a30 | train | 4 | {"housing":4} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-5::ART-73 | sft_1cf079bcb6505bb0a3eda82b; sft_453492176eb69e583da18011; sft_b11370ed98f5cf36ab5c96a7; sft_f538862df11e9530a2c9e710 |
| group_f31fb804b77d22bcc4d08ed5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-4::ART-352 | sft_2ab5ee0c83135e117d04589c |
| group_f343c9fbaef9d8f04f73c0f3 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VII::ART-116 | sft_4490c096569a21278d8c4957 |
| group_f39b3813cf01f53328bc6caa | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-3::ART-128 | sft_a52cc6582d8a1cc78fd238a5; sft_cf929f1c420414db8e765c80 |
| group_f3aa0f96105baaa9d4f7b49f | train | 6 | {"housing":6} | DOC::LUAT_27_2023_QH15::CHAP-IV::SEC-3::ART-43 | sft_5c2a5c349c64c9a2ac1edbb2; sft_6f3083e19439f61992b06589; sft_7e4e9656ba4509a108ef53cb; sft_839a7774a2204107c8f209cc; sft_9608d3ad6eb04470f4fc7792; sft_aea83cfd22a0e1560b09cc5a |
| group_f3ef1291ff9da08c5402183f | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-1::ART-62 | sft_1e064e82105173113acf303b; sft_27f1a193817adf58a04ded03 |
| group_f4247dadf75af62a6c83b64f | train | 2 | {"education":2} | DOC::TT_10_2016_TT_BGDDT::ANNEX-10::CHAP-VI::ART-23 | sft_19d64d6cafdb60d84d927350; sft_2c43b10f380cf9fc4251bbfc |
| group_f4545792a225a6924d95d067 | train | 2 | {"housing":2} | DOC::LUAT_27_2023_QH15::CHAP-V::SEC-4::ART-72 | sft_015c797dbba5f43c192059c9; sft_65ec9196438a2f382fb382ef |
| group_f46b1251ad337b4ae279ed6b | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-XI::ART-190 | sft_ee3f41941d47076c775eb2da |
| group_f478ddcd3faec10dabb5cbb5 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-3::ART-426 | sft_5459bad4b5654d84816afdcd |
| group_f4af608d7e4449cd40b53bc2 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-1::ART-397 | sft_e8c91345410f15e42e67c375 |
| group_f4eb304e8c298427fb88bffa | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-448 | sft_b282c6f2940217b9c756aef6 |
| group_f50195b65eeb4e5299e213c6 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-I::ART-5 | sft_5609506c7e117824f0c32a1e |
| group_f53cc1e407ba85c4d2a536b0 | validation | 1 | {"labor":1} | DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-47 | sft_2daeb4cb8a4afd3e2184b54b |
| group_f54c0d153d74b6b153e2d3f9 | train | 15 | {"education":15} | DOC::ND_81_2021_ND_CP::CHAP-II::ART-11; DOC::ND_81_2021_ND_CP::CHAP-II::ART-8 | sft_0d3c1ac16bebb7bb294d6b46; sft_0faab9f338583d3e6f45b6ee; sft_1099dffa47cce5c9a67dd7f4; sft_1aaab6b5f2b23c96ee88277e; sft_1d043ff7f23d2aa9497d77c1; sft_364451a9b6d9f8fa9e3871a1; sft_47305c53ba4f80f490a40a03; sft_4a920f89e80d795109d59d15; sft_54e3dd7da83677b21ce67d42; sft_b8897ec408d8f26948b03ae9; sft_bdc7391c4d5d8a2a3e92e993; sft_d452dfe20e3050881f6b44dd; sft_e2b7139495e29dc414efa9b7; sft_f3da25684f996887a641db29; sft_f9314affa8bab079409adb89 |
| group_f5a31c6601c622ddce4fc490 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-126 | sft_72a7b7a55efaafb78274d10b; sft_b296bdf5470cac92b43f283d |
| group_f5b36be9780ac3a5743f1e46 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VIII::ART-72 | sft_8898c932943683912ba2dc40 |
| group_f5fc38fed9c3b596255082a4 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-8::ART-506 | sft_1aad6a854e53017d1ebddabd; sft_958dfeb2e2076c6e3308a136 |
| group_f66df028fe0da6542edaaa86 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XX::SEC-1::ART-584 | sft_13b153622269239effe10920; sft_77650e99e0893c2bdad990da |
| group_f68c74b61df7aeae43e37cf4 | validation | 5 | {"labor":5} | DOC::ND_12_2022_ND_CP::CHAP-II::ART-7 | sft_451d0b256ecb2d5bea75b07b; sft_67a4a058c10786a94b8fb075; sft_7b808814e118e517f192be48; sft_ee7e9e7f11fbddaab810b2c7; sft_fc8694ff55bd503b7545d15b |
| group_f6954416a96396d23abcb98e | train | 7 | {"labor":7} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-1::ART-93 | sft_1e787608765e42c43ea3ac11; sft_3b4e5e7337da2601c5ab91c9; sft_42c8f6d8da25cc7043643fa0; sft_9c78e3fa2bfd4f2f5e7a9172; sft_abeea95584546fbf99122cce; sft_dd9533f3da542ce32b880f4f; sft_ea7be9a1040ea65d4fbb543a |
| group_f6b57433a40622b740582f89 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-169 | sft_21684a5676910de103f06fca |
| group_f6c1ef0846670157428b0cf2 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-4::ART-107 | sft_cbcf5bfdc134d8562878e7a9 |
| group_f6cb0cf7b36ad1d9b98bf9a6 | train | 3 | {"housing":3} | DOC::LUAT_27_2023_QH15::CHAP-VI::SEC-1::ART-77 | sft_4250b79022369de3634a47e6; sft_b1de04e11622f99d7a0996ad; sft_de122a55339465e0b9dcd0a8 |
| group_f6f473037ca2df9cc6715946 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIII::ART-170 | sft_2fe5e738263b4b5319ebd4f7; sft_55d886677620f07aeb600a0e; sft_621a213be8198f0f86c71716 |
| group_f7282c853786816da81828b8 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-420 | sft_311130046cac77267d4182ca; sft_c948c4cfdccf8f7cdaf22617 |
| group_f72e79a3f175cf1ff32d9991 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-I::ART-4 | sft_033615d29002b3fa0f4ca847; sft_adb8e9b01ae63e97b9f5b7db |
| group_f798eb724e91305f9f15e501 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXIV::ART-662 | sft_347384171a28b3a0da2d0f14 |
| group_f7e348dca52b61b61b6f9271 | validation | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-25 | sft_aa4f8a9901689ab5cdb8ebf2; sft_ce40ff0c062057833649af2c |
| group_f7e48c37d5908801e1696b15 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-6::ART-383 | sft_d72a02a53f47b33d60dd573b |
| group_f84e5204e275ce6e65ab6252 | train | 3 | {"education":3} | DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-II::ART-8 | sft_6cb140bf73ac6cdb59c22c5d; sft_6d3e16c7598c1a74597d9e66; sft_aff8fabd8c69933ec2d46bf2 |
| group_f85bd8aace46846677cff8a6 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-188 | sft_ef87c07c764b7231cef024e5 |
| group_f8a2ab39ea044d3ccd7d5904 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-VI::SEC-2::ART-55 | sft_d8b777cde3dba2df12de42ad |
| group_f8c7775b03dde59d98c4d494 | train | 1 | {"labor":1} | DOC::ND_145_2020_ND_CP::CHAP-IV::SEC-2::ART-19 | sft_908ca29fb722c220ff3d854a |
| group_f911b78df17eb581e4be5efa | train | 7 | {"housing":7} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-3::ART-172 | sft_0e3ba83015ee2f58b8262273; sft_38ce43a4d9d22bba167a53bd; sft_546ddfefcf225eac9b981155; sft_83d8988128b1989e70b15987; sft_8f75e97895e8393355cc305e; sft_c60295a94867396621644807; sft_cb6016d22d9ff53d432c4bf2 |
| group_f942c0f3847e556be3e3c388 | train | 1 | {"education":1} | DOC::LUAT_43_2019_QH14::CHAP-I::ART-13 | sft_285c45192712571aa90a83cb |
| group_fa7150e809092cc94b0aaaad | train | 4 | {"labor":4} | DOC::BLLD_45_2019_QH14::CHAP-IV::ART-61 | sft_3239338e06aa9cf4886bff0a; sft_ab0beacf6c48a3b5186330df; sft_de53b68362be51020363dd11; sft_e00d067627f02eba5bff829d |
| group_faa067ef419c405ada491f86 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-7::SUBSEC-2::ART-418 | sft_83684c6b63a6434bfa156af8; sft_ff5280dcf0197aa3ce4f8e9a |
| group_fadff567681b44527f1c16bb | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XV::ART-212 | sft_21bf42bffd7a736c6b864806; sft_2700b18c6bf6bf83aad7ad2e; sft_d78e9e0fe47f31229d25c93c |
| group_fb00d10ffa74d48bb263175d | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-4::ART-49 | sft_6cfee4f865f2a74785149fc2; sft_81823c610b8de3305a4bb5b3 |
| group_fb19965d8bb19e7da78e75ab | train | 2 | {"education":2} | DOC::LUAT_43_2019_QH14::CHAP-IV::SEC-1::ART-66 | sft_2cb92dd6f28c677851c9f83d; sft_5cf93cad45157481b89d655c |
| group_fb737b68d6cb1c28c816ac13 | validation | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-3::ART-327 | sft_6d8527120485e8216688e852 |
| group_fb9d0b0d299e68fc790d7910 | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-XI::SEC-2::ART-99 | sft_27c480c0389beed209be6670; sft_e2935480a0d6fc3621014c99 |
| group_fbc728f9a46206506abea32e | train | 2 | {"labor":2} | DOC::ND_145_2020_ND_CP::CHAP-VII::ART-61 | sft_1e5aa5100d4e576f2d954a4d; sft_6197d06117900b71be56efc9 |
| group_fbc790da7187e54bb0281a70 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-III::SEC-3::ART-38 | sft_b03ef51f0374c6e0c288619a |
| group_fc0a356b4df8081e6ccd29f7 | validation | 5 | {"labor":5} | DOC::BLLD_45_2019_QH14::CHAP-I::ART-3 | sft_076014acd07b747c42921e17; sft_129cadef9d81dc99ffcec7ab; sft_91e51116922d1499476587df; sft_aa22b80ecf005989b2f6c9df; sft_df06be1c88dc0abd2a349cef |
| group_fc5528c7e83e4d99ace0b23e | validation | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VIII::SEC-1::ART-127 | sft_5c9ff0097b8bd6a186bb8bbc |
| group_fc734b33690ffd429817f6e9 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-III::SEC-1::ART-22 | sft_9bd91797cd1896205f9f19e8 |
| group_fcf1925f7b8124195e8425f7 | train | 1 | {"labor":1} | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-94 | sft_dd0fd2da278760951d871fba |
| group_fd37c9fec4685e8f543c73e5 | train | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-IX::ART-142 | sft_cdf0777171b1a66a6fe46506; sft_fa4111130884f070ccf9339a |
| group_fd3925080d4fe2dc7981d194 | train | 3 | {"labor":3} | DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-5::ART-201 | sft_42947128f838e97a9a40105e; sft_b2da9ee2bbe039dbb14aebb2; sft_ca4587c40408fac709fecda1 |
| group_fd89cdfc61b11778e7b02de2 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-X::SEC-2::ART-165 | sft_2c35a843dd8ed25347a57904 |
| group_fdc3cd620e1d26936db7fe50 | train | 2 | {"labor":2} | DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-4::ART-160 | sft_2d84e82b6b2d110fdc190e3a; sft_62af6a51709f86f282fd0496 |
| group_fe3f80c05738727929101bf7 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ hai::CHAP-XI::SEC-2::ART-164 | sft_ed90cadd232383ce32537983 |
| group_fecf6c3fadc4dfa70a669f89 | train | 1 | {"housing":1} | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-1::ART-8 | sft_c8d381758eba5f10000e69c9 |
| group_fedffad0b6a40a67c4305b09 | train | 3 | {"education":3} | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-45 | sft_093c2b67cea9395573112c32; sft_7aa7b6c184fb37792e4cadbd; sft_e95ac8945343adc092071eeb |
| group_ff07310bab94d54e97cd5fe0 | train | 1 | {"housing":1} | DOC::BLDS_91_2015_QH13::PART-thứ tư::CHAP-XXII::ART-648 | sft_ca07638cf153a545685749b1 |
| group_ff26317078464be063e8db1a | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-289 | sft_1dd196b2a264127b8f6a2d8c; sft_9c995594204fedf8922b4058; sft_ecb64e30f36512e784f00366 |
| group_ffdb77baa4c20771c30af368 | validation | 2 | {"housing":2} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-310 | sft_114d8b55b5d3693f818fc3eb; sft_d250ba811fc26e6a4249df07 |
| group_ffee1964a8f341a9e165a468 | train | 3 | {"housing":3} | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-349 | sft_5d6989f796fecd00ebbf16f6; sft_89e192b6521df787ba496953; sft_ea0528f77a9daca0c88aebed |
