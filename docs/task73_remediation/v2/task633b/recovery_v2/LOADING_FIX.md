# Prequantized Qwen NF4 FP16 loading

V1 truyền `BitsAndBytesConfig(compute_dtype=FP16)` riêng bên cạnh checkpoint đã có quantization_config BF16. Phép merge thật của Transformers4.57.3 giữ pretrained config trong trường hợp bitsandbytes; regression tái lập BF16 và warning người dùng đã báo. Vì vậy FP16 argument riêng không bảo đảm actual compute FP16. Xem [source investigation](source_investigation.json) và [test logs](logs/recovery_v2_contracts.log).

V2 đọc nguyên bản `AutoConfig.from_pretrained(..., local_files_only=True)`, deep-copy nguyên quantization_config, chỉ thay `bnb_4bit_compute_dtype` thành `float16` trong memory, rồi truyền **`config=pretrained_config, dtype=torch.float16`** vào `AutoModelForCausalLM.from_pretrained`. Dùng `dtype` theo pinned Transformers4.57.3, không truyền competing `quantization_config` hoặc deprecated `torch_dtype`. Giữ NF4, double quantization, uint8 storage, skip modules và mọi quantization fields khác. Giữ model ID/revision, metadata nguồn và weights. Không gọi dequantize, quantize lại, `.to(dtype)` trên packed weights hoặc save_pretrained.

Hành vi này dựa trên [Transformers4.57.3 merge](https://github.com/huggingface/transformers/blob/v4.57.3/src/transformers/quantizers/auto.py), [dtype argument](https://github.com/huggingface/transformers/blob/v4.57.3/src/transformers/modeling_utils.py) và [bitsandbytes0.48.2 prequantized parameters](https://github.com/bitsandbytes-foundation/bitsandbytes/blob/0.48.2/bitsandbytes/nn/modules.py). Kiểm tra nguồn không thay thế T4 execution.

## Independent runtime conditions

Mỗi lần load và trước/sau **mỗi actual generation**, v2 kiểm độc lập:

| Condition | Actual measurement / failure report |
|---|---|
| IS_LOADED_IN_4BIT | model flag đúng True |
| LINEAR4BIT_COUNT_POSITIVE | count actual bitsandbytes Linear4bit modules |
| ALL_LINEAR4BIT_COMPUTE_FP16 | count theo actual module.compute_dtype, liệt kê module sai |
| NF4_DOUBLE_QUANT_STATE | actual weight/QuantState NF4, nested/state2 hiện diện |
| PREQUANTIZED_UINT8_STORAGE | actual packed uint8 dtype và bnb_quantized flag |
| NO_PEFT_OR_ADAPTER | peft_config, HF PEFT flag, PEFT module types, LoRA parameter names |
| ALL_PARAMETERS_CUDA0 | devices actual named parameters, không chỉ device_map được yêu cầu |
| ALL_BUFFERS_CUDA0 | actual named buffers; buffer FP32 như rotary được quan sát, không ép FP16 |
| QUANT_STATE_TENSORS_CUDA0 | absmax/code/offset của primary và nested state |
| FLOATING_PARAMETERS_FP16 | actual floating parameter dtype distribution |

Failure exception chứa **tất cả** failed conditions, observed distributions và names, không short-circuit ở điều kiện đầu. Startup failure được ghi immutable trước khi raise; runtime validation failure sau generation giữ cả raw inference bytes/tokens dưới failed_inference_raw rồi dừng, không promote thành successful output.

Forward hooks quan sát actual input/output của Linear4bit đầu và model logits qua mọi forward trong generation. Ghi distribution dtype/device và call counts, yêu cầu FP16/cuda:0; không chỉ kiểm call cuối. Kiểm lại toàn model sau inference. Lần inference đầu kiểm lại SHA256 đầy đủ model artifacts; config SHA kiểm mỗi request. Chính sáu smoke requests cũ là kiểm thử inference, không thêm request ngoài144.

QuantState.dtype mô tả dữ liệu gốc của checkpoint có thể vẫn BF16/FP32; report quan sát nguyên trạng, không ép cast metadata để làm kiểm tra xanh. FP16 ở đây áp dụng actual Linear4bit compute, floating model parameters và observed model input/output. QuantState tensors được kiểm thiết bị thực theo [bitsandbytes0.48.2 QuantState](https://github.com/bitsandbytes-foundation/bitsandbytes/blob/0.48.2/bitsandbytes/functional.py).

## Những gì đã và chưa xác minh

Local regression dùng **merge implementation Transformers4.57.3 thật**; chỉ mock version metadata bitsandbytes0.48.2 để constructor config chạy trên Mac không cài bitsandbytes. Các model/device/response fixtures là synthetic CPU contracts, lưu trong memory hoặc TemporaryDirectory. Loader call spy kiểm config, dtype, device_map, local-only và không có competing quantization argument. Importer reject thiếu/mâu thuẫn diagnostics, dtype drift, v1 execution và thiếu raw/token evidence.

Actual Colab v1 aggregate error không chứng minh độc lập các flags/count/NF4/adapter checks còn lại PASS hay FAIL. Chưa nhận raw v1 logs. Local reproduction xác nhận cơ chế BF16 precedence; **v2 CUDA load/smoke và generation vẫn NOT_RUN;0/144 actual outputs tại checkout này**. Chỉ actual T4 logs mới xác nhận runtime repair thành công.
