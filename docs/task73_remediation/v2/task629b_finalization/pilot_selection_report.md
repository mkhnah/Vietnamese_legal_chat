# Pilot selection — kết quả

Đã ghi đủ30 quyết định theo stable original ID từ yêu cầu người nghiên cứu; số thứ tự chỉ dùng đối chiếu packet. Không loại thêm ngoài06/10. Bảo toàn A/B, mọi original/revision kể cả hai mẫu loại.

```json
{
  "original_inventory": 30,
  "keep_original": 17,
  "select_revision_unconditional": 10,
  "conditional_selection": 1,
  "excluded": 2,
  "total_selected_including_conditional": 28,
  "selected_without_outstanding_selection_condition": 27,
  "selected_original_versions": 17,
  "selected_revision_versions_including_conditional": 11,
  "human_content_approved_verified": 0,
  "authenticated_approvals": 0,
  "new_revision_proposals_not_selected": 1,
  "distinct_selected_sources": 11
}
```

Selected set chứa payload nguồn nguyên vẹn, digest toàn record, Q/A/type đã resolve, lineage/historical exposure/source-component split và risk proposals. Không có original+revision cùng chọn. Mẫu12 vẫn dùng B revision có điều kiện; proposal mới trong conditional queue chỉ để người nghiên cứu quyết định.

## Distribution trước / sau

| Type | Original30 | Selected28 | Không còn điều kiện chọn27 |
| --- | --- | --- | --- |
| ARTICLE_FULL | 11 | 11 | 11 |
| CLAUSE_SPECIFIC | 4 | 5 | 5 |
| POINT_SPECIFIC | 2 | 2 | 2 |
| MULTI_CLAUSE | 1 | 1 | 1 |
| CONDITIONS | 4 | 5 | 5 |
| EXCEPTIONS | 1 | 0 | 0 |
| RIGHTS_AND_OBLIGATIONS | 4 | 1 | 1 |
| CLARIFICATION | 3 | 3 | 2 |
| PRACTICAL_APPLICATION | 0 | 0 | 0 |

Original domains: {"labor": 11, "education": 7, "housing": 12}. Original documents: {"45/2019/QH14": 6, "43/2019/QH14": 4, "91/2015/QH13": 6, "145/2020/NĐ-CP": 5, "81/2021/NĐ-CP": 3, "27/2023/QH15": 6}. Original A risks: {"HIGH": 27, "LOW": 3}.
Selected domains: {"labor": 10, "education": 7, "housing": 11}. Documents: {"45/2019/QH14": 6, "43/2019/QH14": 4, "91/2015/QH13": 5, "145/2020/NĐ-CP": 4, "81/2021/NĐ-CP": 3, "27/2023/QH15": 6}. Proposed risks: {"HIGH": 27, "LOW": 1}.

## Kiểm tra chất lượng và redundancy

0 normalized exact QA pairs; 0 exact-question pairs; 1 exact-answer pairs, 0 near-question candidates / 378 unordered pairs. Raw distinct answers: 27. Near dùng word3 Jaccard>=0.8 hoặc shorter containment>=0.9, NFC/casefold/whitespace collapse, giữ citation. Danh sách cặp và score trong quality JSON, REVIEW_REQUIRED; không tự suy semantic duplicate hoặc xóa thêm. Bỏ06/10 là quyết định lựa chọn, không phán nội dung sai. Các câu BLDS346/ND74 ngắn cần giữ điều kiện có thể dùng chung answer hợp lý; người nghiên cứu quyết định usefulness.

Đã đối chiếu digest/spans/hash/evidence IDs, nguồn/citation, payload Q/A/type và lineage theo artifact A/B được pin. Scoped review16chiều6.29B giữ tại frozen JSONL; actor/polarity/quantities/units/AND-OR/conditions/parent context giữ vì selected payload không sửa nội dung. Paraphrase source spans chỉ traceability, không chứng minh entailment tự do; không tự nâng semantic SUPPORTED. Mẫu12 source-first kiểm riêng khoảng trống nhóm/loại hình/vùng/sự kiện/công bố/thiệt hại/UBND/HĐND/thời hạn.

Nguồn dùng không mở rộng, protection414⊆423⊆437 nguyên vẹn, dependency IDs rỗng trong declared scope. Giữ historical train/validation exposure, không assigned splits. Semantic leakage UNVERIFIED; external Adapter/current-law validity chưa kiểm. Nếu cần nội dung ngoài source scope thì REVIEW_REQUIRED/DEFER theo quyết định thật, không bù nguồn/số lượng.

27 mẫu không có điều kiện lựa chọn chưa phải27 approved items. Human content review NOT_VERIFIED_BY_THIS_REQUEST; authenticated approval NOT_PROVIDED; expert/benchmark PENDING; Gold NO; export BLOCKED. Không training serialization/training files/index/Adapter changes. Xem verification/test log cho actual executions và hash integrity.
