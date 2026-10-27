# Kiểm tra dữ liệu SFT — Task 5.3, 26/10/2026

Đã tái sinh từ corpus phục hồi nguồn chính thức; validator đọc lại kiểm tra đủ 2.500/2.500 mẫu. Đây là đối chiếu kỹ thuật, chưa phải duyệt chuyên gia hoặc nhiệm vụ kiểm duyệt ngữ nghĩa 5.4.

SHA-256 dataset: `7cb21b7738873a95b0235c2e10d980f29f24a2bc704057ddbf384b92cec2e68b`.

Các kiểm tra gồm: nguồn artifact/raw và đoạn nguồn đúng thứ tự; ID, Điều/Khoản/Điểm; quote và parent context; template ba phần; chống câu trả lời hoặc metadata bị thay; khử trùng exact/Jaccard. Biểu mẫu NĐ145 và Điều sửa đổi lồng nhau bị loại. Tất cả mẫu giữ legal_validity=not_independently_verified, temporal_scope=document_snapshot và current_law_eligible=false.

Mẫu đại diện dưới đây được chọn xác định bằng dòng đầu tiên của mỗi nhóm domain/instruction_type, để đọc và đối chiếu tiếp; không gán nhãn chuyên gia cho bảng này.

| Dòng JSONL | sample_id | Nhóm | Căn cứ |
|---:|---|---|---|
| 3 | sft_10d7a632eaac82fef49bf911 | education/conditions | 43/2019/QH14, Điều 28, khoản 2, điểm None |
| 6 | sft_3a6eba658019d5dfe7e1d60b | education/direct | 43/2019/QH14, Điều 52, khoản 1, điểm e |
| 79 | sft_aca831e886e5f6dc1c02670a | education/exceptions | 08/2021/TT-BGDĐT, Điều 20, khoản 1, điểm None |
| 102 | sft_19a2dff6ff6fe9050fc2fc2a | education/practical_checklist | 43/2019/QH14, Điều 8, khoản 3, điểm None |
| 29 | sft_ed21d5d0426bc49be534d5d6 | education/responsibilities | 43/2019/QH14, Điều 59, khoản None, điểm None |
| 24 | sft_ce1b52e953f40cc3b63ad631 | education/rights | 10/2016/TT-BGDĐT, Điều 5, khoản 3, điểm f |
| 8 | sft_73e4096075e58e3c965e1de4 | housing/conditions | 91/2015/QH13, Điều 637, khoản 2, điểm None |
| 7 | sft_23403d86f01261bb1ca55a4d | housing/direct | 27/2023/QH15, Điều 163, khoản 9, điểm None |
| 9 | sft_5ac5a87e2e9ad5097248327a | housing/exceptions | 27/2023/QH15, Điều 164, khoản 1, điểm None |
| 17 | sft_171475f4396c271c745bda14 | housing/practical_checklist | 27/2023/QH15, Điều 69, khoản 6, điểm None |
| 11 | sft_ecb64e30f36512e784f00366 | housing/responsibilities | 91/2015/QH13, Điều 289, khoản 2, điểm None |
| 1 | sft_db8e79d610f120bc14b8f3c3 | housing/rights | 91/2015/QH13, Điều 185, khoản None, điểm None |
| 18 | sft_34d2649ec211d429b36f1ec8 | labor/conditions | 145/2020/NĐ-CP, Điều 109, khoản 4, điểm None |
| 2 | sft_84ec1c9bad7ac342886228cd | labor/direct | 12/2022/NĐ-CP, Điều 3, khoản 2, điểm b |
| 47 | sft_b08645d28424194a08cc8da2 | labor/exceptions | 45/2019/QH14, Điều 70, khoản 2, điểm None |
| 40 | sft_ee7e9e7f11fbddaab810b2c7 | labor/practical_checklist | 12/2022/NĐ-CP, Điều 7, khoản 5, điểm d |
| 33 | sft_17b7608fa17ecf49f5837dea | labor/responsibilities | 145/2020/NĐ-CP, Điều 81, khoản 1, điểm c |
| 37 | sft_967872c438659840f78241cb | labor/rights | 145/2020/NĐ-CP, Điều 5, khoản 3, điểm None |

Toàn Điều luôn nằm trong input; output trích quy định và phân biệt gợi ý thực hành với nghĩa vụ luật. Độ đúng pháp lý, hợp nhất/chuyển tiếp, rò rỉ train/test và nhận định cho vụ việc cá nhân chưa được chứng nhận. Số mẫu theo văn bản/loại và lý do loại được tái sinh trong [báo cáo SFT](sft_dataset_report.md).
