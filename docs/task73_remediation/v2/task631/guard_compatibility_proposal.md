# Đề xuất tương thích guard — chưa áp dụng

Guard gốc bảo vệ `docs/` nhưng chỉ miễn namespace v2 đã có. Vì vậy 16 file `docs/research_alignment/` do Task 6.30C tạo gây `unmanifested_protected_path`. Không có hash file lịch sử bị thay đổi.

Đã thực hiện: `extension_registration.json` version `task631-exact-extension-1`, pin đúng 16 path/hash, hash guard và baseline manifest; digest riêng trong `extension_registration.sha256`. `guard.py` gọi nguyên guard gốc, báo cả strict status lẫn phân loại extension độc lập. Không wildcard, không cập nhật baseline, không thay kết quả CLI gốc. Regression fixtures chứng minh sửa file cũ, thêm file không đăng ký, sửa extension, wildcard và digest sai vẫn bị phát hiện. Digest bên cạnh là binding kiểm tra tính nhất quán, không phải chữ ký hay authenticated approval.

Đề xuất cần researcher duyệt ở task tiếp theo: thêm một entry point guard versioned, dùng registration đã được researcher xác nhận/pin; chỉ phân loại đúng `unmanifested_protected_path` của các file có hash khớp là authorized extension. Mọi violation khác giữ nguyên và fail closed. Giữ nguyên CLI v1 để tương thích lịch sử. Việc chuyển các consumer hiện có sang entry point mới phải được duyệt riêng và chạy lại toàn bộ regression/training gate; không chuyển trong Task 6.31.

Điểm dừng dựa trực tiếp mục 5 yêu cầu Task 6.31: “Nếu cần thay đổi semantics của baseline guard hoặc protected historical files, dừng phần thay đổi đó và báo cáo phương án để người nghiên cứu duyệt.” Việc đăng ký độc lập hiện tại không làm strict guard PASS và không mở training gate.
