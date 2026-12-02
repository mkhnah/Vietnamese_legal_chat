"""Canonical source exposure overlay, retaining training/validation and history distinctions."""
from collections import defaultdict,Counter
from .common import *
def run():
    c=load_contract();base=ROOT/'llm_finetuning_serving/data_processing';exposure=defaultdict(lambda:defaultdict(list));unmapped=[];hashmismatch=[]
    names=['sft_dataset.jsonl','sft_dataset_clean.jsonl','sft_train.jsonl','sft_val.jsonl']
    for name in names:
        for i,r in enumerate(lines(base/name),1):
            m=r.get('metadata',{});sid=m.get('source_record_id');binding={'sample_id':m.get('sample_id'),'line':i,'source_content_sha256':m.get('source_content_sha256')}
            if sid not in c['sources']:unmapped.append({'file':name,'source_id':sid,**binding});continue
            exposure[sid][name].append(binding)
            if m.get('source_content_sha256') and m['source_content_sha256']!=digest(c['sources'][sid]['text']):hashmismatch.append({'source_id':sid,'file':name,**binding})
    rows=[]
    reserved={s['source_reservation']['source_id'] for s in read(DATA/'benchmark_authoring_queue.json')['slots'] if s['source_reservation']}
    for frame in lines(DATA/'source_sampling_frame.jsonl'):
        sid=frame['source_id'];seen=exposure[sid]
        rows.append({'source_id':sid,'source_hash':frame['source_hash'],'legacy_json_string_content_digest':digest(c['sources'][sid]['text']),'domain':frame['domain'],'document_family':frame['document_family'],'reserved_benchmark':sid in reserved,'legacy_sft_records':dict(seen),'legacy_training_source_exposed':bool(seen.get('sft_train.jsonl')),'legacy_validation_source_exposed':bool(seen.get('sft_val.jsonl')),'historical_sft_data_present':bool(seen),'dev_model_input_exposed':frame['dev_model_input_exposed'],'source_unseen_under_known_legacy_train_and_dev_input':not seen.get('sft_train.jsonl') and not frame['dev_model_input_exposed'],'interpretation':'Source availability/exposure only; not question leakage, not evidence that this unadapted base was trained on project SFTv1. External old adapter provenance unverified.'})
    write(DATA/'source_legacy_exposure.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    result={'sources':1540,'legacy_train_exposed_sources':sum(r['legacy_training_source_exposed'] for r in rows),'legacy_val_exposed_sources':sum(r['legacy_validation_source_exposed'] for r in rows),'reserved180_legacy_train_exposed':sum(r['reserved_benchmark'] and r['legacy_training_source_exposed'] for r in rows),'reserved180_legacy_val_exposed':sum(r['reserved_benchmark'] and r['legacy_validation_source_exposed'] for r in rows),'reserved180_known_train_and_dev_unseen':sum(r['reserved_benchmark'] and r['source_unseen_under_known_legacy_train_and_dev_input'] for r in rows),'reserved180_without_any_legacy_sft_data':sum(r['reserved_benchmark'] and not r['historical_sft_data_present'] for r in rows),'legacy_hash_method':'SHA256 canonical JSON-string of source text; canonical contract source_hash is SHA256 raw UTF8 text. Both recomputed from pinned text, not treated as interchangeable.','unmapped_legacy_rows':len(unmapped),'metadata_source_hash_mismatch_rows':len(hashmismatch),'unmapped_details':unmapped,'hash_mismatch_details':hashmismatch,'source_frame_sha256':sha(DATA/'source_sampling_frame.jsonl'),'overlay_sha256':sha(DATA/'source_legacy_exposure.jsonl'),'question_independence':'NOT_ESTABLISHED','pretraining_exposure':'UNKNOWN','project_legacy_adapter_used_in_base633b':False}
    publish(DOCS/'source_exposure_summary.json',result);print(canonical({k:v for k,v in result.items() if not isinstance(v,list)}).decode())
if __name__=='__main__':run()
