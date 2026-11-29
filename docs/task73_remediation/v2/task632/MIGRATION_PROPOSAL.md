# Sai khác ban đầu và phương án migration

**Cập nhật cuối lượt: TODO.md đã trở về đúng expected historical SHA từ một thay đổi bên ngoài các thao tác của assistant. Blocker byte drift đã được giải quyết; proposal dưới đây giữ như hồ sơ, không còn là yêu cầu restore hiện tại.** [Transition](checkout_transition.json) ghi cả hashes. Human review và independent digest authentication vẫn chưa hoàn thành.

`TODO.md` có 26 dòng được thêm **trước khi Task632 chạy**. [Diff đã lưu](TODO_preexisting.diff), không sửa/restore file. Expected Task631B SHA `24909404454a9d69a80a726399c3b9f93881a9a854c416f41e1f93e104ae0b3b`; observed SHA `3048c1f14d0bfe9a80be33c0074372d92bb65f08e1477f964f8490cccdc8788f`.

Task632 ghi observed snapshot để chứng minh không làm thay đổi checkout, đồng thời guard tiếp tục giữ expected historical SHA cũ. Không có quyền thay protected file hoặc đổi trust policy để hợp thức hóa sai khác này.

Phương án ưu tiên giữ contract: người nghiên cứu quyết định việc lưu riêng các notes mới rồi khôi phục đúng historical TODO bytes. Không tự thực hiện restore. Sau đó chạy lại versioned guard với expected digest được pin riêng; baseline673 và mọi old artifact vẫn phải khớp. Không cần sửa legacy guard hoặc đổi baseline chỉ để chấp nhận alignment namespace.

Nếu muốn giữ TODO hiện tại trong protected history: cần quyết định migration/trust policy riêng, ghi rõ old/new hashes, lý do và authorization. Không tự rebaseline, thay prior manifest hoặc chấp nhận mismatch trong task này.

Consumer lịch sử vẫn có strict namespace FAIL ngay cả khi TODO được xử lý. Versioned entrypoints có thể dùng extended guard cho research development scope khi toàn bộ hashes khớp; chúng không làm strict historical tests tự xanh và không mở training gate. Muốn migrate các callers cũ cần thay code lịch sử, ngoài contract hiện tại; chỉ đề xuất, chưa thực hiện.

Dừng trước freeze/scored evaluation do chưa có actual human revision review; việc pin trust anchor còn cần xử lý theo policy. Không yêu cầu duyệt lại các bước import/workspace đã được cho phép.
