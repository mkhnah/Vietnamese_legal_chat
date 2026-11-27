"""Independent artifact validator; does not import the D2 builder.

Integrity/schema/constraints/review are separate layers. This is source-bound
structural QA, never an expert semantic approval or semantic leakage verifier.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT))
import json,re,hashlib
from semantic_assessor import norm,intrinsic_role
D='data_pipeline/data/v2/gold/task628d2'

def read(p):
    t=(ROOT/p).read_text();return [json.loads(l) for l in t.splitlines()] if str(p).endswith('.jsonl') else json.loads(t)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def check_binding(b,sources,units=None):
    try:
        s=sources[b['source_record_id']]['full_content'];span=b['source_span']
        ok=hashlib.sha256(s.encode()).hexdigest()==b['source_sha256'] and 0<=span['start']<span['end']<=len(s) and s[span['start']:span['end']]==b['quote']
        if units and b.get('evidence_id'):
            u=units[b['evidence_id']];ok &= u['source_record_id']==b['source_record_id'] and u['evidence_span']['start']<=span['start']<span['end']<=u['evidence_span']['end']
        return bool(ok)
    except (KeyError,TypeError):return False


def validate_legacy(d,old):
    """New adapter hardens C payloads without editing their pinned validator.

    Each constraint is independently stated from the source rubric. Payloads
    passing these finite checks still require semantic human review.
    """
    errors=[];req=d['semantic_requirement_candidates.json'];claims=d['corrected_claim_candidates.jsonl']
    def need(ok,msg):
        if not ok:errors.append(msg)
    for b in req['bundles']:
        need(check_binding(b['source'],old['sources'],old['units']),'bundle_binding')
        if b['question_id']=='AUDIT6-01':need(bool(b.get('connective')) and check_binding(b['connective'],old['sources'],old['units']),'mandatory_connective')
        if b['bundle_id']=='AUDIT6-15-SEMANTIC-BUNDLE-3':
            need(b['logical_constraints']==[{'operator':'OR','facets':['C3_RECEIPT','C3_REGISTER']},{'operator':'REQUIRES','from':'C3_REGISTER','to':'C3_LAW','scope_approval':'PENDING'}],'civil_or_scope')
        if b['bundle_id']=='AUDIT6-15-SEMANTIC-BUNDLE-2':
            need(b['logical_constraints']==[{'operator':'AND','facets':['C2_DEBT','C2_GUARANTEE','C2_DUE','C2_NONPAY'],'governs':'C2_JOINT'}],'joint_conditions_direction')
    for c in claims:
        role=intrinsic_role(c['claim_text'],c['parent_context_text'])
        need(not(role=='COMPOUND_CLAIM' and (c['semantic_role']=='ATOMIC_SEMANTIC_CLAIM' or c['independently_atomic_proposal'])),'intrinsic_compound_atomic')
        # Whole claim span aligned to source is a local binding, not validation of
        # the parent or whole answer. Flipped local labels conflict with this proof.
        text=c['claim_text'].strip().rstrip('.;')
        if any(norm(text) in norm(s['full_content']) for s in old['sources'].values()) and text:
            need(c['assessment_proposals']['local_claim_correctness']['proposed_classification']!='CONTRADICTED','local_verdict_conflicts_source_binding')
    props=d['corrected_proposition_candidates.jsonl'];byid={p['corrected_proposition_id']:p for p in props}
    for p in props:
        if p['original_proposition']['proposition_type']=='AMOUNT':
            target=byid.get(p['alias_of_corrected_proposition_id'],{})
            need(p['semantic_role']=='SEMANTIC_FACET_ALIAS' and not p['independent_rule'] and target.get('source_record_id')==p['source_record_id'] and p['text'] in target.get('text','') and 'L3_MIN' in p['facet_ids'] and 'L3_MIN' in target.get('facet_ids',[]) and 'ít nhất' in p['text'] and 'những ngày nghỉ' in p['text'],'amount_canonical_alias_scope')
    for a in d['corrected_annotation_candidates.jsonl']:
        ids=a['required_evidence_candidates'];question=a['question_text'];clause=re.search(r'(?i)^khoản\s+(\d+)',question)
        if clause:
            for eid in ids:
                u=old['units'][eid]
                need(u['source_record_id'] in a['source_record_ids'] and u['clause_id'].endswith('CLAUSE-'+clause[1]),'question_clause_evidence_scope')
        if a['question_id']=='SCOPE-POINT':
            for eid in ids:
                u=old['units'][eid]
                need(u['ast_node_id'].endswith('CLAUSE-4::POINT-a') and u['document_number']=='08/2021/TT-BGDĐT' and bool(a.get('parent_lead_in')) and check_binding(a['parent_lead_in'],old['sources'],old['units']),'point_parent_identity')
    return sorted(set(errors))


def validate_graph(g,sources):
    errors=[];nodes={n['id']:n for n in g['nodes']}
    types={'LEGAL_PRECONDITION','EXCEPTS','CONTEXT_REQUIRED','COVERAGE_DEPENDENCY','ALIAS_OF','AND_GROUP','OR_GROUP'}
    for e in g['edges']:
        if e['type'] not in types or e['from'] not in nodes or e['to'] not in nodes:errors.append('edge_type_or_reference');continue
        if not check_binding(e['source'],sources):errors.append('edge_source_span')
        node=nodes[e['from']]['source'];same=e['source']['source_record_id']==node['source_record_id']
        if e['parent_context']!=node['source_record_id'] or not same:errors.append('edge_parent_identity')
        if e['type']!='OR_GROUP' and any(e['source'].get(k)!=node.get(k) for k in ['source_record_id','source_sha256','quote','source_span']):errors.append('edge_node_span_binding')
        expected_clause=2 if e['from'].startswith(('L2_','C2_')) else 3 if e['from'].startswith(('L3_','C3_')) else 1 if e['from'].startswith(('L1_','C1_')) else None
        if e['clause_scope']!=expected_clause:errors.append('edge_clause_scope')
        if e['type']=='OR_GROUP' and e['source']['quote']!='hoặc':errors.append('or_connective_binding')
        if e['type']=='CONTEXT_REQUIRED' and {e['from'],e['to']}!={'L2_DUTY','L2_EXCEPTION'}:errors.append('context_pair')
        if e['type']=='LEGAL_PRECONDITION' and (e['from'],e['to']) not in {('L2_CIVIC','L2_DUTY'),('L2_DURATION','L2_DUTY'),('L3_CONDITION','L3_RIGHT'),('C3_LAW','C3_REGISTER')}:errors.append('positive_direction_scope')
        if e['type']=='EXCEPTS' and not(e['from']=='L2_EXCEPTION' and e['to']=='L2_DUTY' and e['clause_scope']==2 and e['outside_scope']=='REVIEW_REQUIRED'):errors.append('exception_direction_scope')
        if e['from']=='L2_DUTY' and e['to']=='L2_EXCEPTION' and e['type']=='LEGAL_PRECONDITION':errors.append('exception_is_not_positive_prerequisite')
    triples={(e['type'],e['from'],e['to']) for e in g['edges']}
    required={('EXCEPTS','L2_EXCEPTION','L2_DUTY'),('OR_GROUP','C3_RECEIPT','C3_REGISTER'),('LEGAL_PRECONDITION','C3_LAW','C3_REGISTER')}
    if not required<=triples:errors.append('mandatory_typed_relations')
    # All fixed legal edges also carry immutable source-first scope fields. Do not
    # accept adding a logically different valid-enum edge to the same source.
    for e in g['edges']:
        if e['type']=='OR_GROUP' and not(e['from']=='C3_RECEIPT' and e['to']=='C3_REGISTER' and e['clause_scope']==3):errors.append('or_direction_scope')
        if e['type']=='AND_GROUP' and not(e['from'] in {'C2_DEBT','C2_GUARANTEE','C2_DUE','C2_NONPAY'} and e['to']=='C2_JOINT' and e['clause_scope']==2):errors.append('and_direction_scope')
    for typ in ['LEGAL_PRECONDITION','ALIAS_OF']:
        graph={n:[] for n in nodes}
        for e in g['edges']:
            if e['type']==typ and e['from'] in graph:graph[e['from']].append(e['to'])
        def visit(n,path):
            if n in path:return True
            return any(visit(t,path|{n}) for t in graph.get(n,[]))
        if any(visit(n,set()) for n in graph):errors.append(typ+'_cycle')
    return sorted(set(errors))


def main():
    from data_pipeline.schemas.gold_annotation_v2 import load_context
    c=load_context();errors=[]
    active=D+'/task628d2_release_manifest.json' if (ROOT/D/'task628d2_release_manifest.json').exists() else D+'/task628d2_manifest.json'
    m=read(active)
    for p,h in m['artifact_sha256'].items():
        if sha(p)!=h:errors.append('hash:'+p)
    for p,h in m['input_sha256'].items():
        if sha(p)!=h:errors.append('input:'+p)
    hash_errors=list(errors)
    g=read(D+'/typed_dependency_graph.json');errors+=validate_graph(g,c['sources'])
    for alias in read(D+'/corrected_proposition_alias_bindings.json'):
        src=c['sources'].get(alias['source_record_id'],{}).get('full_content','')
        if not check_binding(alias,c['sources']) or alias['canonical_facet_id']!='L3_MIN' or alias['coverage_increment']!=0 or alias['type']!='ALIAS_OF':errors.append('alias_identity_or_coverage')
        if alias['condition_scope']!='ANNUAL_LEAVE_CLAUSE_3' or alias['quantity_operator']!='MINIMUM' or alias['quantity_basis']!='WAGE_OF_ANNUAL_LEAVE_DAYS' or 'ít nhất bằng tiền lương của những ngày nghỉ' not in alias['quote']:errors.append('alias_quantity_scope')
        if alias['canonical_proposition_id']!=alias['lineage']['alias_of_corrected_proposition_id']:errors.append('alias_lineage')
    req=read(D+'/corrected_semantic_requirements.json')
    # Independently apply the source-first relation/alias/scope constraints to
    # the actual corrected requirements and preserved C identity candidates.
    base='data_pipeline/data/v2/gold/task628c/'
    legacy_payload={'semantic_requirement_candidates.json':req,'corrected_claim_candidates.jsonl':[],
      'corrected_proposition_candidates.jsonl':read(base+'corrected_proposition_candidates.jsonl'),
      'corrected_annotation_candidates.jsonl':read(base+'corrected_annotation_candidates.jsonl')}
    errors+=validate_legacy(legacy_payload,{'sources':c['sources'],'units':c['units']})
    for f in req['facets']:
        if not check_binding(f['source'],c['sources'],c['units']):errors.append('facet_source')
    oldreq=read('data_pipeline/data/v2/gold/task628c/semantic_requirement_candidates.json')
    bybundle={b['bundle_id']:b for b in oldreq['bundles']}
    for b in req['bundles']:
        oldb=bybundle.get(b['bundle_id'],{})
        for key in ['source','connective','logical_constraints','facet_ids']:
            if b.get(key)!=oldb.get(key):errors.append('unreviewed_bundle_'+key)
    claims=read(D+'/corrected_claim_assessments.jsonl')
    if len(claims)!=109 or sum(r['inventory_kind']=='ORIGINAL' for r in claims)!=54:errors.append('claim_inventory')
    for r in claims:
        if r['intrinsic_semantic_role']!=intrinsic_role(r['claim_text'],r['parent_context_text']):errors.append('role')
        if r['classification']!='UNKNOWN' or r['approval_receipts']:errors.append('approval')
        dims=r['seven_dimensions'];local=dims['local_claim_correctness']
        if local=='EXACT_SOURCE_FRAGMENT' and not r['source_provenance']:errors.append('local_verdict_without_binding')
        if r['intrinsic_semantic_role']=='NON_LEGAL_REVIEW_SUGGESTION' and local!='NOT_LEGAL_FACT':errors.append('nonlegal_claim')
        if dims['source_relevance']=='FOREIGN_SOURCE' and dims['completeness']['question']!='NOT_ANSWERED_IN_SCOPE':errors.append('foreign_question_completeness')
        if any(not check_binding(b,c['sources']) for b in r['source_provenance']):errors.append('claim_binding')
    block=read(D+'/future_sft_source_blocklist_v2_candidate.json');old=read('data_pipeline/data/v2/gold/task628b/future_sft_source_blocklist.json')
    if not set(old['future_sft_blocked_source_ids'])<=set(block['future_sft_blocked_source_ids']):errors.append('reservation_removed')
    for p in read(D+'/pilot_scope_revision_candidates.jsonl'):
        if p['answer'] is not None or p['review_status']!='DRAFT':errors.append('pilot_approval')
    for f in read(D+'/independent_adversarial_fixtures.jsonl'):
        if not check_binding(f['source'],c['sources']):errors.append('fixture_binding')
    # Stored determinations must carry source evidence; arbitrary SUPPORTED labels
    # are never accepted just because their values are legal enums.
    for r in read(D+'/corrected_conclusion_assessments.jsonl'):
        a=r['assessment']
        if a['semantic_assessment']=='SUPPORTED':
            if a['assessment_capability']!='EXACT_SOURCE_ALIGNMENT' or not a['evidence']:errors.append('unsupported_verdict_method')
            elif norm(r['answer'])!=norm(a['evidence'][0]['quote']):errors.append('semantic_verdict_not_bound_to_whole_answer')
        if a['semantic_complete'] and a['method'].startswith('Whole-input') is False:errors.append('completeness_without_proof')
        if any(not check_binding(b,c['sources']) for b in a['evidence']):errors.append('verdict_binding')
    print(json.dumps({'schema_validation':'PASS' if not errors else 'FAIL','hash_integrity':'PASS' if not hash_errors else 'FAIL',
      'referential_integrity':'PASS' if not errors else 'FAIL','structural_semantic_constraints':'PASS' if not errors else 'FAIL',
      'semantic_review_status':'REVIEW_REQUIRED','semantic_verdict_proof_scope':'Exact whole-input positives and typed/source-span constraints only; arbitrary verdicts require human review','training_export':'BLOCKED','errors':sorted(set(errors))},indent=2))
    return int(bool(errors))
if __name__=='__main__':raise SystemExit(main())
