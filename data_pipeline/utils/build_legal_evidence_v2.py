#!/usr/bin/env python3
"""Opt-in, fresh-only evidence audit artifacts. No SFT, model or service calls."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
import argparse
import json
from data_pipeline.schemas.legal_evidence_v2 import (
    VERSION, MODES, PROJECTION_NAMES, paths, load_context, load_annotations, artifact_bytes,
    digest_artifacts, fresh_write, file_reference, baseline_preflight,
)
from data_pipeline.utils.extract_legal_evidence_v2 import extract_all
from data_pipeline.utils.map_question_evidence_v2 import annotate_tags, map_question
from data_pipeline.utils.evaluate_legal_coverage_v2 import evaluate_coverage
from data_pipeline.utils.validate_legal_evidence_v2 import validate_evidence


def build_bundle(context,mode):
    units,queue,mapping=extract_all(context,mode)
    annotate_tags(units,context['gold'])
    questions=[map_question(q,units,context['gold']) for q in context['gold']['questions']]
    by_question={q['question_id']:q for q in questions}
    trusted=[c['answer_review'] for c in context['cases'] if c.get('answer_review')]
    results=[evaluate_coverage(c,by_question[c['question_id']],units,trusted) for c in context['cases']]
    queue += [{'question_id':q['question_id'],'reason':'required_evidence_denominator_unknown'} for q in questions if q['required_set_status']!='VERIFIED']
    queue += [{'case_id':r['case_id'],'reason':'answer_requires_review_or_has_verified_omission'} for r in results if r['review_status']!='PASS']
    bundle={'evidence_units.jsonl':units,'source_mapping.json':{'mode':mode,'records':mapping},
            'question_evidence_mapping.jsonl':questions,'coverage_results.jsonl':results,
            'evidence_review_queue.json':{'mode':mode,'records':queue,'semantic_coverage':'PARTIAL','current_law_independently_verified':False}}
    manifest={'version':VERSION,'mode':mode,'usage_policy':'APPROVED_SNAPSHOT_IDENTITY_ONLY' if mode=='approved-only' else 'AUDIT_ONLY_NOT_FOR_TRAINING',
              'source_records':len(context['projections'][mode][PROJECTION_NAMES[mode]]),'evidence_units':len(units),
              'input_references':context['input_references'],'training_ready':False,'artifact_sha256':digest_artifacts(bundle)}
    bundle['evidence_manifest.json']=manifest
    report=validate_evidence(context,bundle,mode,require_report=False)
    if not report['success']:raise ValueError('independent_validation_failed:'+str(report['errors'][:20]))
    bundle['evidence_validation_report.json']=report
    manifest['artifact_sha256'].update(digest_artifacts({'evidence_validation_report.json':report}))
    if validate_evidence(context,bundle,mode)!=report:raise ValueError('unstable_validation_report')
    return bundle


def run(check_only=False,mode='both'):
    modes=list(MODES) if mode=='both' else [mode]
    outputs=[p for m in modes for p in paths(m).values()]
    baseline_preflight(ROOT,() if check_only else outputs)
    context=load_annotations(load_context(ROOT))
    bundles={m:build_bundle(context,m) for m in modes}
    if not check_only:baseline_preflight(ROOT,outputs)
    hashes={}
    for m,bundle in bundles.items():
        for name,path in paths(m).items():
            hashes[path]=digest_artifacts({name:bundle[name]})[name]
            if not check_only:fresh_write(ROOT,path,artifact_bytes(name,bundle[name]))
    for ref in context['input_references']:
        if file_reference(ROOT,ref['path'])!=ref:raise ValueError('input_changed_during_build')
    _,baseline=baseline_preflight(ROOT)
    return {'success':True,'check_only':check_only,'modes':{m:b['evidence_validation_report.json'] for m,b in bundles.items()},
            'artifact_sha256':hashes,'v1_local_integrity_verified':baseline['local_integrity_verified']}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check-only',action='store_true');p.add_argument('--mode',choices=[*MODES,'both'],default='both');a=p.parse_args(argv)
    try:print(json.dumps(run(a.check_only,a.mode),ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,KeyError,TypeError) as e:print(json.dumps({'success':False,'error':str(e)},ensure_ascii=False));return 1


if __name__=='__main__':raise SystemExit(main())
