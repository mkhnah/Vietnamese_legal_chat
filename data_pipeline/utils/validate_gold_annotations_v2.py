#!/usr/bin/env python3
"""Independent integrity validator and semantic release gate; pending is not integrity failure."""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
import argparse
from collections import Counter,defaultdict
import json
import re
import unicodedata
from data_pipeline.schemas.gold_annotation_v2 import (
    VERSION,NAMES,APPROVED,STATUSES,SCOPES,ANNOTATION_SCHEMA,PROPOSITION_SCHEMA,CLAIM_SCHEMA,
    paths,load_context,read_json,read_jsonl,checked_path,file_reference,baseline_preflight,
    schema_document,schema_errors,fingerprint,content_sha,approval_digest,span_matches,digest_artifacts,
)
from data_pipeline.utils.gold_review_workflow_v2 import ReviewAuthority,authenticated_state,scope_of,disagreements

FACETS={'answers_question','obligations_complete','exceptions_preserved','subjects_preserved','within_source','no_unverified_current_law_assertion'}


def independently_check_leakage(context,candidates):
    """Separate implementation: do not call benchmark candidate selection/checker."""
    inventory=[];missing=[]
    for split,key in [('train','train'),('validation','val')]:
        for i,row in enumerate(context[key]):
            rid=row['metadata'].get('source_record_id')
            if not rid:missing.append({'split':split,'row':i+1,'reason':'missing_source_record_id'})
            elif rid not in context['sources']:missing.append({'split':split,'row':i+1,'reason':'unresolvable_source_record_id'})
            inventory.append((split,row['metadata'].get('sample_id',str(i+1)),row['instruction'],[rid] if rid else []))
    for row in context['old_benchmark']:
        ids=sorted({r['source_record_id'] for r in row['ground_truth_articles'] if r.get('source_record_id')})
        if not ids and row.get('answerable') is not False:missing.append({'split':'legacy_benchmark','id':row['id'],'reason':'missing_source_record_ids'})
        if any(rid not in context['sources'] for rid in ids):missing.append({'split':'legacy_benchmark','id':row['id'],'reason':'unresolvable_source_record_id'})
        inventory.append(('legacy_benchmark',row['id'],row['question'],ids))
    for q in context['gold']['questions']:
        inventory.append(('task628_regression',q['question_id'],q['question'],sorted({r['source_record_id'] for r in q['references']})))
    def normalize(q):return re.findall(r'\w+',unicodedata.normalize('NFC',q).casefold())
    def features(q):
        words=normalize(q)
        return ' '.join(words),{tuple(words[i:i+3]) for i in range(len(words)-2)} if len(words)>=3 else {(w,) for w in words}
    prepared=[(split,rid,*features(q),ids) for split,rid,q,ids in inventory]
    found=[]
    for candidate in candidates:
        text,grams=features(candidate['question_text']);rids=set(candidate['source_record_ids'])
        for split,rid,other,other_grams,ids in prepared:
            overlap=sorted(rids&set(ids));union=grams|other_grams;score=len(grams&other_grams)/len(union) if union else 0.0
            exact=text==other
            if overlap or exact or score>=0.8:
                found.append({'candidate_id':candidate['benchmark_id'],'against_split':split,'against_id':rid,
                              'source_record_overlap':overlap,'exact_question_duplicate':exact,
                              'near_duplicate_jaccard':score if score>=0.8 and not exact else None,
                              'disposition':'BLOCK_UNTIL_REVIEW' if not overlap and not exact else 'BLOCK'})
        prepared.append(('new_benchmark_candidates',candidate['benchmark_id'],text,grams,candidate['source_record_ids']))
    train={rid for s,_,_,ids in inventory if s=='train' for rid in ids};val={rid for s,_,_,ids in inventory if s=='validation' for rid in ids}
    legacy={rid for s,_,_,ids in inventory if s=='legacy_benchmark' for rid in ids}
    return {'findings':found,'inventory_unresolved':missing,'leakage_clear':not found and not missing,
            'existing_inventory':{'rows_by_split':dict(Counter(s for s,_,_,_ in inventory)),
                                  'train_validation_source_overlap':sorted(train&val),
                                  'legacy_benchmark_sft_source_overlap':sorted(legacy&(train|val)),
                                  'legacy_overlap_not_silently_repaired':True}}


def assess_bundle(context,bundle,authority=None):
    authority=authority or ReviewAuthority();errors=[]
    def fail(reason):errors.append(reason)
    annotations=bundle['annotation_candidates.jsonl'];props=bundle['proposition_candidates.jsonl']
    claims=bundle['claim_review_candidates.jsonl'];conclusions=bundle['conclusion_review_candidates.jsonl']
    by_a={a['annotation_id']:a for a in annotations};by_p={p['proposition_id']:p for p in props};by_c={c['claim_id']:c for c in claims}
    for label,rows,index in [('annotation',annotations,by_a),('proposition',props,by_p),('claim',claims,by_c)]:
        if len(index)!=len(rows):fail('duplicate_'+label+'_id')
    if len({c['conclusion_id'] for c in conclusions})!=len(conclusions):fail('duplicate_conclusion_id')
    if bundle['gold_annotation_schema.json']!=schema_document():fail('schema_document_mismatch')
    source_valid={};a_states={};p_states={};units=context['units'];sources=context['sources']
    for a in annotations:
        aid=a['annotation_id'];before=len(errors)
        errors.extend('annotation:'+aid+':'+e for e in schema_errors(a,ANNOTATION_SCHEMA))
        if not a['question_types'] or not set(a['question_types'])<=SCOPES:fail('invalid_question_scope:'+aid)
        if a['question_hash']!=content_sha(a['question_text']):fail('question_hash:'+aid)
        if set(a['source_fingerprints'])!=set(a['source_record_ids']):fail('source_fingerprint_set:'+aid)
        for rid in a['source_record_ids']:
            if rid not in sources or a['source_fingerprints'].get(rid)!=sources[rid]['source_content_sha256']:fail('source_fingerprint:'+aid)
        seen=set()
        for field in ('required_evidence_ids','optional_evidence_ids','excluded_evidence_ids'):
            ids=set(a[field])
            if seen&ids:fail('evidence_role_conflict:'+aid)
            seen|=ids
            for eid in ids:
                u=units.get(eid)
                if not u or not u['eligible_for_approved_consumers'] or u['source_record_id'] not in a['source_record_ids']:fail('unapproved_or_foreign_evidence:'+aid)
        if a['projection_mode']!='approved-only':fail('audit_all_not_gold_source:'+aid)
        if any(rid.startswith('QD_2699') or 'QD_2699' in rid for rid in a['source_record_ids']):fail('QD2699_not_approved:'+aid)
        owned=[p for p in props if p['annotation_id']==aid]
        if set(a['required_propositions'])!={p['proposition_id'] for p in owned}:fail('required_proposition_set:'+aid)
        if a['proposition_fingerprints']!={p['proposition_id']:approval_digest(p) for p in owned}:fail('proposition_digest_set:'+aid)
        linked=[c for c in claims if c['annotation_id']==aid]
        if set(a['answer_claims'])!={c['claim_id'] for c in linked}:fail('claim_inventory_set:'+aid)
        if a['claim_fingerprints']!={c['claim_id']:approval_digest(c) for c in linked}:fail('claim_digest_set:'+aid)
        relations=a['dependency_relations']
        for relation in relations:
            if relation['from'] not in a['required_propositions'] or relation['to'] not in a['required_propositions']:fail('dependency_outside_scope:'+aid)
        for requirement in a['conclusion_requirements']:
            if not set(requirement['proposition_ids'])<=set(a['required_propositions']):fail('conclusion_scope:'+aid)
        source_valid[aid]=len(errors)==before and bool(a['required_evidence_ids'])
    for p in props:
        pid=p['proposition_id'];before=len(errors)
        errors.extend('proposition:'+pid+':'+e for e in schema_errors(p,PROPOSITION_SCHEMA))
        a=by_a.get(p['annotation_id']);u=units.get(p['evidence_id']);r=sources.get(p['source_record_id'])
        valid=bool(a and u and r)
        if valid:
            span=p['source_span'];us=u['evidence_span']
            valid=(p['source_record_id'] in a['source_record_ids'] and u['source_record_id']==p['source_record_id']
                   and p['source_content_sha256']==r['source_content_sha256'] and u['source_content_sha256']==p['source_content_sha256']
                   and span_matches(r['full_content'],span,p['text']) and span['start']>=us['start'] and span['end']<=us['end']
                   and u['eligible_for_approved_consumers'] and p['evidence_id'] in a['required_evidence_ids'])
        if not valid:fail('proposition_source_span_or_evidence:'+pid)
        fields=('subject','action','condition','exception','limitation')
        if p['unavailable_fields']!=[f for f in fields if p[f] is None]:fail('unavailable_fields:'+pid)
        for field in fields:
            value=p[field]
            if value is None:continue
            if (not isinstance(value,dict) or set(value)!={'text','source_span','review_status'} or not r
                    or not span_matches(r['full_content'],value.get('source_span'),value.get('text'))
                    or value['source_span']['start']<p['source_span']['start'] or value['source_span']['end']>p['source_span']['end']):fail('semantic_field_not_source_bound:'+pid)
        if u and (p['provenance']['evidence_source_location']!=u['provenance']['source_location']
                  or p['provenance']['source_record_fingerprint']!=u['provenance']['source_record_fingerprint']):fail('proposition_provenance:'+pid)
        if a:
            wanted=[rel['to'] for rel in a['dependency_relations'] if rel['from']==pid]
            if p['dependency']!=wanted:fail('dependency_disagreement:'+pid)
        p_source_valid=valid and len(errors)==before
        if p['source_binding_status']=='SOURCE_CHECKED' and not p_source_valid:fail('false_source_check:'+pid)
        p_state=authenticated_state(p,'PROPOSITION',scope_of(a),p_source_valid,authority) if a else 'NEEDS_REVIEW';p_states[pid]=p_state
        if p['provenance']['approval_receipts'] and p_state=='NEEDS_REVIEW':fail('invalid_proposition_receipt:'+pid)
        if p['review_status'] in APPROVED and p['review_status']!=p_state:fail('unauthenticated_proposition_approval:'+pid)
        if any(p[f] and p[f]['review_status'] in APPROVED for f in fields) and p_state not in APPROVED:fail('unauthenticated_field_approval:'+pid)
        if not p_source_valid and a:source_valid[a['annotation_id']]=False
    for a in annotations:
        aid=a['annotation_id'];state=authenticated_state(a,'ANNOTATION',scope_of(a),source_valid[aid],authority);a_states[aid]=state
        if a['reviewer_provenance']['approval_receipts'] and state=='NEEDS_REVIEW':fail('invalid_annotation_receipt:'+aid)
        if a['review_status'] in APPROVED and a['review_status']!=state:fail('unauthenticated_annotation_approval:'+aid)
        if a['review_status']=='SOURCE_CHECKED' and not source_valid[aid]:fail('false_annotation_source_check:'+aid)
        if a['scope_definition']['required_set_verified_by_human'] and state not in APPROVED:fail('false_human_denominator:'+aid)
    cases={c['case_id']:c for c in context['cases']};claim_states={};claim_chars=defaultdict(set)
    for c in claims:
        cid=c['claim_id'];errors.extend('claim:'+cid+':'+e for e in schema_errors(c,CLAIM_SCHEMA))
        a=by_a.get(c['annotation_id']);case=cases.get(c['case_id'])
        if (not a or not case or c['question_id']!=a['question_id'] or c['question_id']!=case['question_id']
                or c['answer_sha256']!=content_sha(case['answer']) or not span_matches(case['answer'],c['answer_span'],c['claim_text'])):fail('claim_answer_binding:'+cid)
        if case:claim_chars[c['case_id']].update(range(c['answer_span']['start'],c['answer_span']['end']))
        for pid in c['proposition_ids']:
            if pid not in by_p or by_p[pid]['annotation_id']!=c['annotation_id']:fail('foreign_claim_proposition:'+cid)
        if any(eid not in units or (a and units[eid]['source_record_id'] not in a['source_record_ids']) for eid in c['evidence_ids']):fail('claim_source_attribution:'+cid)
        decisions=[]
        for receipt in c['provenance']['approval_receipts']:
            event=authority.verify(receipt,'CLAIM',approval_digest(c),receipt.get('decision'),scope_of(a)) if a else None
            if not event or event.get('target_id')!=cid or event.get('annotation_digest')!=approval_digest(a):fail('invalid_claim_receipt:'+cid)
        if a and a_states[a['annotation_id']] in APPROVED:
            for receipt in c['provenance']['approval_receipts']:
                decision=receipt.get('decision')
                if decision not in ('SUPPORTED','CONTRADICTED','PARTIALLY_SUPPORTED','UNSUPPORTED','UNKNOWN'):continue
                if decision in ('SUPPORTED','CONTRADICTED') and (not c['proposition_ids'] or not c['evidence_ids']):continue
                event=authority.verify(receipt,'CLAIM',approval_digest(c),decision,scope_of(a))
                if event and event.get('annotation_digest')==approval_digest(a) and event.get('target_id')==cid:decisions.append(decision)
        state=decisions[0] if decisions and len(set(decisions))==1 else 'UNKNOWN';claim_states[cid]=state
        if c['classification']!=state:fail('unsupported_semantic_claim_verdict:'+cid)
        if c['review_status']!=('NEEDS_REVIEW' if state=='UNKNOWN' else 'HUMAN_REVIEWED'):fail('claim_review_status:'+cid)
    for case in context['cases']:
        needed={i for i,ch in enumerate(case['answer']) if not ch.isspace()}
        if not needed<=claim_chars[case['case_id']]:fail('incomplete_candidate_claim_inventory:'+case['case_id'])
    if [c['case_id'] for c in conclusions]!=[c['case_id'] for c in context['cases']]:fail('conclusion_case_set')
    for c in conclusions:
        case=cases.get(c['case_id']);a=by_a.get(c['annotation_id']);expected='UNKNOWN';facets={f:'UNKNOWN' for f in FACETS}
        ids=[cl['claim_id'] for cl in claims if cl['case_id']==c['case_id']]
        if not case or not a or c['answer_sha256']!=content_sha(case['answer']) or c['claim_ids']!=ids:fail('conclusion_answer_or_claim_binding')
        eligible=bool(a and a_states[a['annotation_id']] in APPROVED and a['scope_definition']['denominator_complete']
                      and a['scope_definition']['required_set_verified_by_human'] and not a['scope_definition']['unresolved_dependencies']
                      and a['required_propositions'] and all(p_states.get(pid) in APPROVED for pid in a['required_propositions']))
        reviews=[]
        if eligible:
            for receipt in c['approval_receipts']:
                event=authority.verify(receipt,'CONCLUSION',approval_digest(c),'APPROVED',scope_of(a))
                if event and event.get('target_id')==c['conclusion_id'] and event.get('annotation_digest')==approval_digest(a):reviews.append(event)
            if len(reviews)==1:
                event=reviews[0];facets=event.get('facets',{})
                good=(event.get('claim_inventory_complete') is True and event.get('required_propositions_covered')==a['required_propositions']
                      and set(facets)==FACETS and all(x=='SATISFIED' for x in facets.values()) and ids and all(claim_states.get(cid)=='SUPPORTED' for cid in ids))
                expected='PASS' if good else 'NEEDS_REVIEW'
        if (c['classification']!=expected or c['facets']!=facets or c['semantic_coverage']!=(1.0 if expected=='PASS' else None)
                or c['review_status']!=('HUMAN_REVIEWED' if expected=='PASS' else 'NEEDS_REVIEW') or c['training_eligible'] is not False):fail('unverified_conclusion_pass:'+c['conclusion_id'])
    conflicts=disagreements(annotations);queue=bundle['reviewer_queue.json']
    expected_queue={'independent_review':'PENDING','conflicts':conflicts,'annotation_ids':[a['annotation_id'] for a in annotations],
                    'proposition_ids':[p['proposition_id'] for p in props],'claim_ids':[c['claim_id'] for c in claims],
                    'conclusion_ids':[c['conclusion_id'] for c in conclusions],
                    'benchmark_ids':[b['benchmark_id'] for b in bundle['benchmark_candidates.jsonl']]}
    for key,value in expected_queue.items():
        if queue.get(key)!=value:fail('reviewer_queue:'+key)
    if queue.get('approval_by_tests_forbidden') is not True:fail('silent_test_approval')
    registry=bundle['reviewer_registry.json']
    if registry.get('reviewers') and not authority.reviewers:fail('untrusted_reviewer_registry')
    bench=bundle['benchmark_candidates.jsonl'];bmanifest=bundle['benchmark_manifest.json'];leak=bundle['leakage_report.json']
    if len({b['benchmark_id'] for b in bench})!=len(bench):fail('duplicate_benchmark_id')
    benchmark_approvals=[]
    for b in bench:
        if (b['question_hash']!=content_sha(b['question_text']) or not b['question_types'] or not set(b['question_types'])<=SCOPES
                or b['answer'] is not None or not b['source_record_ids']):fail('benchmark_candidate_contract')
        for rid in b['source_record_ids']:
            if rid not in sources or b['source_fingerprints'].get(rid)!=sources[rid]['source_content_sha256']:fail('benchmark_source_fingerprint')
            if not any(u['source_record_id']==rid for u in units.values()):fail('unapproved_benchmark_source')
        if len(b['source_record_ids'])==1 and b['source_record_ids'][0] in sources:
            source=sources[b['source_record_ids'][0]]
            doc=next(d for d in context['metadata']['documents'] if d['document_number']==source['law_id'])
            structural={'clause_count':len(source['clauses']),'is_annex':source['is_annex'],'content_kind':source.get('content_kind')}
            if b['catalog_id']!=doc['catalog_id'] or b['collection_domain']!=doc['collection_domain'] or b['structural_stratum']!=structural:fail('benchmark_stratum_binding')
        approved=False;gold=by_a.get(b.get('gold_annotation_id'))
        if gold and a_states[gold['annotation_id']] in APPROVED and gold['purpose']=='BENCHMARK_REVIEW_CANDIDATE':
            if gold['question_hash']==b['question_hash'] and gold['source_record_ids']==b['source_record_ids']:
                for receipt in b['provenance'].get('approval_receipts',[]):
                    decision=b['review_status'] if b['review_status'] in APPROVED else 'HUMAN_REVIEWED'
                    event=authority.verify(receipt,'BENCHMARK',approval_digest(b),decision,scope_of(gold))
                    if event and event.get('target_id')==b['benchmark_id'] and event.get('annotation_digest')==approval_digest(gold):approved=True
        if b['review_status'] in APPROVED and not approved:fail('benchmark_unauthenticated_approval')
        if b['review_status'] not in ('DRAFT',*APPROVED):fail('benchmark_status')
        benchmark_approvals.append(approved and b['review_status'] in APPROVED and b['provenance'].get('independent_benchmark_verified') is True)
    checked=independently_check_leakage(context,bench)
    for key,value in checked.items():
        if leak.get(key)!=value:fail('leakage_report:'+key)
    if leak.get('jaccard_threshold')!=0.8 or leak.get('near_duplicate_is_candidate_not_semantic_verdict') is not True:fail('leakage_method')
    if bmanifest.get('candidate_hashes')!={b['benchmark_id']:fingerprint(b) for b in bench} or bmanifest.get('candidate_count')!=len(bench):fail('benchmark_manifest')
    if bmanifest.get('question_type_counts')!=dict(Counter(t for b in bench for t in b['question_types'])):fail('benchmark_question_type_counts')
    strata=bmanifest.get('stratification',[])
    if [s['catalog_id'] for s in strata]!=[d['catalog_id'] for d in context['metadata']['documents']]:fail('benchmark_document_strata')
    for s in strata:
        count=sum(b['catalog_id']==s['catalog_id'] for b in bench)
        if s.get('candidates')!=count:fail('benchmark_stratum_counts')
    benchmark_ready=bool(bench and all(benchmark_approvals) and checked['leakage_clear'])
    if bmanifest.get('benchmark_ready')!=benchmark_ready or bmanifest.get('excludes_regression_fixture_promotion') is not True:fail('benchmark_premature_approval')
    reasons=[]
    if not authority.reviewers:reasons.append('NO_AUTHENTICATED_INDEPENDENT_REVIEWER')
    if not annotations or any(a_states[a['annotation_id']] not in APPROVED for a in annotations):reasons.append('ANNOTATION_APPROVAL_PENDING')
    if any(not a['scope_definition']['denominator_complete'] or not a['scope_definition']['required_set_verified_by_human'] for a in annotations):reasons.append('GOLD_DENOMINATOR_UNVERIFIED')
    if not props or any(p_states[p['proposition_id']] not in APPROVED for p in props):reasons.append('PROPOSITION_APPROVAL_PENDING')
    if not claims or any(v=='UNKNOWN' for v in claim_states.values()):reasons.append('CLAIM_REVIEW_INCOMPLETE')
    if not conclusions or any(c['classification']!='PASS' for c in conclusions):reasons.append('CONCLUSION_REVIEW_INCOMPLETE')
    if conflicts:reasons.append('ANNOTATION_DISAGREEMENT_REQUIRES_ADJUDICATION')
    if not checked['leakage_clear']:reasons.append('BENCHMARK_LEAKAGE_OR_UNRESOLVED_INVENTORY')
    if not benchmark_ready:reasons.append('INDEPENDENT_BENCHMARK_GOLD_APPROVAL_PENDING')
    counts={'annotation_statuses':{s:sum(a['review_status']==s for a in annotations) for s in STATUSES},
            'proposition_statuses':{s:sum(p['review_status']==s for p in props) for s in STATUSES},
            'proposition_source_checked':sum(p['source_binding_status']=='SOURCE_CHECKED' for p in props),
            'claim_classifications':dict(Counter(c['classification'] for c in claims)),
            'conclusion_classifications':dict(Counter(c['classification'] for c in conclusions)),
            'benchmark_candidates':len(bench),'conflicts':len(conflicts)}
    ready=not errors and not reasons
    any_approved=any(state in APPROVED for state in a_states.values())
    gate={'implementation_ready':not errors,'gold_data_ready':ready,'semantic_coverage':'VERIFIED' if ready else ('PARTIAL' if any_approved else 'UNVERIFIED'),
          'independent_review':'COMPLETE' if ready else 'PENDING','benchmark_ready':benchmark_ready,'training_export_allowed':ready,
          'training_export_blockers':sorted(set(reasons)),'counts':counts,
          'release_policy':'This namespace is a candidate review packet. An authenticated, separately frozen release and approved independent benchmark are required.'}
    return {'integrity_pass':not errors,'errors':sorted(set(errors)),'quality_gate':gate}


def validate_bundle(context,bundle,require_report=True,raw_hashes=None,authority=None):
    names=set(NAMES)-(set() if require_report else {'independent_validation_report.json'})
    if set(bundle)!=names:return {'success':False,'errors':['artifact_set_mismatch']}
    try:assessment=assess_bundle(context,bundle,authority)
    except (ValueError,KeyError,TypeError,AttributeError,IndexError) as e:return {'success':False,'errors':['malformed_candidate:'+str(e)]}
    errors=list(assessment['errors']);manifest=bundle['annotation_manifest.json']
    if bundle['quality_gate_report.json']!=assessment['quality_gate']:errors.append('quality_gate_mismatch')
    if (manifest.get('version')!=VERSION or manifest.get('input_references')!=context['input_references']
            or manifest.get('no_training_export') is not True or manifest.get('current_law_certified') is not False
            or manifest.get('purpose')!='AI_PROPOSED_OR_SOURCE_CHECKED_CANDIDATES_NOT_APPROVED_GOLD'):errors.append('manifest_policy_or_inputs')
    hashes=digest_artifacts({k:v for k,v in bundle.items() if k!='annotation_manifest.json'})
    if manifest.get('artifact_sha256')!=hashes:errors.append('artifact_hash_mismatch')
    if raw_hashes is not None and any(raw_hashes.get(n)!=h for n,h in hashes.items()):errors.append('raw_artifact_hash_mismatch')
    counts={'annotations':len(bundle['annotation_candidates.jsonl']),'propositions':len(bundle['proposition_candidates.jsonl']),
            'claims':len(bundle['claim_review_candidates.jsonl']),'conclusions':len(bundle['conclusion_review_candidates.jsonl']),
            'benchmark_candidates':len(bundle['benchmark_candidates.jsonl'])}
    if manifest.get('counts')!=counts:errors.append('manifest_counts')
    gate=assessment['quality_gate']
    report={'success':not errors,'version':VERSION,'integrity_verified':not errors,'implementation_ready':not errors,
            'gold_data_ready':gate['gold_data_ready'],'independent_review':gate['independent_review'],'semantic_coverage':gate['semantic_coverage'],
            'training_export_allowed':gate['training_export_allowed'],'counts':counts,'errors':sorted(set(errors))}
    if require_report and bundle['independent_validation_report.json']!=report:
        report['success']=report['integrity_verified']=report['implementation_ready']=False;report['errors'].append('saved_validation_report_mismatch')
    return report


def require_training_export(context,bundle,authority=None):
    # Recompute from actual records. Caller-supplied readiness booleans are not authority.
    report=validate_bundle(context,bundle,authority=authority)
    if not report['success']:raise ValueError('TRAINING_EXPORT_BLOCKED: candidate integrity or gate mismatch')
    gate=assess_bundle(context,bundle,authority)['quality_gate']
    if gate['gold_data_ready'] is not True or gate['training_export_allowed'] is not True:
        raise ValueError('TRAINING_EXPORT_BLOCKED: no approved gold release; candidates are not training data')


def read_bundle(root=ROOT):
    pp=paths();directory=checked_path(root,str(Path(next(iter(pp.values()))).parent))
    if {p.name for p in directory.iterdir()}!=set(NAMES):raise ValueError('unexpected_candidate_namespace_files')
    bundle={};hashes={}
    for name,p in pp.items():
        before=file_reference(root,p);hashes[name]=before['sha256']
        bundle[name]=read_jsonl(root,p) if name.endswith('.jsonl') else read_json(root,p)
        if file_reference(root,p)!=before:raise ValueError('candidate_changed_during_read')
    return bundle,hashes


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--require-gold-ready',action='store_true');args=p.parse_args(argv)
    try:
        context=load_context();bundle,hashes=read_bundle();report=validate_bundle(context,bundle,raw_hashes=hashes)
        for ref in context['input_references']:
            if file_reference(ROOT,ref['path'])!=ref:raise ValueError('input_changed_during_validation')
        baseline_preflight(ROOT);print(json.dumps(report,ensure_ascii=False,indent=2))
        if args.require_gold_ready:require_training_export(context,bundle)
        return 0 if report['success'] else 1
    except (OSError,ValueError,KeyError,TypeError) as e:print(json.dumps({'success':False,'error':str(e)},ensure_ascii=False));return 1


if __name__=='__main__':raise SystemExit(main())
