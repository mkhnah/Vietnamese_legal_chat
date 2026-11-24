"""Task 6.28A: candidate contracts, immutable inputs, no implicit human trust."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import os
from pathlib import Path
from data_pipeline.schemas.legal_evidence_v2 import (
    ROOT, SCOPES, TAGS, PROJECTION_NAMES, artifact_bytes, content_sha, fingerprint,
    file_reference, baseline_preflight, checked_path, safe_relative, check_v2_output,
    load_context as load_evidence_context, load_annotations, read_json, read_jsonl, digest_artifacts,
    paths as evidence_paths,
)
from data_pipeline.utils.validate_legal_evidence_v2 import read_evidence_bundle, validate_evidence

VERSION = 'task628a-gold-candidates-1'
BASE = 'data_pipeline/data/v2/gold/task628a'
DOCS = 'docs/task73_remediation/v2/task628a'
STATUSES = ('DRAFT','AI_PROPOSED','SOURCE_CHECKED','HUMAN_REVIEWED','EXPERT_APPROVED','REJECTED','NEEDS_REVIEW')
VERDICTS = ('SUPPORTED','CONTRADICTED','PARTIALLY_SUPPORTED','UNSUPPORTED','UNKNOWN')
APPROVED = {'HUMAN_REVIEWED','EXPERT_APPROVED'}
TRAIN = 'llm_finetuning_serving/data_processing/sft_train.jsonl'
VAL = 'llm_finetuning_serving/data_processing/sft_val.jsonl'
OLD_BENCH = 'tests/benchmarks/benchmark_150_questions.json'
NAMES = ('gold_annotation_schema.json','annotation_candidates.jsonl','proposition_candidates.jsonl',
         'claim_review_candidates.jsonl','conclusion_review_candidates.jsonl','reviewer_queue.json',
         'reviewer_registry.json','benchmark_candidates.jsonl','benchmark_manifest.json','leakage_report.json',
         'quality_gate_report.json','annotation_manifest.json','independent_validation_report.json')
EVIDENCE_PINS = {'approved-only':'db3bdb09cbc3133b9c5b39920ab40eeb25ccf5b75b719b35a78a0b034e89cc82',
                 'audit-all':'cbf9af4b4994c67d75fc407290e1b9035d3b3623259aecc780ba58958c3d3f91'}


def object_schema(properties):
    return {'type':'object','properties':properties,'required':list(properties),'additionalProperties':False}


def array_schema(items, unique=False):
    result={'type':'array','items':items}
    if unique: result['uniqueItems']=True
    return result


STRING={'type':'string','minLength':1}
NULL_STRING={'type':['string','null']}
BOOL={'type':'boolean'}
SPAN=object_schema({'start':{'type':'integer','minimum':0},'end':{'type':'integer','minimum':1},
                    'unit':{'enum':['unicode_codepoint']},'end_exclusive':{'const':True}})
REVIEW=object_schema({'origin':{'enum':['AI_PROPOSAL']},'actor':{'const':'Codex'},
                      'source_verification':{'enum':['SOURCE_CHECKED','PENDING']},
                      'approval_receipts':array_schema({'type':'object'})})
FIELD={**object_schema({'text':STRING,'source_span':SPAN,'review_status':{'enum':list(STATUSES)}}),'type':['object','null']}
ANNOTATION_SCHEMA=object_schema({
    'annotation_id':STRING,'question_id':STRING,'question_text':STRING,'question_hash':STRING,
    'question_types':array_schema({'enum':sorted(SCOPES)},True),'source_record_ids':array_schema(STRING,True),
    'source_fingerprints':{'type':'object'},'required_evidence_ids':array_schema(STRING,True),
    'required_propositions':array_schema(STRING,True),'proposition_fingerprints':{'type':'object'},
    'optional_evidence_ids':array_schema(STRING,True),'excluded_evidence_ids':array_schema(STRING,True),
    'dependency_relations':array_schema(object_schema({'from':STRING,'to':STRING,'relation':{'enum':['REQUIRES','EXCEPTS','LIMITS','CONTEXT']},'review_status':{'enum':list(STATUSES)}})),
    'scope_definition':object_schema({'description':STRING,'denominator_complete':BOOL,'required_set_verified_by_human':BOOL,
                                      'unresolved_dependencies':array_schema(STRING)}),
    'answer_claims':array_schema(STRING,True),'claim_fingerprints':{'type':'object'},
    'conclusion_requirements':array_schema(object_schema({'requirement_id':STRING,'description':STRING,
                                                         'proposition_ids':array_schema(STRING,True),'review_status':{'enum':list(STATUSES)}})),
    'review_status':{'enum':list(STATUSES)},'reviewer_provenance':REVIEW,'annotation_version':STRING,
    'projection_mode':{'enum':['approved-only','audit-all']},'current_law_certified':{'const':False},
    'purpose':{'enum':['REGRESSION_REVIEW_CANDIDATE','SCOPE_REVIEW_CANDIDATE','BENCHMARK_REVIEW_CANDIDATE']},
})
PROPOSITION_SCHEMA=object_schema({
    'proposition_id':STRING,'annotation_id':STRING,'source_record_id':STRING,'evidence_id':STRING,
    'source_content_sha256':STRING,'source_span':SPAN,'text':STRING,
    'proposition_type':{'enum':sorted(TAGS|{'SUBJECT'})},'subject':FIELD,'action':FIELD,'condition':FIELD,
    'exception':FIELD,'limitation':FIELD,'dependency':array_schema(STRING,True),
    'review_status':{'enum':list(STATUSES)},'source_binding_status':{'enum':['SOURCE_CHECKED','PENDING']},
    'provenance':object_schema({'origin':{'const':'AI_PROPOSAL'},'evidence_source_location':{'type':'object'},
                                'source_record_fingerprint':STRING,'approval_receipts':array_schema({'type':'object'})}),
    'unavailable_fields':array_schema(STRING,True),
})
CLAIM_SCHEMA=object_schema({
    'claim_id':STRING,'annotation_id':STRING,'case_id':STRING,'question_id':STRING,'answer_sha256':STRING,
    'answer_span':SPAN,'claim_text':STRING,'proposition_ids':array_schema(STRING,True),
    'evidence_ids':array_schema(STRING,True),'classification':{'enum':list(VERDICTS)},
    'proposed_classification':{'enum':list(VERDICTS)},'review_status':{'enum':list(STATUSES)},
    'provenance':object_schema({'origin':{'const':'AI_PROPOSAL'},'case_input_path':STRING,
                               'approval_receipts':array_schema({'type':'object'})}),
    'reason':STRING,
})


def schema_document():
    return {'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Gold annotation candidate v2',
            **ANNOTATION_SCHEMA,'$defs':{'proposition':PROPOSITION_SCHEMA,'claim':CLAIM_SCHEMA},
            'description':'Schema validity and source checking do not authenticate legal approval.'}


def schema_errors(value, schema, path='$'):
    """Enforce the complete keyword subset used by this exported JSON Schema."""
    errors=[]
    if 'const' in schema and fingerprint(value)!=fingerprint(schema['const']): errors.append(path+':const')
    if 'enum' in schema and all(fingerprint(value)!=fingerprint(x) for x in schema['enum']): errors.append(path+':enum')
    kinds=schema.get('type'); kinds=[kinds] if isinstance(kinds,str) else kinds
    def matches(kind):
        return {'object':isinstance(value,dict),'array':isinstance(value,list),'string':isinstance(value,str),
                'integer':type(value) is int,'boolean':type(value) is bool,'null':value is None}.get(kind,False)
    if kinds and not any(matches(k) for k in kinds): return errors+[path+':type']
    if isinstance(value,str) and len(value)<schema.get('minLength',0): errors.append(path+':minLength')
    if type(value) is int and value<schema.get('minimum',value): errors.append(path+':minimum')
    if isinstance(value,dict):
        props=schema.get('properties',{})
        for key in schema.get('required',[]):
            if key not in value: errors.append(path+'.'+key+':missing')
        if schema.get('additionalProperties') is False and set(value)-set(props):errors.append(path+':additionalProperties')
        for key in set(value)&set(props):errors+=schema_errors(value[key],props[key],path+'.'+key)
    if isinstance(value,list):
        if schema.get('uniqueItems') and len({fingerprint(x) for x in value})!=len(value):errors.append(path+':duplicates')
        for i,item in enumerate(value):errors+=schema_errors(item,schema.get('items',{}),path+'['+str(i)+']')
    return errors


def approval_digest(subject):
    """Human receipts bind the complete semantic payload, not the mutable status label."""
    omitted={'review_status','reviewer_provenance','provenance','classification','reason','approval_receipts',
             'facets','semantic_coverage','training_eligible'}
    return fingerprint({k:v for k,v in subject.items() if k not in omitted})


def span_matches(text,span,quote):
    return (isinstance(span,dict) and type(span.get('start')) is int and type(span.get('end')) is int
            and 0<=span['start']<span['end']<=len(text) and span.get('unit')=='unicode_codepoint'
            and span.get('end_exclusive') is True and text[span['start']:span['end']]==quote)


def load_context(root=ROOT):
    c=load_annotations(load_evidence_context(root)); refs={r['path']:r for r in c['input_references']}
    c['evidence_bundles']={}
    for mode,sha in EVIDENCE_PINS.items():
        p=evidence_paths(mode)['evidence_manifest.json']
        if file_reference(c['root'],p)['sha256']!=sha:raise ValueError('untrusted_evidence_manifest:'+mode)
        b,h=read_evidence_bundle(c['root'],mode);report=validate_evidence(c,b,mode,raw_hashes=h)
        if not report['success']:raise ValueError('evidence_preflight_failed:'+str(report['errors']))
        c['evidence_bundles'][mode]=b
        for p in evidence_paths(mode).values():refs[p]=file_reference(c['root'],p)
    c['units']={u['evidence_id']:u for u in c['evidence_bundles']['approved-only']['evidence_units.jsonl']}
    c['sources']={r['record_id']:r for r in c['records']}
    c['train']=read_jsonl(c['root'],TRAIN);c['val']=read_jsonl(c['root'],VAL);c['old_benchmark']=read_json(c['root'],OLD_BENCH)
    for p in (TRAIN,VAL,OLD_BENCH):refs[p]=file_reference(c['root'],p)
    c['input_references']=[refs[p] for p in sorted(refs)]
    return c


def paths():return {n:BASE+'/'+n for n in NAMES}


def fresh_write(root,relative,body):
    root=Path(root).resolve(strict=True);safe_relative(relative)
    if not any(relative.startswith(p+'/') for p in (BASE,DOCS)):raise ValueError('outside_task628a_namespace')
    manifest,_=baseline_preflight(root,[relative]);check_v2_output(root,relative,manifest['artifacts'])
    parent=os.open(root,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        parts=relative.split('/')
        for part in parts[:-1]:
            try:os.mkdir(part,dir_fd=parent)
            except FileExistsError:pass
            child=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent);os.close(parent);parent=child
        fd=os.open(parts[-1],os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o644,dir_fd=parent)
        with os.fdopen(fd,'wb') as stream:stream.write(body);stream.flush();os.fsync(stream.fileno())
    finally:os.close(parent)
