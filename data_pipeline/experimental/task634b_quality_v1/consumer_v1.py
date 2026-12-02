"""Versioned consumer v1. Original read/validate logic retained; signed exact-inventory preflight only."""
from data_pipeline.schemas.corpus_projection_v2 import *
from data_pipeline.schemas.corpus_projection_v2 import mode_paths as projection_paths
from data_pipeline.schemas.legal_evidence_v2 import PINNED_PROJECTION_MANIFESTS,load_annotations,paths as evidence_paths
from data_pipeline.schemas.gold_annotation_v2 import EVIDENCE_PINS,TRAIN,VAL,OLD_BENCH
from data_pipeline.utils.validate_corpus_projection_v2 import read_bundle as read_projection_bundle,validate_bundle as validate_projection_bundle
from data_pipeline.utils.validate_legal_evidence_v2 import read_evidence_bundle,validate_evidence
from data_pipeline.schemas.legal_evidence_v2 import read_jsonl
from .migration import approved_preflight

def load_inputs(root=ROOT,approval=None):
    """Only IO/preflight shared with validator. No resolution/projection logic here."""
    root = Path(root).resolve(strict=True)
    manifest, baseline = approved_preflight(root,approval)
    source = read_sources(root)
    metadata_files = {name: read_json(root, METADATA_DIR + '/' + name) for name in METADATA_NAMES}
    metadata = metadata_files['law_metadata_v2.json']
    links = metadata_files['metadata_mapping_v1_v2.json']
    queue = metadata_files['metadata_review_queue.json']
    validation = validate_overlay(metadata, links, root, source, queue)
    if not validation['success'] or validation != metadata_files['metadata_validation_report.json']:
        raise ValueError('metadata_v2_validation_failed')
    records, locations = [], {}
    # Original file and line order is part of the projection contract.
    for relative in (ARTICLES, SUPPLEMENTS):
        path = checked_path(root, relative)
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip():
                raise ValueError('blank_source_line:' + relative)
            record = strict_json(line)
            records.append(record)
            locations.setdefault(record['record_id'], []).append({'path': relative, 'line': number})
    trees = {}
    references = {p: file_reference(root, p) for p in (CATALOG, ARTICLES, SUPPLEMENTS, BASELINE, EXPECTED)}
    for name in METADATA_NAMES:
        p = METADATA_DIR + '/' + name
        references[p] = file_reference(root, p)
    for document in metadata['documents']:
        legacy = document['legacy_metadata']
        p = ('data_pipeline/data/02_cleaned/parsed_trees/' + legacy['domain'] + '/'
             + Path(legacy['file_raw_path']).stem + '.json')
        trees[document['catalog_id']] = {'reference': file_reference(root, p), 'tree': read_json(root, p)}
        references[p] = trees[document['catalog_id']]['reference']
    from data_pipeline.utils.validate_official_corpus import validate_source_records
    errors = validate_source_records(records)
    if errors:
        raise ValueError('source_lineage_failed:' + json.dumps(errors, ensure_ascii=False))
    for p in {r['cleaned_source_file'] for r in records}:
        references[p] = file_reference(root, p)
    expected = read_json(root, EXPECTED)
    # Ensure IO did not observe a mixture of input snapshots.
    for p, reference in references.items():
        if file_reference(root, p) != reference:
            raise ValueError('input_changed_during_load:' + p)
    return {'root': root, 'baseline_manifest': manifest, 'baseline_result': baseline,
            'metadata': metadata, 'metadata_mapping': links, 'metadata_queue': queue,
            'records': records, 'locations': locations, 'trees': trees, 'expected': expected,
            'input_references': [references[p] for p in sorted(references)]}

def load_evidence_context(root=ROOT,approval=None):
    """Read/validate both projection modes and pin their already accepted manifests."""
    root = Path(root).resolve(strict=True)
    context = load_inputs(root,approval)
    context['projections'] = {}
    refs = {r['path']: r for r in context['input_references']}
    for mode in MODES:
        p = projection_paths(mode)['projection_manifest.json']
        if file_reference(root, p)['sha256'] != PINNED_PROJECTION_MANIFESTS[mode]:
            raise ValueError('untrusted_projection_manifest:' + mode)
        bundle, hashes = read_projection_bundle(root, mode)
        report = validate_projection_bundle(context, bundle, mode, raw_hashes=hashes)
        if not report['success']:
            raise ValueError('projection_validation_failed:' + str(report['errors']))
        context['projections'][mode] = bundle
        for p in projection_paths(mode).values():
            refs[p] = file_reference(root, p)
    context['input_references'] = [refs[p] for p in sorted(refs)]
    return context

def load_context(root=ROOT,approval=None):
    c=load_annotations(load_evidence_context(root,approval)); refs={r['path']:r for r in c['input_references']}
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
