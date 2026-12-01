# Independent benchmark protection — thực hiện trước SFT expansion

24 development questions đã dùng chọn retrieval/prompt và nay đã xem144 generation outputs; không phải independent final test. Không reuse24 references hoặc144 outputs/corrections/paraphrases thành training data. Exposure không biến mất khi đổi IDs hoặc filename.

## Known exposure inventory mới

[Protected exposure inventory](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/protected_exposure_inventory.json) giữ:

- 24 frozen question IDs và144 request IDs.
- 21 unique annotated target sources thuộc4 document families.
- 137 sources thực cấp model trong contexts, thuộc13 families.
- Holdout437 sources, giữ414⊂423⊂437.

70 candidates có0 direct/dependency overlap với21 target sources, nhưng7 overlap137 actual input sources;41 overlap target families,70 overlap input families. Input/exposure, source-family sharing, supervised-training contamination và pretrained-model exposure là các khái niệm khác nhau. Không suy “unseen” chỉ từ0 exact question/source matches.

Inventory này là **known lower bound**, không complete protected dependency closure. Primary annotations còn bỏ sót alternative Article19 support cho NĐ81; không dùng một canonical span list như proof semantics/exposure đầy đủ. Alias, parent, amendment, derivative, cross-reference và answerable dependency closure cần actual review. Conservative closure có thể loại nhiều nguồn; báo feasibility thay vì hạ policy âm thầm. Toàn bộ protected evidence vẫn ở retrieval corpus; không xóa corpus để tạo independence hình thức.

## Release sequence bắt buộc

1. Freeze sampling frame: admitted usable snapshot sources, source-family/component IDs, student-life relevance, known exposure, review capacity và fixed seed. Không chọn test vì E9/Hybrid thắng hoặc vì lỗi đã quan sát.
2. Giữ protocol Task633 target180 questions, feasibility150–200, ba domains khoảng60/nhóm, ≥8 families và ≤20%/family nếu nguồn cho phép. Citation-free target≥75%; include direct lookup, multi-clause/document, conditions/exceptions, numeric/time, application, clarification, unanswerable. Difficulty phải prelabel theo evidence/dependency/ambiguity, không dựa system rank. Đây là kế hoạch, chưa tạo candidates/final Gold.
3. Review/adjudicate benchmark question, reference, evidence sufficiency **kể cả alternative support**, actors/conditions/exceptions/numbers/answerability. Reviewer độc lập thứ hai cho high-risk/disagreements/random subset; nếu single reviewer phải ghi limitation. Current-law verification tách riêng snapshot correctness.
4. Lock questions/references/accepted payload digests, protected source/dependency/alias closure và actual authority/receipts trước SFT sampling. Không chỉ lock exact text; chặn paraphrases, semantic near duplicates, derivations và các contexts chứa protected components khỏi SFT train/val.
5. So exact-normalized/near lexical/semantic/source-component/family exposure với SFTv1,70 candidates, generator inputs, development và actual model-input inventory. Unresolved provenance => DEFER. Ghi rejections/replacements và audit trail; không gọi candidate lexical screen là semantic independence.
6. Freeze train/validation component split và generation recipe/token budgets. Khóa adapter/checkpoint/prompt/retrieval/parser trên validation/development trước mở final test; chạy final test một lần theo predeclared analysis. Nếu điều chỉnh theo final-test errors, cần final test mới cho đánh giá sau.

## Scope và feasibility

Family sharing không tự làm mọi đánh giá vô dụng, nhưng không được gọi là document-family-unseen nếu đã exposed. Nếu chỉ có same-corpus unseen questions, phải report source-seen/source-unseen/known-exposed strata và giới hạn claim. Muốn **family-unseen** test trong bối cảnh đã thấy13 families thì phải audit có đủ untouched families hay không; nếu thiếu cần scope reduction hoặc separately admitted new sources, không tự thêm corpus ở task này.

Development components đã dùng selection tiếp tục protected theo protocol cũ; trước release phải review closure và quyết định exposure strata có authority, không tự cho phép training bởi vì exact source overlap0. Known137 input sources cần được đánh dấu và đối chiếu protected closure; nếu conservatively protect cả13 families,70 candidates hiện tại đều không là clean unexposed pool. Chưa có quyết định release nào ở đây.

Hash consistency ghi đúng bytes, không xác thực identity của người review hoặc cấp Gold/training authority. Independent pinned release, strict baseline migration hợp lệ và semantic Gold validation còn thiếu. **Independent benchmark readiness BLOCKED; chưa có reviewed/frozen independent Gold hoặc final-test scores.**
