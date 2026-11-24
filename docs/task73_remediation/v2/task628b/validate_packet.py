"""Independent read-only checks for 6.28B artifacts and immutable source bindings."""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT))
import argparse
import hashlib
import json
from collections import Counter
from data_pipeline.schemas.gold_annotation_v2 import span_matches, content_sha

BASE=ROOT/'data_pipeline/data/v2/gold/task628b'
OLD=ROOT/'data_pipeline/data/v2/gold/task628a'


def readl(path):return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
def readj(path):return json.loads(path.read_text())


def validate(audit, props, atoms, holdout, pilot, legacy, cases, sources, evidence, old_props):
    errors=[]
    def require(value,label):
        if not value:errors.append(label)
    require(len(audit['annotations'])==10,'annotation_count')
    require(len(props)==32,'proposition_count')
    require(len(audit['claim_segmentation_audit'])==54,'claim_count')
    require(len(audit['conclusion_audit'])==21,'conclusion_count')
    original_props={p['proposition_id']:p for p in old_props}
    for p in props:
        require(p['original']==original_props.get(p['proposition_id']),'proposition_original_binding')
        r=p['original'];require(span_matches(sources[r['source_record_id']]['full_content'],r['source_span'],r['text']),'source_span')
        require(p['human_decision'] is None and not p['approval_receipts'],'proposition_fake_approval')
    parents={r['claim_id']:r for r in audit['claim_segmentation_audit']}
    ids={r['atomic_claim_id'] for r in atoms}
    require(len(ids)==len(atoms),'duplicate_atomic_id')
    for atom in atoms:
        answer=cases[atom['case_id']]['answer'];par=parents[atom['parent_claim_id']]
        require(atom['answer_sha256']==content_sha(answer),'answer_sha')
        require(span_matches(answer,atom['answer_span'],atom['claim_text']),'answer_span')
        require(span_matches(answer,atom['context_answer_span'],atom['context_text']),'context_span')
        require(atom['context_answer_span']==par['original_answer_span'],'parent_context')
        require(atom['context_answer_span']['start']<=atom['answer_span']['start']<atom['answer_span']['end']<=atom['context_answer_span']['end'],'atom_containment')
        require(set(atom['proposed_proposition_references'])<=set(original_props),'proposition_links')
        require(set(atom['source_evidence_references'])<=set(evidence),'evidence_links')
        require(set(atom['context_dependencies'])<=ids,'atomic_dependencies')
        require(atom['classification']=='UNKNOWN' and atom['proposed_classification']=='UNKNOWN','gold_verdict_not_allowed')
        require(atom['human_decision'] is None and not atom['approval_receipts'],'atomic_fake_approval')
    for p in parents.values():
        children=[r for r in atoms if r['parent_claim_id']==p['claim_id']]
        if p['category']=='Heading':require(not children,'heading_in_claim_denominator');continue
        # Atomic candidates partition every substantive parent character, including conjunctions.
        bounds=sorted((r['answer_span']['start'],r['answer_span']['end']) for r in children)
        require(bool(bounds),'unsegmented_claim')
        if bounds:
            require(bounds[0][0]==p['original_answer_span']['start'] and bounds[-1][1]==p['original_answer_span']['end'],'atomic_coverage')
            require(all(a[1]==b[0] for a,b in zip(bounds,bounds[1:])),'atomic_gap_or_overlap')
    for a in audit['annotations']:
        require(a['human_decision'] is None and not a['denominator_verified_by_human'],'annotation_approval')
        for src in a['source_records']:
            require(src['full_content']==sources[src['source_record_id']]['full_content'],'annotation_source')
            require(src['source_sha256']==content_sha(src['full_content']),'annotation_source_sha')
    for conclusion in audit['conclusion_audit']:
        require(len(conclusion['checklist'])==6 and all(r['human_decision'] is None for r in conclusion['checklist']),'conclusion_checklist')
        require(conclusion['classification']=='UNKNOWN' and not conclusion['training_eligible'],'conclusion_gate')
    reserved=set(holdout['reserved_source_ids']);occupied=set(holdout['previous_628a_draft_source_ids'])
    for ids_ in holdout['inventories'].values():occupied.update(ids_)
    require(not occupied&reserved,'reservation_exposure')
    require(not set(holdout['content_alias_closure_additional_sources'])&reserved,'reservation_alias')
    require(len(pilot)<=24 and len({r['benchmark_id'] for r in pilot})==len(pilot),'pilot_count_or_ids')
    for row in pilot:
        require(set(row['source_record_ids'])<=reserved,'pilot_unreserved_source')
        require(row['answer'] is None and row['review_status']=='DRAFT' and not row['approval_receipts'],'pilot_not_draft')
        require(row['current_law_certification'] is False,'current_law_claim')
        for e in row['required_evidence_candidates']:
            require(e in evidence and evidence[e]['source_record_id'] in row['source_record_ids'],'pilot_evidence_source')
        for p in row['proposed_propositions']:
            require(span_matches(sources[p['source_record_id']]['full_content'],p['source_span'],p['text']),'pilot_proposition_span')
    require(len(legacy['source_links'])==legacy['overlapping_source_records']==63,'legacy_63')
    affected={i for r in legacy['source_links'] for i in r['benchmark_question_ids']}
    require(len(affected)==legacy['affected_benchmark_questions'],'legacy_question_reconciliation')
    for split,key in [('train','related_train_samples'),('validation','related_validation_samples')]:
        ids_={i for r in legacy['source_links'] for i in r[split+'_sample_ids']}
        require(len(ids_)==legacy[key],'legacy_sample_reconciliation_'+split)
    return errors


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--reproduce',action='store_true');args=parser.parse_args()
    manifest=readj(BASE/'task628b_manifest.json');errors=[]
    for ref in manifest['input_references']:
        if hashlib.sha256((ROOT/ref['path']).read_bytes()).hexdigest()!=ref['sha256']:errors.append('changed_input:'+ref['path'])
    for path,sha in manifest['artifact_sha256'].items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=sha:errors.append('changed_artifact:'+path)
    cases={r['case_id']:r for r in readl(ROOT/'data_pipeline/data/v2/evidence/task628/regression_cases.jsonl')}
    sources={r['record_id']:r for name in ['parsed_legal_articles','parsed_legal_supplements']
             for r in readl(ROOT/f'data_pipeline/data/02_cleaned/{name}.jsonl')}
    evidence={r['evidence_id']:r for r in readl(ROOT/'data_pipeline/data/v2/evidence/task628/approved_only/evidence_units.jsonl')}
    audit=readj(BASE/'gold_content_audit.json');legacy=readj(BASE/'legacy_benchmark_leakage_audit.json')
    props=readl(BASE/'proposition_review_candidates.jsonl');atoms=readl(BASE/'atomic_claim_candidates.jsonl')
    holdout=readj(BASE/'holdout_source_reservation.json');pilot=readl(BASE/'pilot_benchmark_candidates.jsonl')
    errors+=validate(audit,props,atoms,holdout,pilot,legacy,cases,sources,evidence,readl(OLD/'proposition_candidates.jsonl'))
    gate=readj(OLD/'quality_gate_report.json')
    if gate['training_export_allowed'] or gate['gold_data_ready']:errors.append('old_gate_opened')
    # Independently recompute source→benchmark/sample distinct counts, rather than trusting summary fields.
    train=readl(ROOT/'llm_finetuning_serving/data_processing/sft_train.jsonl');val=readl(ROOT/'llm_finetuning_serving/data_processing/sft_val.jsonl')
    bench=readj(ROOT/'tests/benchmarks/benchmark_150_questions.json')
    sids={r['metadata']['source_record_id'] for r in train+val}
    bids={r['source_record_id'] for q in bench for r in q['ground_truth_articles']}
    if sids&bids!={r['source_record_id'] for r in legacy['source_links']}:errors.append('legacy_source_recomputation')
    expected=sum(bool({r['source_record_id'] for r in q['ground_truth_articles']}&sids) for q in bench)
    if expected!=legacy['affected_benchmark_questions']:errors.append('legacy_question_recomputation')
    reproduced=None
    if args.reproduce:
        import prepare_review
        outputs=prepare_review.build()
        reproduced=all((ROOT/p).read_bytes()==b for p,b in outputs.items())
        if not reproduced:errors.append('reproduction_mismatch')
    result={'success':not errors,'errors':errors,'counts':audit['counts'],'pilot_distribution':dict(Counter(p['primary_question_type'] for p in pilot)),
            'input_hashes_checked':len(manifest['input_references']),'artifact_hashes_checked':len(manifest['artifact_sha256']),
            'byte_identical_reproduction':reproduced,'training_export_allowed':False,'gold_data_ready':False}
    print(json.dumps(result,ensure_ascii=False,indent=2));return int(bool(errors))


if __name__=='__main__':raise SystemExit(main())
