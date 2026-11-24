"""Fresh-only addendum: compare v1 hashes using v1's actual JSON-string contract.

The first-pass report compared JSON-string SHA to raw UTF-8 SHA. Those are
different hash domains, not altered sources. Keep that first pass immutable;
publish explicitly superseding, independently reconciled leakage artifacts.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import hashlib
import json
import unicodedata
from prepare_review import ROOT,BASE,DOCS,body,fresh_write,legacy_report


def v1_digest(text):
    normalized=unicodedata.normalize('NFC',text).strip()
    encoded=json.dumps(normalized,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(encoded).hexdigest()


def prepare():
    old=json.loads((ROOT/BASE/'legacy_benchmark_leakage_audit.json').read_text())
    sources={r['record_id']:r for n in ['parsed_legal_articles','parsed_legal_supplements']
             for l in (ROOT/f'data_pipeline/data/02_cleaned/{n}.jsonl').read_text().splitlines() if l.strip() for r in [json.loads(l)]}
    checks=[];mismatches=[];counts={}
    for split,name in [('train','sft_train'),('validation','sft_val')]:
        rows=[json.loads(l) for l in (ROOT/f'llm_finetuning_serving/data_processing/{name}.jsonl').read_text().splitlines()]
        verified=0
        for i,r in enumerate(rows):
            rid=r['metadata']['source_record_id'];text=sources[rid]['full_content'];expected=v1_digest(text)
            valid=r['metadata']['source_content_sha256']==expected
            row={'split':split,'row':i+1,'sample_id':r['metadata']['sample_id'],'source_record_id':rid,
                 'declared_v1_json_string_sha256':r['metadata']['source_content_sha256'],
                 'recomputed_v1_json_string_sha256':expected,'raw_utf8_sha256':hashlib.sha256(text.encode()).hexdigest(),
                 'verified':valid}
            checks.append(row);verified+=valid
            if not valid:mismatches.append(row)
        counts[split]={'total':len(rows),'source_fingerprints_verified':verified}
    if mismatches:raise ValueError('ACTUAL_V1_SOURCE_FINGERPRINT_MISMATCH_STOP')
    corrected=dict(old)
    corrected['raw_vs_json_hash_scope_differences']=corrected.pop('source_fingerprint_mismatches')
    corrected['source_fingerprint_mismatches']=mismatches
    corrected['source_fingerprint_verification']={'counts':counts,'actual_mismatches':0,'checks':checks,
        'contract_source':'llm_finetuning_serving/data_processing/create_sft_dataset.py:40-52,336',
        'v1_hash_contract':'SHA256(canonical JSON serialization of NFC.strip full_content string); ensure_ascii=False, separators=(comma,colon), sort_keys=True',
        'evidence_hash_contract':'SHA256(raw UTF-8 full_content)',
        'same_hash_domain_required':True}
    corrected['supersedes']={'path':BASE+'/legacy_benchmark_leakage_audit.json',
                            'sha256':hashlib.sha256((ROOT/BASE/'legacy_benchmark_leakage_audit.json').read_bytes()).hexdigest(),
                            'reason':'Correct hash-domain comparison; first-pass scope differences are not source corruption.'}
    paths={BASE+'/legacy_benchmark_leakage_audit_verified.json':body(corrected),
           DOCS+'/legacy_benchmark_leakage_report_verified.md':body(legacy_report(corrected)+
             '\n## Đính chính phạm vi fingerprint\n\nBản này thay thế phần fingerprint của first-pass report. '
             'Generator v1 hash canonical JSON của chuỗi NFC.strip; evidence hash UTF-8 nguyên văn. '
             'Đối chiếu đúng contract: 2.158/2.158 train và 294/294 validation hợp lệ, 0 integrity mismatch. '
             '2.452 raw-vs-JSON differences trong first pass là khác miền hash, không phải lỗi dataset. '
             'Giữ first pass nguyên vẹn để truy vết; không sử dụng trường mismatches ở đó như số lỗi.\n')}
    return corrected,paths


if __name__=='__main__':
    corrected,outputs=prepare()
    from prepare_review import baseline_preflight
    baseline_preflight(ROOT,list(outputs))
    for path,data in outputs.items():fresh_write(path,data)
    print(json.dumps({'success':True,'counts':corrected['source_fingerprint_verification']['counts'],
                      'actual_mismatches':0,'fresh_artifacts':list(outputs)},indent=2))
