# NĐ81 Điều15 khoản2 — read-only context diagnosis

Giữ nguyên frozen requests và kết quả Task633: G1/E1=21/21, G2/E3=21/21, G3/E7=20/21, G4/E9=20/21, G5=21/21 complete annotated evidence trên21ANSWERABLE. Không có actual generation score. Câu `DEV631-92ef92886e6d4647ce5c3288` hỏi khoản liệt kê sinh viên khuyết tật, canonical span192:249 tại Điều15 NĐ81 snapshot.

**Retrieval tìm đúng evidence ở rank1 ở cả bốn nhánh**, raw chunk span chứa required evidence. Source/span hashes không đổi. Vấn đề quan sát được nằm ở restoration/rendering/budgeting, không phải missing rank1 retrieval.

| Input/context | G1/G2 Fixed | G3/G4 Structure |
|---|---|---|
|Rank đầu chứa required evidence|1|1|
|Raw bundle rendered Qwen tokens|717|678|
|Restored bundle rendered tokens|2031|2067|
|Restoration delta gồm headers/boundaries|1314|1389|
|Restored disjoint spans|11|12|
|Sum synthetic header literal tokens|1385|1512|
|Header + token-boundary delta đo thực|1382|1511|
|Budget2048 decision|INCLUDED|SKIPPED_WHOLE_BUNDLE_OVER_BUDGET|

Literal header totals không giả là additive với body tokens. Restoration tạo nhiều canonical intervals rời; mỗi interval được in lại long source heading và label/offset, gây overhead lớn. Structure bundle đầu vượt19 tokens dù raw evidence đã có. Canonical compact chỉ merge overlap/adjacent, không tự lấp khoảng trắng giữa disjoint clause spans. Các target-source ranks khác và full spans/events nằm trong [diagnosis JSON](nd81_context_diagnosis.json); [header profile](nd81_header_profile.json) đo riêng literal và boundary delta.

Greedy inclusion theo frozen retrieval order; rendering sau compact theo source ID/hash và offsets. Vì vậy selected-rank order khác rendered source order; không sửa thứ tự để cứu E9. Những bundle sau có thể merge spans và giảm tổng repeated headers, nên standalone bundle-size không luôn bằng marginal context cost. JSON lưu final context order, included ranks, each target candidate, parent/restoration events và actual frozen overflow decision; không suy failure của từng answer từ overflow.

Chỉ **đề xuất ablation version mới**: coalesce canonical gaps chỉ chứa whitespace nếu source/hash bounds chứng minh được; render shared source header một lần; so minimal dependency-closed restoration với frozen policy và alternate budgets; đánh giá đủ semantics trước comparison. Chưa chạy ablation, chưa sửa144 primary inputs. Không ép structure/hybrid thắng. Thiếu evidence trong G3/G4 không phải bằng chứng Qwen hallucination hoặc cần SFT; chờ raw/actual reviewed outputs và oracle comparison.
