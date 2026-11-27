# 6.29B — Chờ người nghiên cứu quyết định

AI đã review 30/30 cặp theo snapshot; chưa có phê duyệt.

1. Đọc [packet theo 11 nguồn](human_review_packet_compact.md): nguồn nguyên văn một lần mỗi nhóm, từng câu hỏi/đáp án gốc, nhận xét và đề xuất sửa.
2. So sánh [12 đề xuất trước/sau](question_answer_before_after.md), đọc claim spans khi có diễn giải.
3. Ghi quyết định thật vào [checklist](human_review_checklist.csv). AI decision tách riêng bốn ô human đang trống; không coi AI ACCEPT là duyệt. Nếu giữ revision thì chọn thay original, không cộng cả hai.
4. Xem [báo cáo](pilot_content_review_report.md), [verification](verification.json), [test log](test_results.txt).

Data/lineage ở `data_pipeline/data/v2/sft/task629b/`. Manifest pin preexisting snapshot, source artifacts và các outputs; verification không tự hash chính nó. Không trainer input, không train/validation export.

Reproduce read-only: `python3 -B docs/task73_remediation/v2/task629b/build_review_packet.py --reproduce`
Tests: `python3 -B -m unittest discover -s docs/task73_remediation/v2/task629b -p test_review_packet.py -v`

Gate vẫn BLOCKED. HUMAN/EXPERT/INDEPENDENT BENCHMARK PENDING. Dừng tại6.29B, chưa6.30/Colab/fine-tuning.
