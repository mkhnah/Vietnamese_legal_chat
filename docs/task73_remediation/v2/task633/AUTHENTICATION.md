# Integrity, consistency và independent authentication

Tất cả2.092 pre-task files, baseline673/673 và Task632 active seal bytes đã khớp. Byte integrity không chứng nhận reviewer identity, legal semantics, current-law hoặc scientific validity. Strict legacy guard **FAIL/exit1** cho đúng16 alignment paths; không sửa guard/manifests/callers cũ. Extended exact inventory chỉ cung cấp consistency. Sidecar trong cùng checkout không phải trust anchor.

Canonical compact/sorted UTF8 JSON SHA256 cần researcher xác minh và lưu **ngoài checkout, qua kênh độc lập** nếu chọn làm trust anchors:

| Artifact | Canonical SHA256 |
|---|---|
|Task631B extension_manifest.json|`1be8d5af03eb26f2ad35a7cddd02f6be0ee71e165784b6cc6425e37a1c6a7669`|
|Task632 A/B extension_manifest.json|`00beee97d3b86c9ef6256348849d60c31ecd65806e77bbddc23100f7b163e1e9`|
|Task632 evaluation_v2 execution_plan.json|`430ad6a6c66fae636aca40d29132a5c8d77615fa7d88f5798d5516ea6cb9bb49`|
|Task632 evaluation_v2 final_seal.json|`ce194e5adb9b9ef0de24588697495dc9274963fe236b58cb3bb4ff295f5d1318`|
|Task633 extension_manifest.json|Tính bằng lệnh dưới; final digest cung cấp ngoài bound document để tránh circular hash|

Researcher review exact inventory/changes, so historical known-good copy, lấy digest qua kênh độc lập và lưu timestamp/scope/identity/receipt. Sau đó caller truyền digest đó; đọc sidecar chỉ là consistency. Hiện **chưa có researcher-supplied independent pin**, không tuyên bố authentication complete và không có scored generation execution.

```sh
.venv/task631b/bin/python -B - <<'PIN'
from data_pipeline.experimental.task633.common import *
print(digest(read(DOCS/'extension_manifest.json')))
PIN
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633.guard --expected-sha256 RESEARCHER_INDEPENDENT_PIN
```

Muốn inference ở T4 cần thêm independently checked exact model artifact manifest `{model,revision,project_adapter:null,files:{relative_name:sha256}}`, copied regular local files và environment manifest; notebook có placeholders, không tự download/authorize. Không dùng manifest tự khai để chứng nhận nguồn weights. Output run mới cần exact execution registration/final seal mới trước reuse; không chạy lại historical active namespaces. Training vẫn cần separate authenticated Gold release, independent benchmark approval và strict migration giải quyết hợp lệ, không chỉ pin Task633.

Historical findings không đổi:70 research-only SFT, pilot19 expert pending, holdout414⊂423⊂437,3 external groups EXTERNAL_UNVERIFIED. Old missing external tokenizer bundle vẫn là history; phục hồi tokenizer copy vào Task633 không authenticated external adapter/checkpoints.
