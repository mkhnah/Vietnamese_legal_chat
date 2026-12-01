"""Task633 contract tests. Synthetic responses are in-memory fixtures, never inference evidence."""
import json,unittest,tempfile
from unittest.mock import patch
from .common import *
from .pipeline import *
from .review import blind_dataset
from .finetuning import audit_rows

class GenerationContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tok=QwenTokenizer();cls.contract=load_contract();cls.requests=lines(DATA/'requests.jsonl')
        cls.queries=lines(FREEZE/'approved_development.jsonl');cls.cfg=config()
    def test_actual_tokenizer_origin(self):
        self.assertTrue(self.tok.tokenizer.is_fast)
        for name,spec in self.tok.identity['files'].items():
            expected=spec['sha256'] if isinstance(spec,dict) else spec
            self.assertEqual(sha(TOKENIZER/name),expected)
    def test_matrix_exact(self):
        from collections import Counter
        self.assertEqual(Counter(r['group'] for r in self.requests),{g:24 for g in self.cfg['modes']})
        self.assertEqual(len({r['request_id'] for r in self.requests}),144)
        self.assertTrue(all(r['status']=='PREPARED_NOT_GENERATED' for r in self.requests))
    def test_request_binding(self):
        for r in self.requests:self.assertEqual(r['request_digest'],digest({k:v for k,v in r.items() if k!='request_digest'}))
    def test_real_prompt_counts(self):
        for r in self.requests:
            self.assertEqual(self.tok.prompt_count(r['messages']),r['context']['budget']['prompt_tokens'])
            self.assertEqual(budget(r['messages'][1]['content'].split('Câu hỏi: ',1)[1].split('\nEvidence:\n',1)[0],r['context']['text'],self.tok,self.cfg),r['context']['budget'])
            self.assertTrue(r['context']['budget']['within_budget'])
    def test_no_reference_or_facet_input(self):
        qs={q['question_id']:q for q in self.queries}
        for r in self.requests:
            self.assertEqual(r['messages'],messages(qs[r['question_id']]['question'],r['context']['text']))
            self.assertNotIn('reference_answer_proposal',canonical(r['messages']).decode())
            self.assertNotIn('required_legal_facets',canonical(r['messages']).decode())
    def test_oracle_role_not_implemented_retrieval(self):
        roles={r['oracle_evidence_role'] for r in self.requests if r['group']=='G5'}
        self.assertEqual(roles,{'ANSWER_SUPPORT','CLARIFICATION_RATIONALE_NOT_ANSWER_SUPPORT','UNANSWERABLE_RATIONALE_NOT_ANSWER_SUPPORT'})
    def test_no_rag_has_no_references(self):
        for r in self.requests:
            if r['group']=='G0':self.assertEqual(r['context']['references'],[]);self.assertIn('evidence_mode=NONE',r['messages'][1]['content'])
    def test_reference_spans_and_labels(self):
        for r in self.requests:
            for i,ref in enumerate(r['context']['references'],1):
                self.assertEqual(ref['label'],'S'+str(i));validate_span(ref['span'],self.contract['sources'])
    def test_whole_oracle_bundle_overflow_fails(self):
        with self.assertRaises(ContractError):assemble_generation('Câu hỏi',[],self.contract,self.tok,{**self.cfg,'context_tokens':1},self.queries[0]['canonical_evidence'])
    def test_json_parser_semantics_unknown(self):
        refs=next(r['context']['references'] for r in self.requests if r['group']=='G1')
        raw=json.dumps({'answer':'SYNTHETIC test only','citations':['S1'],'answerability_response':'ANSWER','missing_information':[]})
        out=parse_response(raw,refs,self.contract)
        self.assertTrue(out['technical_citation_valid']);self.assertEqual(out['legal_correctness'],'UNKNOWN_REQUIRES_REVIEW')
    def test_unknown_citation_not_approved(self):
        out=parse_response(json.dumps({'answer':'fixture','citations':['S999'],'answerability_response':'ANSWER','missing_information':[]}),[],self.contract,True)
        self.assertFalse(out['technical_citation_valid']);self.assertEqual(out['unknown_citation_labels'],['S999'])
    def test_parser_rejects_duplicate_keys(self):
        with self.assertRaises(ContractError):parse_response('{"answer":"a","answer":"b"}',[],self.contract)
    def test_parser_rejects_bad_schema(self):
        for raw in ['not JSON','[]','{"answer":NaN}','{"answer":"fixture"}']:
            with self.assertRaises(ContractError):parse_response(raw,[],self.contract)
    def test_empty_review_prohibited(self):
        with self.assertRaises(ContractError):blind_dataset([],self.requests,self.queries,self.contract)
    def fixture_trace(self,r,raw='SYNTHETIC in-memory fixture only'):
        t={'request_id':r['request_id'],'request_digest':r['request_digest'],'question_id':r['question_id'],'group':r['group'],
           'inference':{'raw_text':raw},'generation_called':True,'status':'GENERATED_PARSE_FAILURE','parse_error':'synthetic test'}
        t['trace_integrity']=digest(t);return t
    def test_blind_dedup_retains_context_mapping(self):
        qid=self.requests[0]['question_id'];rs=[r for r in self.requests if r['question_id']==qid]
        traces=[self.fixture_trace(r) for r in rs];data,private=blind_dataset(traces,self.requests,self.queries,self.contract)
        self.assertEqual(len(data['groups']),1);self.assertEqual(sum(map(len,private.values())),6)
        self.assertGreater(len(private),1);self.assertFalse(data['authenticated_approval'])
        for ctx in data['groups'][0]['context_variants']:
            self.assertFalse(ctx['human_review']['saved']);self.assertTrue(all(v is None for v in ctx['human_review']['scores'].values()))
        ui=canonical(data).decode()
        for field in ('"group":','"request_id":','"model":'):self.assertNotIn(field,ui)
    def test_review_rejects_fake_inference_marker(self):
        t=self.fixture_trace(self.requests[0]);t['generation_called']=False;t['trace_integrity']=digest({k:v for k,v in t.items() if k!='trace_integrity'})
        with self.assertRaises(ContractError):blind_dataset([t],self.requests,self.queries,self.contract)
    def test_review_rejects_trace_tampering(self):
        t=self.fixture_trace(self.requests[0]);t['inference']['raw_text']='changed'
        with self.assertRaises(ContractError):blind_dataset([t],self.requests,self.queries,self.contract)
    def test_actual_response_mask_and_eos(self):
        row={'messages':[{'role':'system','content':'Chỉ là fixture kiểm thử.'},{'role':'user','content':'Câu hỏi giả lập không dùng để huấn luyện.'},{'role':'assistant','content':'Câu trả lời giả lập.'}], 'metadata':{}}
        fs,summary=audit_rows([row],self.tok.tokenizer);f=fs[0]
        prompt=self.tok.tokenizer.apply_chat_template(row['messages'][:-1],tokenize=True,add_generation_prompt=True)
        self.assertTrue(all(x==-100 for x in f['labels'][:len(prompt)]))
        supervised=[x for x in f['labels'] if x!=-100]
        self.assertEqual(supervised[-1],self.tok.tokenizer.eos_token_id)
        self.assertEqual(self.tok.tokenizer.decode(supervised[:-1]),row['messages'][-1]['content'])
        self.assertGreater(summary['supervised_tokens'],0)
    def test_sft_overlength_fails_without_truncation(self):
        row={'messages':[{'role':'user','content':'Fixture?'},{'role':'assistant','content':'Fixture.'}]}
        with self.assertRaises(ContractError):audit_rows([row],self.tok.tokenizer,max_length=1)
    def test_model_probe_blocker_no_fallback(self):
        from .runtime import probe
        with tempfile.TemporaryDirectory() as folder:
            r=probe(folder);self.assertEqual(r['status'],'BLOCKED');self.assertIn('MODEL_WEIGHTS_MISSING',r['blockers']);self.assertFalse(r['generation_called'])
    def test_outside_publication_denied(self):
        with self.assertRaises(ContractError):write_bytes(Path('/tmp/task633_unapproved_output'),b'no')
    def test_live_orchestration_stops_before_retrieval(self):
        with patch(__package__+'.guard.check'),patch(__package__+'.runtime.probe',return_value={'blockers':['NO_WEIGHTS']}),patch(__package__+'.pipeline.live_retrieve') as retrieve:
            with self.assertRaises(ContractError):answer_question('Q','E1','missing','manifest','pin','pin')
            retrieve.assert_not_called()
    def test_blind_review_rejects_wrong_question_binding(self):
        t=self.fixture_trace(self.requests[0]);t['question_id']=self.requests[1]['question_id']
        t['trace_integrity']=digest({k:v for k,v in t.items() if k!='trace_integrity'})
        with self.assertRaises(ContractError):blind_dataset([t],self.requests,self.queries,self.contract)
    def test_padding_keeps_eos_and_masks_only_padding(self):
        from llm_finetuning_serving.finetune.data_preprocessing import AssistantCollator
        rows=[{'messages':[{'role':'user','content':'Fixture?'},{'role':'assistant','content':answer}]} for answer in ('Ngắn.','Một câu trả lời giả lập dài hơn chỉ để kiểm thử padding.')]
        fs,_=audit_rows(rows,self.tok.tokenizer);batch=AssistantCollator(self.tok.tokenizer.pad_token_id)(fs)
        for i,f in enumerate(fs):
            n=len(f['input_ids']);self.assertEqual(batch['labels'][i,:n].tolist(),f['labels'])
            self.assertTrue(all(x==-100 for x in batch['labels'][i,n:].tolist()))
    def test_untrusted_model_manifest_rejected_before_load(self):
        from .runtime import LocalBaseModel
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'manifest.json';p.write_text(json.dumps({'model':MODEL,'revision':REVISION,'project_adapter':None,'files':{}}))
            with self.assertRaises(ContractError):LocalBaseModel(folder,p,'not-a-trusted-digest')
    def test_notebooks_compile_but_have_never_executed(self):
        for p in (DOCS/'notebooks').glob('*.ipynb'):
            nb=read(p)
            for i,cell in enumerate(nb['cells']):
                if cell['cell_type']=='code':
                    self.assertIsNone(cell['execution_count']);self.assertEqual(cell['outputs'],[])
                    compile(''.join(cell['source']),str(p)+':'+str(i),'exec')
    def test_historical_guard_rejects_wrong_trust_root(self):
        from .guard import historical
        with patch(__package__+'.guard.strict_load',return_value={'files':{},'tampered':True}):
            with self.assertRaises(ContractError):historical()

if __name__=='__main__':unittest.main()
