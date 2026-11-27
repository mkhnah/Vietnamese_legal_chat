# Batch1 — original/revision comparison

22 AI proposals; no automatic replacement. All originals frozen. All proposed revisions PENDING; paraphrase semantic verification UNKNOWN. Display numbers follow JSONL order and differ from grouped Markdown packet order; stable IDs are authoritative.

## SFTV2-c865d54ce7789be331c201626bdd90daf5847031f7df7d8b62381ab91346f118

Revision: `SFTV2-REV630B-63b1246d2e838f32197520c365d7744c490a02ea73b98d790624d674f8ead753`

Câu hỏi yes/no nhưng đáp án mở bằng tiêu đề và số khoản; có thể trả lời Không ngay.

Must preserve: Người lao động KHÔNG phải trả chi phí tuyển dụng.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Người lao động có phải trả chi phí tuyển dụng theo khoản 2 Điều 11 Bộ luật Lao động không?
+Người lao động có phải trả chi phí tuyển dụng không?
@@ -5,3 +5 @@
-Điều 11. Tuyển dụng lao động
-
-2. Người lao động không phải trả chi phí cho việc tuyển dụng lao động.
+Không. Người lao động không phải trả chi phí cho việc tuyển dụng lao động.
```

Remaining: Không mở rộng thành mọi khoản phí trong quan hệ lao động. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-ebda87de51423d3f69e71eba194e248b0b6fb02eac66082170921bab03f5f8f9

Revision: `SFTV2-REV630B-0cbfa6da06fae81981dd3c23fa2c3bb8c173e30b5bc178e5957efdff37ae1214`

Đáp án chép thêm định nghĩa ở đoạn đầu khoản 1; câu hỏi chỉ cần đoạn nhận diện thỏa thuận mang tên khác.

Must preserve: Tên khác nhưng có việc làm có trả công, tiền lương VÀ sự quản lý, điều hành, giám sát của một bên thì được coi là hợp đồng lao động.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo khoản 1 Điều 13 Bộ luật Lao động, thỏa thuận mang tên gọi khác được coi là hợp đồng lao động khi có nội dung gì?
+Thỏa thuận mang tên gọi khác có thể vẫn được coi là hợp đồng lao động trong trường hợp nào theo khoản 1 Điều 13 Bộ luật Lao động?
@@ -5,4 +5 @@
-Điều 13. Hợp đồng lao động
-
-1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên trong quan hệ lao động.
-Trường hợp hai bên thỏa thuận bằng tên gọi khác nhưng có nội dung thể hiện về việc làm có trả công, tiền lương và sự quản lý, điều hành, giám sát của một bên thì được coi là hợp đồng lao động.
+Dù mang tên gọi khác, thỏa thuận giữa hai bên được coi là hợp đồng lao động nếu có nội dung thể hiện về việc làm có trả công, tiền lương và sự quản lý, điều hành, giám sát của một bên.
```

Remaining: Không xác định một hợp đồng thực tế khi chưa có nội dung và quan hệ các bên. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-18e9a586abf22c7e395c1137f6f98d9f2dcb3460c4162ab4b62a737f2389d81a

Revision: `SFTV2-REV630B-09da460b1b790a68cf2ca18932b392d60eafd33c9ccafeff818930fd89dac052`

Câu hỏi lặp hành vi hai lần; đáp án là cụm động từ phải đọc cùng tiêu đề mới thấy chủ thể/cấm.

Must preserve: Người sử dụng lao động không được giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động khi giao kết/thực hiện hợp đồng.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Khoản 1 Điều 17 Bộ luật Lao động nêu hành vi giữ những giấy tờ bản chính nào là hành vi người sử dụng lao động không được làm?
+Khi giao kết, thực hiện hợp đồng lao động, người sử dụng lao động không được giữ bản chính những giấy tờ nào của người lao động?
@@ -5,3 +5 @@
-Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động
-
-1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động.
+Người sử dụng lao động không được giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động khi giao kết, thực hiện hợp đồng lao động.
```

Remaining: Giữ giới hạn bản chính; không suy diễn việc xử lý bản sao. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-7eb45b8be171b14a008b23091ff329f1f2224a73ddb1a85be85f6efa905daf6a

Revision: `SFTV2-REV630B-77b29d0797243f7369013095bd25588f047cef187dc33e8c9b72172eb130a937`

Đoạn dài có hai loại hợp đồng và hai kết quả; chia nhánh giúp tránh bỏ nhánh đạt tương ứng loại hợp đồng.

Must preserve: Phải thông báo; đạt: tiếp tục HĐLĐ có thỏa thuận thử việc HOẶC giao kết HĐLĐ khi trước đó HĐ thử việc; không đạt: chấm dứt HĐ đã giao kết/HĐ thử việc.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Khi kết thúc thử việc, người sử dụng lao động phải thông báo và xử lý hợp đồng thế nào nếu thử việc đạt hoặc không đạt yêu cầu theo khoản 1 Điều 27?
+Kết thúc thử việc, người sử dụng lao động phải thông báo kết quả và xử lý hợp đồng ra sao theo khoản 1 Điều 27 Bộ luật Lao động?
@@ -5 +5 @@
-Điều 27. Kết thúc thời gian thử việc
+Người sử dụng lao động phải thông báo kết quả thử việc cho người lao động khi kết thúc thời gian thử việc.
@@ -7,3 +7,2 @@
-1. Khi kết thúc thời gian thử việc, người sử dụng lao động phải thông báo kết quả thử việc cho người lao động.
-Trường hợp thử việc đạt yêu cầu thì người sử dụng lao động tiếp tục thực hiện hợp đồng lao động đã giao kết đối với trường hợp thỏa thuận thử việc trong hợp đồng lao động hoặc phải giao kết hợp đồng lao động đối với trường hợp giao kết hợp đồng thử việc.
-Trường hợp thử việc không đạt yêu cầu thì chấm dứt hợp đồng lao động đã giao kết hoặc hợp đồng thử việc.
+- Nếu đạt yêu cầu: tiếp tục thực hiện hợp đồng lao động đã giao kết khi thỏa thuận thử việc nằm trong hợp đồng lao động; hoặc phải giao kết hợp đồng lao động khi trước đó giao kết hợp đồng thử việc.
+- Nếu không đạt yêu cầu: chấm dứt hợp đồng lao động đã giao kết hoặc hợp đồng thử việc.
```

Remaining: Không đưa quyền hủy trong thời gian thử việc ở khoản 2 vào câu hỏi kết thúc thử việc. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-3d3682fae22a5d2666cb3b0e4b1d408241d005ed1af71197a6feac7f4beadaec

Revision: `SFTV2-REV630B-dc2bfa9aa0b65240ccc77e934ad3396965e77df2db401825e95da5f163efe668`

Cụm gắn với yêu cầu nghe máy móc; có thể hỏi thẳng có cần báo trước và bồi thường không.

Must preserve: Mỗi bên có quyền hủy HĐ thử việc HOẶC HĐLĐ đã giao kết TRONG thời gian thử việc; không báo trước VÀ không bồi thường.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Trong thời gian thử việc, quyền hủy bỏ hợp đồng của mỗi bên gắn với yêu cầu báo trước và bồi thường như thế nào theo khoản 2 Điều 27?
+Trong thời gian thử việc, mỗi bên có quyền hủy hợp đồng mà không cần báo trước và không phải bồi thường không?
@@ -5,3 +5 @@
-Điều 27. Kết thúc thời gian thử việc
-
-2. Trong thời gian thử việc, mỗi bên có quyền hủy bỏ hợp đồng thử việc hoặc hợp đồng lao động đã giao kết mà không cần báo trước và không phải bồi thường.
+Có. Trong thời gian thử việc, mỗi bên có quyền hủy bỏ hợp đồng thử việc hoặc hợp đồng lao động đã giao kết mà không cần báo trước và không phải bồi thường.
```

Remaining: Không áp dụng kết luận này sau khi thời gian thử việc đã kết thúc. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-ac9ebe692d1d88ea3363789790d5f7cc6e024c926876befa30144030bc402605

Revision: `SFTV2-REV630B-fce0aa82aa94ca4bee61c02216bf1afb08f36dcf8a4ce8cdba7d3606e62a715a`

Hai khoản dài; gom thành nghĩa vụ đào tạo và nghĩa vụ báo cáo, giữ đào tạo trước chuyển nghề thường dễ bị bỏ.

Must preserve: Người sử dụng lao động: kế hoạch hằng năm + kinh phí + đào tạo trước chuyển nghề; báo kết quả hằng năm cho cơ quan chuyên môn lao động thuộc UBND tỉnh.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo hai khoản của Điều 60 Bộ luật Lao động, người sử dụng lao động có trách nhiệm gì về kế hoạch, kinh phí đào tạo và thông báo kết quả hằng năm?
+Người sử dụng lao động phải tổ chức đào tạo và báo cáo kết quả hằng năm như thế nào theo Điều 60 Bộ luật Lao động?
@@ -5 +5 @@
-Điều 60. Trách nhiệm của người sử dụng lao động về đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề
+Người sử dụng lao động có hai nhóm trách nhiệm:
@@ -7,3 +7,2 @@
-1. Người sử dụng lao động xây dựng kế hoạch hằng năm và dành kinh phí cho việc đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề, phát triển kỹ năng nghề cho người lao động đang làm việc cho mình; đào tạo cho người lao động trước khi chuyển làm nghề khác cho mình.
-
-2. Hằng năm, người sử dụng lao động thông báo kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh.
+- Đào tạo: xây dựng kế hoạch hằng năm và dành kinh phí cho đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề, phát triển kỹ năng nghề cho người lao động đang làm việc cho mình; đào tạo người lao động trước khi chuyển làm nghề khác cho mình.
+- Thông báo kết quả: hằng năm thông báo kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh.
```

Remaining: Không suy ra mẫu báo cáo, hạn ngày cụ thể hoặc tên cơ quan hiện tại. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-d06000a4579719002b326db50d9537a01ad0b135ee10bb4052c70207eed3b903

Revision: `SFTV2-REV630B-84ac7e3552206032cef9016155411abad4557a512302aeb66a7edadec5ad724b`

Tiêu đề rất dài so với câu hỏi chỉ hỏi cơ quan nhận; có thể trả lời bằng tên cơ quan rồi chu kỳ.

Must preserve: Hằng năm người sử dụng lao động thông báo kết quả đào tạo/bồi dưỡng/nâng cao trình độ kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc UBND cấp tỉnh.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Hằng năm người sử dụng lao động phải thông báo kết quả đào tạo, bồi dưỡng, nâng cao kỹ năng nghề cho cơ quan nào theo khoản 2 Điều 60?
+Cơ quan nào nhận thông báo kết quả đào tạo, bồi dưỡng, nâng cao kỹ năng nghề hằng năm của người sử dụng lao động theo khoản 2 Điều 60?
@@ -5,3 +5 @@
-Điều 60. Trách nhiệm của người sử dụng lao động về đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề
-
-2. Hằng năm, người sử dụng lao động thông báo kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh.
+Cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh. Người sử dụng lao động phải thông báo hằng năm kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan này.
```

Remaining: Chỉ tên cơ quan trong snapshot; chưa xác minh tổ chức bộ máy hiện tại. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-eb6b527b7551cf7a685686ae83cb4d3b8a116f16413cb12a53112fed7a97132b

Revision: `SFTV2-REV630B-b8a51bd519a7eff61f561d04d177e74a23c2c8679fdc92c566aa652c3a91d3e5`

Câu hỏi mỗi lần dễ gợi nhiều lần; đổi thành lần gia hạn, tách ba giới hạn rõ ràng.

Must preserve: Tối đa 02 năm; chỉ gia hạn MỘT lần; thời hạn gia hạn tối đa 02 năm.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo Điều 155 Bộ luật Lao động, giấy phép lao động có thời hạn tối đa bao lâu, được gia hạn mấy lần và mỗi lần tối đa bao lâu?
+Giấy phép lao động có thời hạn tối đa bao lâu, được gia hạn mấy lần và thời hạn gia hạn tối đa là bao lâu theo Điều 155 Bộ luật Lao động?
@@ -5,2 +5,3 @@
-Điều 155. Thời hạn của giấy phép lao động
-Thời hạn của giấy phép lao động tối đa là 02 năm, trường hợp gia hạn thì chỉ được gia hạn một lần với thời hạn tối đa là 02 năm.
+- Thời hạn giấy phép lao động: tối đa 02 năm.
+- Số lần gia hạn: chỉ một lần.
+- Thời hạn của lần gia hạn: tối đa 02 năm.
```

Remaining: Không cộng thành quyền đương nhiên làm việc 4 năm hoặc đủ điều kiện gia hạn. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-2bc4c5e0630819c8ce1b3aabb1521d98765f91bcd05b770d9856f815f6a58119

Revision: `SFTV2-REV630B-fa84db24620963febb506bdc317dd8d1e383e8bbe081c3b64a463bd1375e621b`

Ba lần lặp cùng mốc dài; có thể nêu mốc chung một lần rồi liệt kê đúng từng cơ chế.

Must preserve: Tranh chấp lao động tập thể VỀ QUYỀN: hòa giải viên 06 tháng; trọng tài 09 tháng; Tòa 01 năm; cùng mốc phát hiện hành vi mà bên tranh chấp cho rằng quyền hợp pháp bị vi phạm.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Điều 194 Bộ luật Lao động quy định thời hiệu yêu cầu hòa giải viên, Hội đồng trọng tài và Tòa án giải quyết tranh chấp lao động tập thể về quyền như thế nào, tính từ mốc nào?
+Thời hiệu yêu cầu giải quyết tranh chấp lao động tập thể về quyền tại hòa giải viên, Hội đồng trọng tài và Tòa án khác nhau thế nào theo Điều 194 Bộ luật Lao động?
@@ -5 +5 @@
-Điều 194. Thời hiệu yêu cầu giải quyết tranh chấp lao động tập thể về quyền
+Đối với tranh chấp lao động tập thể về quyền:
@@ -7 +7,3 @@
-1. Thời hiệu yêu cầu hòa giải viên lao động thực hiện hòa giải tranh chấp lao động tập thể về quyền là 06 tháng kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.
+- Yêu cầu hòa giải viên lao động thực hiện hòa giải: 06 tháng.
+- Yêu cầu Hội đồng trọng tài lao động giải quyết: 09 tháng.
+- Yêu cầu Tòa án giải quyết: 01 năm.
@@ -9,3 +11 @@
-2. Thời hiệu yêu cầu Hội đồng trọng tài lao động giải quyết tranh chấp lao động tập thể về quyền là 09 tháng kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.
-
-3. Thời hiệu yêu cầu Tòa án giải quyết tranh chấp lao động tập thể về quyền là 01 năm kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.
+Cả ba thời hiệu đều tính kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.
```

Remaining: Không thay mốc phát hiện bằng ngày hành vi xảy ra; không đổi thời hiệu thành thời hạn cơ quan xử lý. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-ec582940b6b4177ea2598e6ddfa2e7fd48c5c6183508973a0cd747dbb23e4fba

Revision: `SFTV2-REV630B-ada71a7ef3f47b35b274e0388d3e1fb7c6be87e3e7d7010dc4a5d3a0dfa3040f`

Hai khái niệm dễ nhập làm một; trình bày thành hai dòng để bảo toàn khác biệt.

Must preserve: Tiểu học bắt buộc; Nhà nước phổ cập mầm non cho trẻ 05 tuổi VÀ trung học cơ sở.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Khoản 1 Điều 14 Luật Giáo dục xác định cấp học nào là giáo dục bắt buộc và Nhà nước thực hiện phổ cập những cấp học nào?
+Theo khoản 1 Điều 14 Luật Giáo dục, giáo dục bắt buộc và phổ cập giáo dục được quy định khác nhau thế nào?
@@ -5,3 +5,2 @@
-Điều 14. Phổ cập giáo dục và giáo dục bắt buộc
-
-1. Giáo dục tiểu học là giáo dục bắt buộc. Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em 05 tuổi và phổ cập giáo dục trung học cơ sở.
+- Giáo dục bắt buộc: giáo dục tiểu học.
+- Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em 05 tuổi và phổ cập giáo dục trung học cơ sở.
```

Remaining: Không suy ra mọi cấp phổ cập đều bắt buộc hoặc dùng nội dung sửa đổi chưa có. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-1e8975b6e7dab20ec17770c496342fcb4cd9718a543c3d9b77ce1f0d80ed517c

Revision: `SFTV2-REV630B-97a9225f799e65627c0c4c05bc61086eb59215eb4b43aef3e3a56de475a583ff`

Câu gia đình hoặc người giám hộ cần giữ hai nhóm trách nhiệm; phân nhãn mỗi nhóm dễ đọc hơn.

Must preserve: Khoản 2: Nhà nước thực hiện bắt buộc toàn quốc, quyết định kế hoạch/bảo đảm điều kiện phổ cập; khoản 4: gia đình/người giám hộ tạo điều kiện cho thành viên đúng độ tuổi học phổ cập VÀ hoàn thành bắt buộc.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo khoản 2 và khoản 4 Điều 14 Luật Giáo dục, Nhà nước và gia đình hoặc người giám hộ có trách nhiệm gì trong thực hiện phổ cập, giáo dục bắt buộc?
+Nhà nước và gia đình, người giám hộ có trách nhiệm gì về phổ cập và giáo dục bắt buộc theo khoản 2, khoản 4 Điều 14 Luật Giáo dục?
@@ -5,5 +5,2 @@
-Điều 14. Phổ cập giáo dục và giáo dục bắt buộc
-
-2. Nhà nước chịu trách nhiệm thực hiện giáo dục bắt buộc trong cả nước; quyết định kế hoạch, bảo đảm các điều kiện để thực hiện phổ cập giáo dục.
-
-4. Gia đình, người giám hộ có trách nhiệm tạo điều kiện cho các thành viên của gia đình trong độ tuổi quy định được học tập để thực hiện phổ cập giáo dục và hoàn thành giáo dục bắt buộc.
+- Nhà nước: chịu trách nhiệm thực hiện giáo dục bắt buộc trong cả nước; quyết định kế hoạch, bảo đảm các điều kiện để thực hiện phổ cập giáo dục.
+- Gia đình, người giám hộ: tạo điều kiện cho các thành viên của gia đình trong độ tuổi quy định được học tập để thực hiện phổ cập giáo dục và hoàn thành giáo dục bắt buộc.
```

Remaining: Không biến mẫu thành trả lời toàn Điều 14: không hỏi khoản 1,3; không bỏ điều kiện độ tuổi. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-d84a27909013034f7fae022002c62820f79eab59b4750d3dadae8fcdbca8f086

Revision: `SFTV2-REV630B-537e2b79d59d9a5fcbc69e39a86861f98c7504aaff6269ad5ad5e272f4396987`

Đáp án cụm danh từ chỉ có ngữ nghĩa cấm nhờ tiêu đề; câu hỏi quy định thế nào hơi vòng.

Must preserve: Trong cơ sở giáo dục, ép buộc học sinh học thêm để thu tiền là hành vi bị nghiêm cấm.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Điều 22 Luật Giáo dục quy định thế nào về hành vi ép buộc học sinh học thêm để thu tiền tại khoản 5?
+Ép buộc học sinh học thêm để thu tiền trong cơ sở giáo dục có phải là hành vi bị nghiêm cấm theo khoản 5 Điều 22 Luật Giáo dục không?
@@ -5,3 +5 @@
-Điều 22. Các hành vi bị nghiêm cấm trong cơ sở giáo dục
-
-5. Ép buộc học sinh học thêm để thu tiền.
+Có. Ép buộc học sinh học thêm để thu tiền là hành vi bị nghiêm cấm trong cơ sở giáo dục.
```

Remaining: Không mở rộng cấm sang mọi hoạt động học thêm tự nguyện. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-7fbd7b6b59e8dbec257b61ab8be360075d7babfa24f97b3180a1583bd076ee49

Revision: `SFTV2-REV630B-502fa429ce000ea530819d66c8fa2353a421b1e6aeda789bb267a501d805733e`

Một câu dài ba nhánh; tách từng loại và giữ ngoại lệ chất lượng trung bình ngay nhánh cùng loại.

Must preserve: Đặc định: đúng vật VÀ tình trạng cam kết; cùng loại: đúng lượng VÀ chất lượng thỏa thuận, không thỏa thuận chất lượng thì trung bình; đồng bộ: phải đồng bộ.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Khoản 2 Điều 279 Bộ luật Dân sự quy định giao vật đặc định, vật cùng loại và vật đồng bộ phải đáp ứng những yêu cầu nào?
+Giao vật đặc định, vật cùng loại và vật đồng bộ phải đáp ứng yêu cầu gì theo khoản 2 Điều 279 Bộ luật Dân sự?
@@ -5 +5 @@
-Điều 279. Thực hiện nghĩa vụ giao vật
+Bên có nghĩa vụ phải giao vật theo từng trường hợp:
@@ -7 +7,3 @@
-2. Khi vật phải giao là vật đặc định thì bên có nghĩa vụ phải giao đúng vật đó và đúng tình trạng như đã cam kết; nếu là vật cùng loại thì phải giao đúng số lượng và chất lượng như đã thoả thuận, nếu không có thoả thuận về chất lượng thì phải giao vật đó với chất lượng trung bình; nếu là vật đồng bộ thì phải giao đồng bộ.
+- Vật đặc định: giao đúng vật đó và đúng tình trạng như đã cam kết.
+- Vật cùng loại: giao đúng số lượng và chất lượng như đã thỏa thuận; nếu không có thỏa thuận về chất lượng thì giao vật với chất lượng trung bình.
+- Vật đồng bộ: phải giao đồng bộ.
```

Remaining: Không tự đưa nghĩa vụ bảo quản/chi phí ở khoản 1,3 vào câu chỉ khoản 2. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-1f2e71066c9ad287f61886f448c1561144dabda6df62d55eb4023c338ddcacfa

Revision: `SFTV2-REV630B-2af6a82862a7240f6e4e98e11883a31255576800b51e884d6f2fb242f1a289df`

Câu hỏi trường hợp được nêu thế nào vòng; trả lời thẳng chủ thể, phạm vi mọi chi phí và ngoại lệ.

Must preserve: Bên có nghĩa vụ chịu MỌI chi phí giao vật, TRỪ thỏa thuận khác.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Ai chịu chi phí giao vật và trường hợp có thỏa thuận khác được nêu thế nào tại khoản 3 Điều 279 Bộ luật Dân sự?
+Ai phải chịu chi phí giao vật và có thể thỏa thuận khác không theo khoản 3 Điều 279 Bộ luật Dân sự?
@@ -5,3 +5 @@
-Điều 279. Thực hiện nghĩa vụ giao vật
-
-3. Bên có nghĩa vụ phải chịu mọi chi phí về việc giao vật, trừ trường hợp có thoả thuận khác.
+Bên có nghĩa vụ phải chịu mọi chi phí về việc giao vật, trừ trường hợp có thỏa thuận khác.
```

Remaining: Không đánh giá hiệu lực thỏa thuận khác hoặc tự phân bổ chi phí. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-7507dd83c30ec1d5000b2dc8227b09f98bd5ff0f7bd6442298ca770dd7ddd3f5

Revision: `SFTV2-REV630B-b02c0289cb1b97c2b1a567fb43676e2f5e11940a604041c979492d8b1166151b`

Tách điều kiện cho phép và trách nhiệm còn lại, giữ đối tượng chịu trách nhiệm với ai.

Must preserve: Bên có quyền đồng ý; bên có nghĩa vụ CÓ THỂ ủy quyền; vẫn chịu trách nhiệm với bên có quyền nếu người thứ ba không thực hiện HOẶC thực hiện không đúng.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo Điều 283 Bộ luật Dân sự, thực hiện nghĩa vụ qua người thứ ba cần sự đồng ý của ai và bên có nghĩa vụ còn chịu trách nhiệm khi nào?
+Bên có nghĩa vụ được ủy quyền cho người thứ ba thực hiện thay khi nào, và còn chịu trách nhiệm gì theo Điều 283 Bộ luật Dân sự?
@@ -5,2 +5,2 @@
-Điều 283. Thực hiện nghĩa vụ thông qua người thứ ba
-Khi được bên có quyền đồng ý, bên có nghĩa vụ có thể uỷ quyền cho người thứ ba thay mình thực hiện nghĩa vụ nhưng vẫn phải chịu trách nhiệm với bên có quyền, nếu người thứ ba không thực hiện hoặc thực hiện không đúng nghĩa vụ.
+- Điều kiện: phải được bên có quyền đồng ý thì bên có nghĩa vụ mới có thể ủy quyền cho người thứ ba thay mình thực hiện nghĩa vụ.
+- Trách nhiệm còn lại: bên có nghĩa vụ vẫn phải chịu trách nhiệm với bên có quyền nếu người thứ ba không thực hiện hoặc thực hiện không đúng nghĩa vụ.
```

Remaining: Không biến điều kiện có thể thành bắt buộc hoặc chuyển hoàn toàn trách nhiệm cho người thứ ba. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-f7fcb714c144b542caa464887d3c4e676ffc8b465e0c32b062236ab6246d76f8

Revision: `SFTV2-REV630B-b3fa585672bc7d12c7fc4fc35fa8afecf92b9d5720b7ca3fb9289a928fda94ea`

Câu yêu cầu và khả năng máy móc; nhãn bốn thuộc tính làm rõ các lựa chọn pháp lý.

Must preserve: Sở hữu kèm ngoại lệ cầm giữ/bảo lưu; mô tả chung nhưng xác định được; hiện có HOẶC tương lai; giá trị lớn/bằng/nhỏ nghĩa vụ.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Điều 295 Bộ luật Dân sự quy định những yêu cầu và khả năng nào về quyền sở hữu, mô tả, thời điểm hình thành và giá trị tài sản bảo đảm?
+Tài sản bảo đảm phải đáp ứng yêu cầu gì về sở hữu, mô tả, thời điểm hình thành và giá trị theo Điều 295 Bộ luật Dân sự?
@@ -5,5 +5,4 @@
-Điều 295. Tài sản bảo đảm
-1. Tài sản bảo đảm phải thuộc quyền sở hữu của bên bảo đảm, trừ trường hợp cầm giữ tài sản, bảo lưu quyền sở hữu.
-2. Tài sản bảo đảm có thể được mô tả chung, nhưng phải xác định được.
-3. Tài sản bảo đảm có thể là tài sản hiện có hoặc tài sản hình thành trong tương lai.
-4. Giá trị của tài sản bảo đảm có thể lớn hơn, bằng hoặc nhỏ hơn giá trị nghĩa vụ được bảo đảm.
+- Sở hữu: phải thuộc quyền sở hữu của bên bảo đảm, trừ trường hợp cầm giữ tài sản, bảo lưu quyền sở hữu.
+- Mô tả: có thể mô tả chung, nhưng phải xác định được.
+- Thời điểm hình thành: có thể là tài sản hiện có hoặc tài sản hình thành trong tương lai.
+- Giá trị: có thể lớn hơn, bằng hoặc nhỏ hơn giá trị nghĩa vụ được bảo đảm.
```

Remaining: Không thêm điều kiện đăng ký/định giá hay diễn giải pháp lý hai ngoại lệ. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-56835baf68ff22dc180020e5d02958dc72757dda91f8c7cabded18893a575dbb

Revision: `SFTV2-REV630B-2b0d1320fac3af5e120063cf419d389c25009932b7973e5064d05da657518f55`

Câu gốc mở bằng nghĩa vụ báo; câu hỏi cần hai lựa chọn bên nhận cầm cố, nên nhấn cấu trúc (A AND B) OR (C AND D).

Must preserve: Nếu không báo quyền người thứ ba: hủy HĐ VÀ yêu cầu bồi thường HOẶC duy trì HĐ VÀ chấp nhận quyền người thứ ba.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Nếu bên cầm cố không thông báo quyền của người thứ ba đối với tài sản, bên nhận cầm cố có những lựa chọn nào theo khoản 2 Điều 311 Bộ luật Dân sự?
+Nếu bên cầm cố không thông báo quyền của người thứ ba đối với tài sản, bên nhận cầm cố được lựa chọn thế nào theo khoản 2 Điều 311 Bộ luật Dân sự?
@@ -5 +5 @@
-Điều 311. Nghĩa vụ của bên cầm cố
+Trong trường hợp bên cầm cố không thông báo quyền của người thứ ba đối với tài sản cầm cố, bên nhận cầm cố có quyền lựa chọn:
@@ -7 +7,2 @@
-2. Báo cho bên nhận cầm cố về quyền của người thứ ba đối với tài sản cầm cố, nếu có; trường hợp không thông báo thì bên nhận cầm cố có quyền huỷ hợp đồng cầm cố tài sản và yêu cầu bồi thường thiệt hại hoặc duy trì hợp đồng và chấp nhận quyền của người thứ ba đối với tài sản cầm cố.
+- Hủy hợp đồng cầm cố tài sản và yêu cầu bồi thường thiệt hại; hoặc
+- Duy trì hợp đồng và chấp nhận quyền của người thứ ba đối với tài sản cầm cố.
```

Remaining: Không tách bồi thường thành lựa chọn thứ ba, không bỏ điều kiện không thông báo. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-b3a4b8913f8d006016130afbec2cf6398fc1731048f78f86632a37f293a371e7

Revision: `SFTV2-REV630B-87e84e416d15e43706fa1a481b38f4bf2817f15bb93cc81cc1095089345b09d3`

Chủ thể chỉ ở tiêu đề; revision gọi rõ bên cầm cố và trả lời thẳng ngoại lệ.

Must preserve: Bên cầm cố thanh toán cho bên nhận cầm cố chi phí HỢP LÝ bảo quản tài sản, TRỪ thỏa thuận khác.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo khoản 3 Điều 311 Bộ luật Dân sự, việc thanh toán chi phí bảo quản tài sản cầm cố được quy định ra sao và có ngoại lệ thỏa thuận khác không?
+Ai thanh toán chi phí bảo quản tài sản cầm cố và có thể thỏa thuận khác không theo khoản 3 Điều 311 Bộ luật Dân sự?
@@ -5,3 +5 @@
-Điều 311. Nghĩa vụ của bên cầm cố
-
-3. Thanh toán cho bên nhận cầm cố chi phí hợp lý để bảo quản tài sản cầm cố, trừ trường hợp có thoả thuận khác.
+Bên cầm cố phải thanh toán cho bên nhận cầm cố chi phí hợp lý để bảo quản tài sản cầm cố, trừ trường hợp có thỏa thuận khác.
```

Remaining: Không đổi chi phí hợp lý thành mọi chi phí, không suy đoán mức tiền. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-d97ac79e0ccf3310724f7c73de5002b7bd19638d07114cbd643957bf89cdbba9

Revision: `SFTV2-REV630B-534b83ab22b6a5075bd9a1e1a7935469c9c34d2073714ca903fd8279456d9092`

Câu hỏi dài và lược giao kết ở nhánh đầu; chia ba trường hợp theo đúng nguồn, không gọi mọi trường hợp là phạt cọc gấp đôi.

Must preserve: HĐ giao kết/thực hiện: trả lại HOẶC trừ trả tiền; bên đặt cọc từ chối: tài sản thuộc bên nhận; bên nhận từ chối: trả tài sản VÀ khoản tương đương, trừ thỏa thuận khác.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Khoản 2 Điều 328 Bộ luật Dân sự quy định xử lý tài sản đặt cọc thế nào khi hợp đồng được thực hiện hoặc một bên từ chối giao kết, thực hiện, và có thể thỏa thuận khác không?
+Theo khoản 2 Điều 328 Bộ luật Dân sự, tài sản đặt cọc được xử lý thế nào khi hợp đồng được giao kết, thực hiện hoặc một bên từ chối?
@@ -5,3 +5,3 @@
-Điều 328. Đặt cọc
-
-2. Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thoả thuận khác.
+- Hợp đồng được giao kết, thực hiện: tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền.
+- Bên đặt cọc từ chối giao kết, thực hiện hợp đồng: tài sản đặt cọc thuộc về bên nhận đặt cọc.
+- Bên nhận đặt cọc từ chối giao kết, thực hiện hợp đồng: phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thỏa thuận khác.
```

Remaining: Giữ vị trí mệnh đề trừ thỏa thuận khác theo nguồn; phạm vi áp dụng ngoại lệ khi có tranh luận cần chuyên gia, không quyết định hiệu lực/hành vi thực tế. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-6ccfeee1be969123f76f8c71ee1be06377e7fd619ec5eb831d66aa9036b2e3a2

Revision: `SFTV2-REV630B-6fd27b24133c157d99161607f974fa697376f867f08e8920a53cc1a561bfe40e`

Cụm bao nhiêu phần dễ hiểu số học; hỏi một phần hay toàn bộ và gom nhóm phạm vi kèm ngoại lệ.

Must preserve: Khoản 1 một phần HOẶC toàn bộ nghĩa vụ cho bên được bảo lãnh; khoản 2 lãi nợ gốc/phạt/bồi thường/lãi chậm trả, TRỪ thỏa thuận khác.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo khoản 1 và khoản 2 Điều 336 Bộ luật Dân sự, bên bảo lãnh có thể cam kết bao nhiêu phần nghĩa vụ và phạm vi bảo lãnh bao gồm những khoản nào?
+Theo khoản 1, khoản 2 Điều 336 Bộ luật Dân sự, có thể bảo lãnh một phần hay toàn bộ nghĩa vụ, và phạm vi bảo lãnh gồm những khoản nào?
@@ -5,5 +5,2 @@
-Điều 336. Phạm vi bảo lãnh
-
-1. Bên bảo lãnh có thể cam kết bảo lãnh một phần hoặc toàn bộ nghĩa vụ cho bên được bảo lãnh.
-
-2. Nghĩa vụ bảo lãnh bao gồm cả tiền lãi trên nợ gốc, tiền phạt, tiền bồi thường thiệt hại, lãi trên số tiền chậm trả, trừ trường hợp có thoả thuận khác.
+- Bên bảo lãnh có thể cam kết bảo lãnh một phần hoặc toàn bộ nghĩa vụ cho bên được bảo lãnh.
+- Nghĩa vụ bảo lãnh bao gồm cả tiền lãi trên nợ gốc, tiền phạt, tiền bồi thường thiệt hại, lãi trên số tiền chậm trả, trừ trường hợp có thỏa thuận khác.
```

Remaining: Không nói toàn bộ Điều 336: chưa hỏi bảo đảm tài sản khoản 3 hoặc tương lai khoản 4. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-7470c751a11f1206d91af9344661cf79014593ae889a4d70398784b0142625c1

Revision: `SFTV2-REV630B-ba9c00a08c2a56c26027ace2fd2bf1fe88ddaf82c5bdf4d945b98a49f7a226df`

Đưa giới hạn trực tiếp, tránh đọc thành mọi nghĩa vụ đã phát sinh trước thời điểm đều chấm dứt.

Must preserve: Nghĩa vụ tương lai; không gồm nghĩa vụ PHÁT SINH SAU người bảo lãnh chết HOẶC pháp nhân bảo lãnh chấm dứt.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Bảo lãnh đối với nghĩa vụ phát sinh trong tương lai có giới hạn nào khi bên bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại theo khoản 4 Điều 336 Bộ luật Dân sự?
+Bảo lãnh nghĩa vụ phát sinh trong tương lai bị giới hạn thế nào khi người bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại theo khoản 4 Điều 336?
@@ -5,3 +5 @@
-Điều 336. Phạm vi bảo lãnh
-
-4. Trường hợp nghĩa vụ được bảo lãnh là nghĩa vụ phát sinh trong tương lai thì phạm vi bảo lãnh không bao gồm nghĩa vụ phát sinh sau khi người bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại.
+Nếu nghĩa vụ được bảo lãnh là nghĩa vụ phát sinh trong tương lai, phạm vi bảo lãnh không bao gồm nghĩa vụ phát sinh sau khi người bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại.
```

Remaining: Không kết luận nghĩa vụ cũ chấm dứt, không thêm thừa kế hoặc thủ tục giải thể. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.

## SFTV2-ea8f3c2166b01ee18fb1667bbe41ff214ad2d6e608c7cd81da3504d9b2369f4d

Revision: `SFTV2-REV630B-2b9c3506018ef01578cfb830864e023c7d132828740ac364c56a3a46f615fac4`

Tách điều kiện đồng ý và hệ quả bù trừ, nêu đúng chủ thể thay cụm Được ở nguồn.

Must preserve: Bên cầm giữ khai thác thu hoa lợi/lợi tức NẾU bên có nghĩa vụ đồng ý; giá trị khai thác bù trừ vào giá trị nghĩa vụ của bên có nghĩa vụ.

```diff
--- original
+++ AI-proposed-revision
@@ -2 +2 @@
-Theo khoản 3 Điều 348 Bộ luật Dân sự, bên cầm giữ được khai thác tài sản khi có sự đồng ý của ai và giá trị khai thác được bù trừ thế nào?
+Bên cầm giữ được khai thác tài sản với điều kiện gì, và giá trị khai thác được bù trừ thế nào theo khoản 3 Điều 348 Bộ luật Dân sự?
@@ -5,3 +5,2 @@
-Điều 348. Quyền của bên cầm giữ
-
-3. Được khai thác tài sản cầm giữ để thu hoa lợi, lợi tức nếu được bên có nghĩa vụ đồng ý. Giá trị của việc khai thác tài sản cầm giữ được bù trừ vào giá trị nghĩa vụ của bên có nghĩa vụ.
+- Điều kiện khai thác tài sản cầm giữ để thu hoa lợi, lợi tức: phải được bên có nghĩa vụ đồng ý.
+- Giá trị của việc khai thác tài sản cầm giữ được bù trừ vào giá trị nghĩa vụ của bên có nghĩa vụ.
```

Remaining: Không tự cấp quyền khai thác nếu thiếu đồng ý, không suy ra toàn bộ nợ được xóa. AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.
