"""Task631B adversarial guard/import/tokenizer checks and opt-in actual live indexes."""
import copy,datetime,json,os,tempfile,unittest
from pathlib import Path
from data_pipeline.experimental.task631b.runtime import *
from data_pipeline.experimental.task631b.guard import verify,inventory,BASELINE,GUARD
from data_pipeline.experimental.task631b.review_import import import_value,CHECKS,FIELDS,CANDIDATES,strict_load
from data_pipeline.experimental.task631.chunking import split_source,validate_chunks
from data_pipeline.experimental.task631.context import assemble
from data_pipeline.experimental.task631b.retrieval import BM25,Dense,EmbeddingCache,HybridAdapter,rrf,location
from tests.test_task631_harness import fixture
from tests import test_v1_baseline as baseline_tests

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.f=baseline_tests.BaselineFixtures();self.f.setUp();self.addCleanup(self.f.doCleanups);self.root=self.f.root
        p=self.root/BASELINE;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(self.f.manifest))
        p=self.root/GUARD;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/GUARD).read_bytes())
        p=self.root/'docs/research_alignment/one.md';p.parent.mkdir(parents=True);p.write_text('authorized')
        old={p:sha(self.root/p) for p in inventory(self.root)}
        self.m={'version':'task631b-extension-1','historical_files':old,'new_files':{},'baseline_manifest_sha256':sha(self.root/BASELINE),'legacy_guard_sha256':sha(self.root/GUARD),'legacy_exact_extensions':{p:h for p,h in old.items() if p.startswith('docs/research_alignment/')}}
    def test_extended_pass_strict_still_fails(self):
        r=verify(self.root,self.m,digest(self.m));self.assertEqual(r['extended_status'],'PASS');self.assertEqual(r['strict_legacy_exit_code'],1)
    def test_historical_modification(self):
        self.f.source.write_text('tamper')
        with self.assertRaises(ContractError):verify(self.root,self.m,digest(self.m))
    def test_new_unauthorized_v2_file(self):
        p=self.root/'data_pipeline/data/v2/rogue.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text('{}')
        self.assertEqual(verify(self.root,self.m,digest(self.m))['extended_status'],'FAIL')
    def test_new_unauthorized_code(self):
        (self.root/'rogue.py').write_text('bad');self.assertEqual(verify(self.root,self.m,digest(self.m))['extended_status'],'FAIL')
    def test_manifest_tamper(self):
        h=digest(self.m);self.m['new_files']['rogue']='0'*64
        with self.assertRaises(ContractError):verify(self.root,self.m,h)
    def test_traversal(self):
        self.m['new_files']['docs/../escape']='0'*64
        with self.assertRaises(ContractError):verify(self.root,self.m,digest(self.m))
    def test_absolute(self):
        self.m['new_files']['/tmp/escape']='0'*64
        with self.assertRaises(ContractError):verify(self.root,self.m,digest(self.m))
    def test_symlink(self):
        p=self.root/'data_pipeline/experimental/task631b/alias';p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(self.f.source);self.m['new_files'][str(p.relative_to(self.root))]=sha(p)
        with self.assertRaises(ContractError):verify(self.root,self.m,digest(self.m))
    def test_symlink_ancestor_escape(self):
        p=self.root/'data_pipeline/experimental/task631b/escape';p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to('/tmp',target_is_directory=True);self.m['new_files'][str(p.relative_to(self.root))+'/anything']='0'*64
        with self.assertRaises(ContractError):verify(self.root,self.m,digest(self.m))
    def test_registered_new_artifact_passes(self):
        p=self.root/'data_pipeline/experimental/task631b/new.py';p.parent.mkdir(parents=True,exist_ok=True);p.write_text('authorized')
        self.m['new_files'][str(p.relative_to(self.root))]=sha(p);self.assertEqual(verify(self.root,self.m,digest(self.m))['extended_status'],'PASS')
    def test_registered_new_artifact_hash_tamper(self):
        p=self.root/'data_pipeline/experimental/task631b/new.py';p.parent.mkdir(parents=True,exist_ok=True);p.write_text('authorized')
        self.m['new_files'][str(p.relative_to(self.root))]=sha(p);p.write_text('tamper')
        with self.assertRaises(ContractError):verify(self.root,self.m,digest(self.m))
    def test_unexpected_protected_document(self):
        (self.root/'docs/rogue.md').write_text('bad');self.assertEqual(verify(self.root,self.m,digest(self.m))['extended_status'],'FAIL')

class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.qs=lines(CANDIDATES);cls.contract=load_contract()
    def setUp(self):
        self.value={'version':'task631-review-1','dataset_digest':digest(self.qs),'authenticated_approval':False,'is_gold':False,'training_export_eligible':False,'records':[{'question_id':q['question_id'],'payload_digest':q['payload_digest'],**dict.fromkeys(FIELDS),'checks':dict.fromkeys(CHECKS),'saved':False} for q in self.qs]}
    def imported(self):return import_value(self.value,self.qs,self.contract)
    def synthetic_saved_fixture(self):
        r=self.value['records'][0];r.update(reviewer='SYNTHETIC TEST FIXTURE',review_timestamp='2026-11-27T21:00:00+07:00',scope='fixture only',decision='ACCEPT_AS_DEVELOPMENT',rationale='fixture',limitations='fixture',checks=dict.fromkeys(CHECKS,'OK'),saved=True);return r
    def test_pending_stays_pending(self):self.assertEqual(self.imported()['counts'],{'HUMAN_REVIEW_PENDING':24})
    def test_exact_candidate_digest(self):
        self.value['records'][0]['payload_digest']='bad'
        with self.assertRaises(ContractError):self.imported()
    def test_duplicate_ids(self):
        self.value['records'][1]=copy.deepcopy(self.value['records'][0])
        with self.assertRaises(ContractError):self.imported()
    def test_no_fake_gold(self):
        self.value['is_gold']=True
        with self.assertRaises(ContractError):self.imported()
    def test_blank_reviewer_rejected(self):
        self.synthetic_saved_fixture()['reviewer']=' '
        with self.assertRaises(ContractError):self.imported()
    def test_timezone_required(self):
        self.synthetic_saved_fixture()['review_timestamp']='2026-11-27T21:00:00'
        with self.assertRaises(ContractError):self.imported()
    def test_impossible_date(self):
        self.synthetic_saved_fixture()['review_timestamp']='2026-02-30T21:00:00+07:00'
        with self.assertRaises(ContractError):self.imported()
    def test_accept_issue_rejected(self):
        self.synthetic_saved_fixture()['checks'][CHECKS[0]]='ISSUE'
        with self.assertRaises(ContractError):self.imported()
    def test_correction_separate_pending_payload(self):
        r=self.synthetic_saved_fixture();r.update(decision='NEEDS_CORRECTION',correction_proposal='SYNTHETIC fixture correction')
        before=copy.deepcopy(self.qs);report=self.imported();self.assertEqual(self.qs,before);self.assertEqual(report['revision_proposals'][0]['review_status'],'PENDING_REVIEW_OF_NEW_PAYLOAD');self.assertFalse(report['is_gold'])
    def test_facet_tampering_rejected(self):
        qs=copy.deepcopy(self.qs);qs[0]['required_legal_facets'][0]['facet']='tamper'
        with self.assertRaises(ContractError):import_value(self.value,qs,self.contract)
    def test_answerability_tampering_rejected(self):
        qs=copy.deepcopy(self.qs);qs[0]['answerability']='GOLD'
        with self.assertRaises(ContractError):import_value(self.value,qs,self.contract)
    def test_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.json';p.write_text('{"a":1,"a":2}')
            with self.assertRaises(ContractError):strict_load(p)
    def test_valid_fixture_remains_development_unauthenticated(self):
        self.synthetic_saved_fixture();r=self.imported();self.assertFalse(r['training_export_eligible']);self.assertEqual(r['reviewer_authentication'],'NOT_AUTHENTICATED_SELF_DECLARED')

class TokenizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.tok=Tokenizer()
    def test_real_three_chunkers_exact_unicode(self):
        c=fixture()
        for strategy in ('fixed','recursive','structure'):
            rows=split_source(c,c['sources']['S1'],strategy,self.tok,55,5);self.assertEqual(validate_chunks(rows,c,self.tok,55)['source_coverage'],1)
    def test_real_budget_includes_special_tokens(self):
        c=fixture();rows=split_source(c,c['sources']['S1'],'structure',self.tok,55,5)
        for budget in (0,50,150,1024):
            context=assemble(rows,c,self.tok,budget);self.assertLessEqual(context['token_count'],budget)
    def test_long_source_not_truncated_by_tokenizer(self):self.assertGreater(self.tok.count('sinh viên '*10000),8192)
    def test_model_identity(self):self.assertEqual(self.tok.identity['revision'],REVISION);self.assertEqual(self.tok.count(''),2)
    def test_isolation_paths(self):
        with self.assertRaises(ContractError):location('../legacy','dense')

class TraceIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.identity={'config':'fixture'};self.q={'question_id':'fixture','payload_digest':'fixture'};self.trace={'run_identity':digest(self.identity),**self.q,'scientific_result':False,'status':'OK','retrieved':[]}
        self.trace['trace_integrity']=digest(self.trace)
    def test_resume_payload_corruption_rejected(self):
        from data_pipeline.experimental.task631b.runner import validate_saved_trace
        validate_saved_trace(self.trace,self.identity,self.q);self.trace['retrieved']=['invented']
        with self.assertRaises(ContractError):validate_saved_trace(self.trace,self.identity,self.q)
    def test_stale_resume_identity_rejected(self):
        from data_pipeline.experimental.task631b.runner import validate_saved_trace
        with self.assertRaises(ContractError):validate_saved_trace(self.trace,{'config':'changed'},self.q)

class PersistedVectorTests(unittest.TestCase):
    def test_actual_qdrant_reopen_exact_cache_and_corruption_detection(self):
        import numpy as np
        from qdrant_client import QdrantClient,models
        from unittest.mock import patch
        from types import SimpleNamespace
        from data_pipeline.experimental.task631b.retrieval import point_id
        with tempfile.TemporaryDirectory() as folder,patch('data_pipeline.experimental.task631b.retrieval.DATA',Path(folder).resolve()):
            cache=EmbeddingCache('cpu');vector=np.zeros(1024,dtype='float32');vector[0]=1
            class SyntheticFixtureEncoder:
                def encode(self,texts):return np.asarray([vector for _ in texts])
            cache.vectors(['SYNTHETIC TEMP FIXTURE'],SyntheticFixtureEncoder())
            path=str(Path(folder)/'qdrant');client=QdrantClient(path=path);collection='synthetic_fixture'
            client.create_collection(collection,vectors_config=models.VectorParams(size=1024,distance=models.Distance.COSINE))
            doc={'chunk_id':'fixture','chunk_text':'SYNTHETIC TEMP FIXTURE'}
            client.upsert(collection,points=[models.PointStruct(id=point_id('fixture'),vector=vector.tolist(),payload=doc)],wait=True);client.close()
            client=QdrantClient(path=path);obj=SimpleNamespace(client=client,collection=collection,documents={'fixture':doc},cache=cache)
            self.assertEqual(len(Dense.verify_points(obj)),1)
            bad=vector.copy();bad[0]=0;bad[1]=1
            client.upsert(collection,points=[models.PointStruct(id=point_id('fixture'),vector=bad.tolist(),payload=doc)],wait=True);client.close()
            client=QdrantClient(path=path);obj.client=client
            try:
                with self.assertRaises(ContractError):Dense.verify_points(obj)
            finally:client.close();cache.close()

@unittest.skipUnless(os.getenv('TASK631B_LIVE')=='1','requires completed isolated live indexes')
class LiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.pool=ModelPool(device=os.getenv('TASK631B_DEVICE','cpu'));cls.cache=EmbeddingCache(device=os.getenv('TASK631B_DEVICE','cpu'));cls.tok=Tokenizer();cls.contract=load_contract()
    @classmethod
    def tearDownClass(cls):cls.cache.close()
    def test_all_variants_actual_rank_filter_rrf_mapping(self):
        for strategy in ('fixed','recursive','structure'):
            cp=DATA/'chunks'/strategy/'chunks.jsonl';m=read(cp.with_name('manifest.json'));docs={r['chunk_id']:r for r in lines(cp)}
            bm=BM25(cp,m);dense=Dense(cp,m,self.pool,self.cache)
            try:
                hybrid=HybridAdapter(dense,bm,docs,100);q='người lao động thử việc';a=dense.search(q,100);b=bm.search(q,100);actual=hybrid.search(q,15)
                self.assertEqual(actual,rrf(a,b,docs,15));self.assertTrue(a);self.assertTrue(b)
                self.assertEqual(actual,hybrid.search(q,15))
                for engine in (bm,dense,hybrid):
                    self.assertEqual(engine.search(' ',5),[]);self.assertEqual(engine.search(q,5,'not_a_domain'),[])
                    results=engine.search(q,5,'labor');self.assertTrue(results)
                    for r in results:self.assertEqual(r['metadata'],docs[r['chunk_id']]);self.assertEqual(r['metadata']['domain'],'labor')
                validate_chunks(list(docs.values()),self.contract,self.tok,600)
                self.assertEqual(str(next(self.pool.get().parameters()).dtype),'torch.float32');self.assertEqual(self.pool.get().max_seq_length,self.tok.limit)
                lengths=self.pool.get().tokenizer([d['chunk_text'] for d in docs.values()],truncation=False,return_length=True)['length']
                self.assertEqual(lengths,[d['token_count'] for d in docs.values()]);self.assertLessEqual(max(lengths),600)
            finally:dense.close()
    def test_actual_missing_branch_propagates(self):
        cp=DATA/'chunks/fixed/chunks.jsonl';m=read(cp.with_name('manifest.json'));bm=BM25(cp,m)
        with self.assertRaises(RuntimeBlocked):HybridAdapter(None,bm,bm.documents).search('thử việc',5)

if __name__=='__main__':unittest.main()
