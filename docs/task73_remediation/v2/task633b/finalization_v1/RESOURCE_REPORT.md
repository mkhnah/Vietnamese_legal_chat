# Resource report — actual supplied T4 artifacts

Recomputed144 successful inference outputs;0 failed inference,0 missing,0 duplicate,0OOM. Sum theo sorted request IDs, đúng producer accumulation order:

- Generation seconds: 2196.858954210999.
- Output tokens: 19889.
- Aggregate tokens/s: 9.053380492123186 (total tokens /total measured generation seconds).
- Generation peak allocated: 2952351232 bytes (2815.58MiB).
- Generation peak reserved: 3267362816 bytes (3116.00MiB).
- Observed load peak allocated: 3118465024 bytes.
- Observed load peak reserved: 3183476736 bytes.
- Maximum across logged load/generation stages: allocated 3118465024, reserved 3267362816 bytes. Không cộng peaks của stages.

Đây là PyTorch CUDA allocator/reservation metrics, không toàn bộ VRAM/process/unified-memory peak. CPU RSS/system-wide GPU/NVML time series không được cung cấp. No-training memory/backward budget vẫn NOT_MEASURED. Sessions có load smoke full; sáu smoke outputs được reuse, không regenerate vào denominator. Three model loads không phải432 inference outputs.

| Session | Load seconds | Allocated bytes | Reserved bytes |
| --- | --- | --- | --- |
| 1b150ba530e16dc32ee7524d25f5c4ecb9222725b4dd5dbc3fed720160f26dc2 | 6.031131666999954 | 3118465024 | 3183476736 |
| a3030d82fcadea04e34d236ba090646c227f6c85b7aa35ca9b050b9d9b2b382b | 5.617247834999944 | 3118465024 | 3183476736 |
| afd9e125529ad1601cc2e56fde4f60f8633cb2b4ac067e777c91107d260a718f | 5.526600183000028 | 3118465024 | 3183476736 |


| Arm | Input tokens median /P95 | Output tokens median /P95 | Latency median /P95 (s) | Generation allocated /reserved (MiB) |
| --- | --- | --- | --- | --- |
| G0 | 312.0 / 318.85 | 88.5 / 126.10 | 8.728 / 12.646 | 2105.9 / 3056.0 |
| G1 | 2302.0 / 2337.55 | 166.5 / 265.65 | 18.705 / 28.033 | 2811.1 / 3116.0 |
| G2 | 2308.5 / 2343.95 | 139.5 / 223.85 | 16.403 / 25.692 | 2815.6 / 3116.0 |
| G3 | 2252.5 / 2337.55 | 162.0 / 265.65 | 18.324 / 29.756 | 2811.1 / 3116.0 |
| G4 | 2295.5 / 2344.10 | 124.0 / 222.70 | 13.766 / 23.894 | 2815.6 / 3116.0 |
| G5 | 535.5 / 712.85 | 99.0 / 151.25 | 10.086 / 15.844 | 2156.3 / 3116.0 |
| ALL | 2248.5 / 2338.00 | 119.0 / 224.00 | 12.726 / 25.407 | 2815.6 / 3116.0 |


Median/P95 gồm24 actual outputs mỗi arm, kể cả raw parse failures. Không chỉ tính128 parsed outputs để làm đẹp latency. CSV có all quantiles. Whole-context objects giữ metadata lịch sử trước model availability; actual runtime loader/config và144 actual token-ID checks mới xác nhận budget/runtime trong execution này.

Thứ tự chạy không counterbalanced; smoke6 trước, full138 còn lại theo prepared order, model sessions/cache/length khác. Không claim G0/G4 hoặc arm nào speed superiority. CUDA repair được producer logs hỗ trợ và importer kiểm consistency; không có local Mac CUDA rerun hoặc independent remote attestation.
