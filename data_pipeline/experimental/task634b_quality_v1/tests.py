import copy,json,unittest
from collections import Counter
from .common import *
from .release_validation import validate_serialized_rows,normalized
class AuditTests(unittest.TestCase):
    def test_parent_preserved(self):self.assertEqual(prior()['historical_files_matched'],2633)
    def test_inventory_and_risk(self):
        rows=lines(DATA/'semantic_audit.jsonl');old=lines(OLD/'active_benchmark_candidates_v3.jsonl')
        self.assertEqual(len(rows),180);self.assertEqual(Counter(r['risk'] for r in rows),dict(CRITICAL=4,HIGH=44,MEDIUM=55,LOW=77))
        self.assertEqual([(r['question_id'],r['payload_digest']) for r in rows],[(r['question_id'],r['payload_digest']) for r in old])
        self.assertTrue(all(not r['human_approved'] and r['full_dependency_closure']=='UNKNOWN' for r in rows))
    def test_proposal_lineage(self):
        original={r['payload_digest'] for r in lines(OLD/'active_benchmark_candidates_v3.jsonl')};rows=lines(DATA/'proposed_revisions.jsonl')
        self.assertEqual(len(rows),66)
        for r in rows:
            self.assertIn(r['parent_payload_digest'],original)
            p=r['payload'];self.assertEqual(p['payload_digest'],digest({k:v for k,v in p.items() if k!='payload_digest'}))
    def test_plan_pins(self):
        from .migration import PLAN
        plan=read(PLAN)
        # Plan generation itself validates exact byte pins; ensure no approval exists.
        self.assertFalse(plan['grants_training_authority'])
        for path,h in plan['versioned_consumer_files'].items():self.assertEqual(sha(safe(ROOT,path)),h)
        from .migration import approved_preflight
        with self.assertRaisesRegex(ContractError,'MIGRATION_BLOCKED'):approved_preflight(ROOT,None)
    def test_sft_audit(self):
        s=read(DOCS/'sft_audit_summary.json')
        self.assertEqual((s['actual_token_mask_eos_replay_matches'],s['total_supervised_tokens'],s['conflicts']),(70,10480,10))
        self.assertEqual(s['clarify_empty_missing_information'],5);self.assertEqual(s['approved_training_samples'],0)
        self.assertEqual(len(lines(DATA/'source_eligibility.jsonl')),1540)
class ReleaseBindingTests(unittest.TestCase):
    def setUp(self):
        self.span={'source_id':'SRC','source_hash':'abc','start':0,'end':4}
        self.contract={'sources':{'SRC':{'source_hash':'abc','text':'text'}},'evidence':{'EV':{'span':self.span}}}
        response={'answer':'supported','citations':['S1'],'answerability_response':'ANSWER','missing_information':[]}
        self.row={'metadata':{'sample_id':'TEST_ONLY','question':'Question?','source_record_ids':['SRC'],'dependency_component_ids':['COMP'],'evidence_references':[{'evidence_id':'EV','span':self.span.copy(),'text':'text','label':'S1'}]},'messages':[{'role':'system','content':'system'},{'role':'user','content':'Question?\n\nNguồn snapshot:\n[S1] SRC\ntext'},{'role':'assistant','content':json.dumps(response)}]}
        self.manifest={'system_prompt_digest':digest('system'),'approved_payload_digests':{'TEST_ONLY':digest(self.row['messages'])}}
        self.protection={'reviewed_source_to_component':{'SRC':'COMP'},'forbidden_normalized_questions':['protected?'],'forbidden_answer_digests':[digest('protected')]}
    def run_validation(self):return validate_serialized_rows([self.row],self.manifest,self.protection,self.contract)
    def test_valid_fixture_not_semantic_approval(self):self.assertFalse(self.run_validation()['semantic_correctness_certified'])
    def test_hidden_source(self):
        self.row['metadata']['source_record_ids']=[]
        with self.assertRaises(ContractError):self.run_validation()
    def test_forged_component(self):
        self.row['metadata']['dependency_component_ids']=['invented']
        with self.assertRaises(ContractError):self.run_validation()
    def test_context_bytes(self):
        self.row['metadata']['evidence_references'][0]['text']='other'
        with self.assertRaises(ContractError):self.run_validation()
    def test_prompt_context(self):
        self.row['messages'][1]['content']+=' hidden source'
        with self.assertRaises(ContractError):self.run_validation()
    def test_empty_clarify(self):
        r=json.loads(self.row['messages'][2]['content']);r['answerability_response']='CLARIFY';self.row['messages'][2]['content']=json.dumps(r)
        with self.assertRaisesRegex(ContractError,'CLARIFY'):self.run_validation()
    def test_protected_question(self):
        self.protection['forbidden_normalized_questions']=[normalized('Question?')]
        with self.assertRaises(ContractError):self.run_validation()
    def test_protected_answer(self):
        self.protection['forbidden_answer_digests']=[digest('supported')]
        with self.assertRaises(ContractError):self.run_validation()
    def test_duplicate_across_splits(self):
        with self.assertRaises(ContractError):validate_serialized_rows([self.row,copy.deepcopy(self.row)],self.manifest,self.protection,self.contract)
    def test_missing_serialized_approval(self):
        self.manifest['approved_payload_digests']={}
        with self.assertRaises(ContractError):self.run_validation()
    def test_missing_frozen_denylist(self):
        self.protection['forbidden_normalized_questions']=[]
        with self.assertRaises(ContractError):self.run_validation()
    def test_system_prompt(self):
        self.row['messages'][0]['content']='changed'
        with self.assertRaises(ContractError):self.run_validation()
if __name__=='__main__':unittest.main()
