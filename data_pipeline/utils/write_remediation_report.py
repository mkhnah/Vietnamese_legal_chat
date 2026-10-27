#!/usr/bin/env python3
"""Write current remediation evidence; retain the original audit unchanged."""
import csv
import hashlib
import json
import re
import tarfile
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'data_pipeline/data'
BASE=DATA/'audit/remediation_20261026'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read_jsonl(path):return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def main():
    validation=json.loads((BASE/'validation.json').read_text())
    if not validation['success']:raise ValueError('Source validation has not passed')
    metadata=json.loads((DATA/'law_metadata.json').read_text())
    articles=read_jsonl(DATA/'02_cleaned/parsed_legal_articles.jsonl')
    supplements=read_jsonl(DATA/'02_cleaned/parsed_legal_supplements.jsonl')
    chunks=read_jsonl(DATA/'03_chunks/legal_chunks.jsonl')
    sft_path=ROOT/'llm_finetuning_serving/data_processing/sft_dataset.jsonl'
    samples=read_jsonl(sft_path)
    questions=json.loads((ROOT/'tests/benchmarks/benchmark_150_questions.json').read_text())
    tests=(BASE/'tests_final.log').read_text()
    test_result=re.search(r'\d+ passed[^\n]*',tests)
    if not test_result or re.search(r'\d+ failed|ERROR|FAILURES',tests):raise ValueError('Final successful test result missing')
    baseline=json.loads((BASE/'baseline_hashes.json').read_text())
    changes=[]
    archive=BASE/'baseline_before_fixes.tar.gz'
    with tarfile.open(archive) as tar:
        names={m.name:m for m in tar.getmembers() if m.isfile()}
        for filename,expected in baseline.items():
            member=names.get(filename)
            if member is None:raise ValueError('Missing backup member '+filename)
            if hashlib.sha256(tar.extractfile(member).read()).hexdigest()!=expected:
                raise ValueError('Changed baseline backup '+filename)
            path=ROOT/filename
            current=sha(path) if path.exists() else None
            changes.append({'file':filename,'before_sha256':expected,'after_sha256':current,'changed':current!=expected})
        before=json.loads(tar.extractfile('tests/benchmarks/benchmark_150_questions.json').read())
    benchmark_changes=[{'id':q['id'],'before':old,'after':q} for old,q in zip(before,questions) if old!=q]
    (BASE/'benchmark_source_changes.json').write_text(json.dumps(benchmark_changes,ensure_ascii=False,indent=2)+'\n')
    (BASE/'before_after_hashes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
    findings=json.loads((DATA/'audit/legal_dataset_audit_findings.json').read_text())
    resolutions=[]
    temporal=set(range(13,23))|{32}
    for f in findings:
        n=int(f['finding_id'].split('-')[1])
        status='MITIGATED_SNAPSHOT_ONLY' if n in temporal else 'FIXED_TECHNICAL_SCOPE'
        resolutions.append({'finding_id':f['finding_id'],'severity':f['severity'],'status':status,
            'original_finding_preserved':True,
            'evidence':'validation.json; source_extraction_manifest.json; current corpus and regression tests',
            'remaining':'Complete historical transitions/consolidation and independent expert review remain outside this original-snapshot dataset.' if n in temporal else 'No independent legal expert certification asserted.'})
    (BASE/'finding_resolutions.json').write_text(json.dumps(resolutions,ensure_ascii=False,indent=2)+'\n')
    output_paths=[DATA/'law_metadata.json',DATA/'01_raw/manifest.csv',DATA/'validation/expected_articles.json',
        DATA/'02_cleaned/parsed_legal_articles.jsonl',DATA/'02_cleaned/parsed_legal_supplements.jsonl',
        DATA/'03_chunks/legal_chunks.jsonl',sft_path,ROOT/'tests/benchmarks/benchmark_150_questions.json']
    output_paths += [ROOT/m['file_raw_path'] for m in metadata]
    manifest={'baseline_archive_sha256':sha(archive),'baseline_files_verified':len(baseline),
        'outputs':{str(p.relative_to(ROOT)):sha(p) for p in output_paths},
        'implementation_sha256':{str(p.relative_to(ROOT)):sha(p) for p in (ROOT/'data_pipeline/utils').glob('*.py')},
        'validation':validation,'tests':test_result[0]}
    (BASE/'remediation_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    rows=[]
    for m in metadata:
        aa=[r for r in articles if r['law_id']==m['document_number']]
        ss=[r for r in supplements if r['law_id']==m['document_number']]
        rows.append(f"| {m['document_number']} | {len(aa)} | {len(ss)} | {m['status']} | [Nguồn]({m['source_url']}) |")
    resolution_rows='\n'.join(f"| {r['finding_id']} | {r['severity']} | {r['status']} |" for r in resolutions)
    mean=sum(c['token_count'] for c in chunks)/len(chunks)
    report=f'''# Khắc phục corpus pháp luật đến Task 5.3 — 26/10/2026

Đã thay dữ liệu nguồn của 15 văn bản bằng trích xuất từ tệp được công bố trên cổng chính thức, sửa parser/export/chunking và tái sinh benchmark 150 câu cùng SFT 2.500 mẫu. Các bản gốc được giữ theo thời điểm; chưa xây dựng corpus hợp nhất hay chứng nhận áp dụng pháp luật hiện hành.

| Chỉ tiêu | Trước sửa | Sau sửa |
|---|---:|---:|
| Văn bản trong phạm vi | 15 | {len(metadata)} |
| Bản ghi Điều | 1.502 | {len(articles):,} |
| Phụ lục không có cấu trúc Điều được xuất riêng | 0 | {len(supplements)} |
| Chunk | 1.825 | {len(chunks):,} |
| Benchmark | 150 | {len(questions)} |
| SFT | 2.500 | {len(samples):,} |
| Kiểm thử offline | 190 | {test_result[0]} |

Số Điều sau sửa: 1.462 Điều thân + 45 Điều quy chế TT08/TT10 + 18 Điều hợp đồng/biểu mẫu NĐ145. Các Điều biểu mẫu không được dùng làm mẫu SFT về quy tắc pháp luật. 20 khối phụ lục gồm NĐ145 (6), NĐ74 (1), NĐ38 (1), TT10 (1), NĐ81 (10), QĐ2699 (1). Khối phụ lục NĐ145 cố ý giữ cả biểu mẫu, có thể trùng nội dung với phần chiếu Điều; source_record_id phân biệt rõ.

## Bốn lỗi nghiêm trọng

- TT08: bỏ bản nguồn bốn Điều viết sẵn; phục hồi 3 Điều Thông tư và 22 Điều Quy chế. Giới hạn đăng ký nằm ở khoản 4 Điều 7 Quy chế, có đúng 2/3 và 3/2; không còn mức 10/30 tín chỉ tự tạo. Văn bản đính chính 2684/BGDĐT-GDĐH được lưu bằng quan hệ riêng, không âm thầm sửa bản gốc.
- QĐ2699: phục hồi 4 Điều và 126 hàng phụ lục từ bản PDF Bộ Công Thương, có ghi trang cho từng hàng. Không gắn điều kiện thuê trọ vào Điều 1. Benchmark giá điện dẫn phụ lục mục 4.1 và Điều 1 về VAT.
- Luật Nhà ở, Điều 2: đủ khoản 1–24; nội dung Phần sở hữu được giữ trong khoản, không biến thành node PART.
- NĐ81, Điều 20: đủ khoản 1–11, phần cuối khoản 2 b, ngoại lệ và mức hỗ trợ. Full content và các khoản đều khớp đoạn nguồn có thứ tự.

## Các lỗi khác đã xử lý

Phụ lục thiếu được thu lại và xuất với record_type=annex. TT10 giữ 27 hàng vi phạm, đủ 7 cột và phần hàng 24 tiếp sang trang sau. Chuỗi ký tự bảng lương NĐ74 được đối chiếu với Word gốc rồi chỉ phục hồi khoảng trắng/hàng/cột. Bản HTML cổng nguồn lặp câu cuối Điều 5 NĐ74; bản Word và PDF trang 4 cho thấy chỉ một lần, bản làm việc theo Word.

Đã sửa lọc chữ ký xóa nhầm phụ lục khi bảng dài nằm trong ít dòng, nối thẻ br làm dính Chương II với tên chương, xử lý nhãn điểm a1/c1, tiêu đề và số Điều metadata sai. Dữ liệu có source_record_id, document_component_id, template_id khi phù hợp, URL, SHA-256 tệp gốc và raw, source_span và source_char_span. Hai script nhập dữ liệu cũ đã bị chặn để không ghi đè bằng literal/cache chưa xác minh.

## Nguồn và phạm vi

| Văn bản | Điều | Khối phụ lục riêng | Trạng thái khai báo có đối chiếu | Trang nguồn |
|---|---:|---:|---|---|
{chr(10).join(rows)}

Nguồn HTML được kiểm tra bảo toàn ký tự không phải khoảng trắng theo thứ tự. DOC được chuyển bằng textutil trên macOS và đọc XML; bảng chỉ phục hồi khi chuỗi ký tự khớp hoàn toàn. TT08/TT10 dùng lớp chữ PDF; nội dung chạy trang bị loại có nhật ký. QĐ2699 là chép đối chiếu bằng mắt của agent từ PDF scan, chưa có nhập kép/chuyên gia độc lập. Tệp do cổng chính thức lưu trữ có thể chứa watermark bên thứ ba; không khẳng định đã xác thực chữ ký số hoặc xuất xứ biên tập từ hosting/hash.

## Kiểm định và tái lập

validate_official_corpus.py kiểm tra hash tệp nguồn bất biến, raw đã trích xuất, từng đoạn nguồn của 1.545 bản ghi Điều/phụ lục và toàn bộ {len(chunks):,} chunk. Chuỗi chunk liên tiếp phải phủ đầy đủ nội dung, đúng thứ tự và không thêm/xóa ký tự ngoài chuẩn hóa khoảng trắng đầu/cuối. Không có danh sách ngoại lệ cho ba Điều dài như kiểm thử cũ. Token thực đo bằng BAAI/bge-m3: trung bình {mean:.1f}, lớn nhất {max(c['token_count'] for c in chunks)}, không dùng ước lượng trong export chính thức.

Benchmark giữ 50 câu/domain, 20 direct + 20 scenario + 10 negative/domain; mọi câu giữ needs_review. SFT dùng seed 42, đủ 2.500 mẫu, validator đọc lại đạt 2.500/2.500; source_status.legal_validity vẫn là not_independently_verified. Không mặc định mỗi văn bản đều phải góp mẫu, không nhân bản để bù số lượng.

```sh
python data_pipeline/utils/rebuild_verified_corpus.py --promote
python data_pipeline/utils/remediate_corpus.py
python data_pipeline/utils/export_chunks.py
python data_pipeline/utils/validate_official_corpus.py
python data_pipeline/utils/refresh_benchmark_sources.py
python tests/benchmarks/generate_benchmark_150.py
python -m tests.benchmarks.audit_benchmark_150
python llm_finetuning_serving/data_processing/create_sft_dataset.py --strict
python llm_finetuning_serving/data_processing/validate_sft_dataset.py --strict
python data_pipeline/src/analyze_chunk_token_distribution.py
python -m pytest tests --ignore=tests/test_llm_connection.py --ignore=tests/test_database_health.py -q
```

Tệp nguồn đã tải nằm trong data_pipeline/data/audit/remediation_20261026/official; yêu cầu requests, BeautifulSoup, PyMuPDF và tokenizer trong data_pipeline/requirements.txt. textutil cần macOS. Không dùng OCR làm bản xác nhận nguồn tự động.

## Đối chiếu 37 phát hiện ban đầu

FIXED_TECHNICAL_SCOPE là đã sửa lỗi trong corpus/pipeline bằng chứng kèm theo; không phải chuyên gia xác nhận luật. MITIGATED_SNAPSHOT_ONLY là đã sửa trạng thái, quan hệ phiên bản và chặn nhãn current-law; chưa hoàn tất hợp nhất, điều khoản chuyển tiếp hoặc lọc RAG theo ngày.

| Phát hiện | Mức | Kết quả |
|---|---|---|
{resolution_rows}

## Bảo toàn và giới hạn còn lại

Bản trước sửa: baseline_before_fixes.tar.gz, đã đọc lại và kiểm hash đủ {len(baseline)} tệp. Hash archive: `{sha(archive)}`. Audit cũ và 37 phát hiện được giữ nguyên; before_after_hashes.json ghi thay đổi chủ động, remediation_manifest.json ghi hash đầu ra mới. Chứng cứ trước sửa không bị viết lại để giả lập lịch sử tải.

Kết quả {test_result[0]} không đồng nghĩa đúng pháp luật 100%. Cần thẩm định pháp lý độc lập và nhập kép bản scan QĐ2699 trước chứng nhận nghiên cứu về độ chính xác pháp lý; phải kiểm tra chuỗi sửa đổi/chuyển tiếp và luật mới trước dùng tư vấn hiện hành. Riêng Luật34 có khác biệt giữa nhãn còn hiệu lực của cổng và quan hệ thay khung Luật125; hệ thống giữ hai chứng cứ và không xác nhận tự động. Công việc hoàn thành trong phạm vi tái dựng dữ liệu, benchmark và script SFT đến 5.3; không thực hiện train, chia tập 5.5 hoặc nạp/deploy hệ thống.
'''
    (ROOT/'docs/legal_dataset_remediation_report.md').write_text(report)
    print('Wrote remediation report; verified backup',len(baseline),'files;',test_result[0])


if __name__=='__main__':main()
