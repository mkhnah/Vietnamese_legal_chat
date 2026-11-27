"""Task631 regression tests: only temporary fixtures are mutated; runtime tests skip honestly."""
import ast
import copy
import dataclasses
import importlib.util
import json
import logging
import math
from pathlib import Path
import subprocess
import tempfile
import typing
import unittest
from unittest.mock import patch
from data_pipeline.experimental.task631.core import *
from data_pipeline.experimental.task631.chunking import split_source,validate_chunks,STRATEGIES
from data_pipeline.experimental.task631.context import assemble
from data_pipeline.experimental.task631.metrics import evaluate,efficiency,intersection_size
from data_pipeline.experimental.task631.retrieval import rrf,HybridAdapter,location,check_identity,BM25Adapter
from data_pipeline.experimental.task631.runner import query_trace,validate_candidate,EXPERIMENTS,run
from data_pipeline.experimental.task631.guard import verify_extension,BASELINE,GUARD


def fixture():
    text='Điều 1. Tài sản thuê\n1. Bên thuê phải giữ gìn tài sản.\na) Sửa chữa nhỏ.\nb) Không chịu trách nhiệm về hao mòn tự nhiên.\n2. Bên cho thuê bảo đảm sử dụng ổn định.\n'
    s={'source_id':'S1','source_hash':text_hash(text),'text':text,'document_id':'D1','document_number':'1/2020','title':'Fixture','article_number':1,'domain':'housing','dependencies':[]}
    a=text.index('1. ');b=text.index('2. ');pa=text.index('a)');pb=text.index('b)')
    units=[('root','ARTICLE',0,len(text),None),('intro','UNNUMBERED',0,a,'root'),('c1','CLAUSE',a,b,'root'),('p1','POINT',pa,pb,'c1'),('p2','POINT',pb,b,'c1'),('c2','CLAUSE',b,len(text),'root')]
    us=[{'id':i,'type':t,'span':span(s,a,b),'parent':p,'clause_id':'S1::CLAUSE-1' if i in ('c1','p1','p2') else None,'point_id':'S1::POINT-b' if i=='p2' else None} for i,t,a,b,p in units]
    return {'sources':{'S1':s},'by_source':{'S1':us},'evidence':{u['id']:u for u in us},'corpus_hash':digest([s['source_hash']])}

def chunks(c=None,strategy='fixed',size=55,overlap=0):
    c=c or fixture();return split_source(c,c['sources']['S1'],strategy,DiagnosticTokenizer(),size,overlap)
def ranked(c,score=1):return {'chunk_id':c['chunk_id'],'metadata':c,'score':score}

class ContractTests(unittest.TestCase):
    def test_real_admitted_source_contract(self):
        c=load_contract();self.assertEqual(len(c['sources']),1540);self.assertEqual(len(c['evidence']),16009)
        self.assertFalse(any('QD_2699' in x for x in c['sources']))
    def test_source_hash_rejected(self):
        c=fixture();s=span(c['sources']['S1'],0,5);s['source_hash']='bad'
        with self.assertRaises(ContractError):validate_span(s,c['sources'])
    def test_unknown_source_rejected(self):
        c=fixture();s=span(c['sources']['S1'],0,5);s['source_id']='QD_2699'
        with self.assertRaises(ContractError):validate_span(s,c['sources'])
    def test_span_bounds_unicode_and_identity(self):
        c=fixture();s=c['sources']['S1'];self.assertEqual(validate_span(span(s,0,4),c['sources']),'Điều')
        for a,b in [(-1,2),(1,1),(0,999),(True,3)]:
            with self.subTest(a=a,b=b),self.assertRaises(ContractError):validate_span(span(s,a,b),c['sources'])
    def test_pin_rejects_substituted_projection(self):
        with patch('data_pipeline.experimental.task631.core.file_hash',return_value='0'*64),self.assertRaises(ContractError):load_contract()

class ChunkTests(unittest.TestCase):
    def test_all_variants_cover_and_reconstruct(self):
        c=fixture()
        for strategy in STRATEGIES:
            with self.subTest(strategy=strategy):
                cs=chunks(c,strategy,size=35);stats=validate_chunks(cs,c,DiagnosticTokenizer(),35)
                self.assertEqual(stats['source_coverage'],1);self.assertGreater(len(cs),1)
    def test_outputs_deterministic(self):
        for s in STRATEGIES:self.assertEqual(chunks(strategy=s),chunks(strategy=s))
    def test_ids_differ_across_variants(self):self.assertNotEqual(chunks()[0]['chunk_id'],chunks(strategy='recursive')[0]['chunk_id'])
    def test_overlap_no_source_loss(self):
        c=fixture();cs=chunks(c,size=35,overlap=8);r=validate_chunks(cs,c);self.assertGreater(r['redundancy'],0)
    def test_bad_configuration_rejected(self):
        for size,overlap in [(0,0),(5,5),(30,-1)]:
            with self.subTest(size=size),self.assertRaises(ContractError):chunks(size=size,overlap=overlap)
    def test_duplicate_ids_rejected(self):
        c=fixture();cs=chunks(c)
        with self.assertRaises(ContractError):validate_chunks(cs+[cs[0]],c)
    def test_orphan_unit_rejected(self):
        c=fixture();cs=chunks(c);cs[0]['evidence_unit_ids'].append('invented')
        with self.assertRaises(ContractError):validate_chunks(cs,c)
    def test_wrong_existing_parent_rejected(self):
        c=fixture();cs=chunks(c);cs[0]['parent_references']=['c2']
        with self.assertRaises(ContractError):validate_chunks(cs,c)
    def test_wrong_clause_citation_rejected(self):
        c=fixture();cs=chunks(c);cs[0]['clause_ids']=['999']
        with self.assertRaises(ContractError):validate_chunks(cs,c)
    def test_missing_exception_chunk_rejected(self):
        c=fixture();cs=chunks(c)
        with self.assertRaises(ContractError):validate_chunks(cs[:-1],c)
    def test_wrong_subject_or_citation_text_rejected(self):
        c=fixture();cs=chunks(c);cs[0]['body']=cs[0]['body'].replace('thuê','bán')
        with self.assertRaises(ContractError):validate_chunks(cs,c)
    def test_source_universe_contamination_rejected(self):
        c=fixture();cs=chunks(c);cs[0]['spans'][0]['source_id']='unadmitted'
        with self.assertRaises(ContractError):validate_chunks(cs,c)
    def test_oversize_provision_continuations(self):
        cs=chunks(size=35);self.assertTrue(any(c['continuation']['fallback'] for c in cs));self.assertEqual(cs[1]['continuation']['previous_chunk_id'],cs[0]['chunk_id'])
    def test_headers_separate_from_canonical_body(self):
        c=fixture();ch=chunks(c)[0];self.assertEqual(ch['body'],validate_span(ch['spans'][0],c['sources']));self.assertNotEqual(ch['body'],ch['chunk_text'])

class ContextTests(unittest.TestCase):
    def test_empty_context_uses_no_budget(self):
        class SpecialTokens(DiagnosticTokenizer):
            def count(self,text):return super().count(text)+2
        self.assertEqual(assemble([],fixture(),SpecialTokens(),0)['token_count'],0)
    def test_restores_intro_subject_and_exception(self):
        c=fixture();hit=next(x for x in chunks(c,size=35) if 'Sửa' in x['body'])
        result=assemble([hit],c,DiagnosticTokenizer(),500,True)
        self.assertIn('Bên thuê phải',result['text']);self.assertIn('hao mòn tự nhiên',result['text']);self.assertIn('Điều 1.',result['text'])
    def test_restoration_ablation_changes_context(self):
        c=fixture();hit=chunks(c,size=35)[1]
        a=assemble([hit],c,DiagnosticTokenizer(),500,False);b=assemble([hit],c,DiagnosticTokenizer(),500,True)
        self.assertLessEqual(a['token_count'],b['token_count']);self.assertNotEqual(a['spans'],b['spans'])
    def test_no_silent_truncation_under_budget(self):
        c=fixture();r=assemble(chunks(c),c,DiagnosticTokenizer(),5)
        self.assertEqual(r['text'],'');self.assertTrue(r['overflow']);self.assertEqual(r['token_count'],0)
    def test_dedup_context_spans(self):
        c=fixture();cs=chunks(c);a=assemble(cs,c,DiagnosticTokenizer(),500);b=assemble(cs+cs,c,DiagnosticTokenizer(),500)
        self.assertEqual(a['text'],b['text'])
    def test_unknown_dependency_not_certified(self):
        c=fixture();r=assemble(chunks(c),c,DiagnosticTokenizer(),500,dependencies=[{'trigger_source_id':'S1','evidence_id':'missing'}])
        self.assertTrue(r['unresolved_references']);self.assertEqual(r['legal_completeness'],'UNKNOWN')
    def test_explicit_sibling_logged_separately(self):
        c=fixture();r=assemble(chunks(c)[:1],c,DiagnosticTokenizer(),500,False,siblings=[{'trigger_source_id':'S1','evidence_id':'c2'}])
        self.assertEqual(r['events'][0]['restored'][0][0],'optional_sibling')
    def test_context_citation_offsets_exact(self):
        c=fixture();r=assemble(chunks(c),c,DiagnosticTokenizer(),500)
        for seg in r['segments']:self.assertEqual(r['text'][seg['context_start']:seg['context_end']],validate_span(seg['span'],c['sources']))

class MetricTests(unittest.TestCase):
    def setUp(self):
        self.c=fixture();self.s=self.c['sources']['S1'];self.req=[span(self.s,0,10),span(self.s,20,30)]
    def doc(self,id,a,b):return {'chunk_id':id,'spans':[span(self.s,a,b)]}
    def test_perfect_retrieval(self):
        ds=[self.doc('a',0,10),self.doc('b',20,30)];r=evaluate(ds,self.req,2,ds)
        for k in ('recall','precision','mrr','ndcg','canonical_coverage','complete_required_evidence'):self.assertEqual(r[k],1)
    def test_partial_evidence_hand_calculated(self):
        ds=[self.doc('a',0,5)];r=evaluate(ds,self.req,1,ds);self.assertEqual(r['recall'],0);self.assertEqual(r['canonical_coverage'],.25);self.assertEqual(r['precision'],1)
    def test_missing_required_unit(self):
        r=evaluate([self.doc('a',0,10)],self.req,1);self.assertEqual(r['recall'],.5);self.assertEqual(r['complete_required_evidence'],0)
    def test_overlap_union_not_inflated(self):
        ds=[self.doc('a',0,8),self.doc('b',4,10)];r=evaluate(ds,self.req,2);self.assertEqual(r['canonical_coverage'],.5);self.assertEqual(r['recall'],.5)
    def test_duplicate_evidence_no_inflation(self):
        a=self.doc('a',0,10);r=evaluate([a,a],self.req+self.req,3);self.assertEqual(r['recall'],.5);self.assertEqual(r['returned_count'],1)
    def test_irrelevant_then_relevant_mrr_ndcg(self):
        ds=[self.doc('a',40,45),self.doc('b',0,10)];r=evaluate(ds,self.req,2,ds)
        self.assertEqual(r['mrr'],.5);self.assertAlmostEqual(r['ndcg'],1/math.log2(3));self.assertEqual(r['precision'],.5)
    def test_empty_results(self):
        r=evaluate([],self.req,5,[self.doc('a',0,10)]);self.assertEqual(r['recall'],0);self.assertEqual(r['ndcg'],0)
    def test_unknown_is_null(self):
        r=evaluate([],self.req,5,status='UNKNOWN');self.assertIsNone(r['recall']);self.assertIsNone(r['canonical_coverage'])
    def test_unanswerable_empty_gold_not_one(self):self.assertIsNone(evaluate([],[],5)['recall'])
    def test_conflicting_hash_rejected(self):
        bad=self.doc('a',0,10);bad['spans'][0]['source_hash']='bad'
        with self.assertRaises(ContractError):evaluate([bad],self.req,1)
    def test_efficiency_excludes_headers(self):
        c=fixture();r=assemble(chunks(c),c,DiagnosticTokenizer(),500);v=efficiency(r,[span(self.s,0,len(self.s['text']))],DiagnosticTokenizer());self.assertGreater(v,0);self.assertLess(v,1)
    def test_negative_interval_rejected(self):
        with self.assertRaises(ContractError):union([[-1,4]])

class RetrievalTests(unittest.TestCase):
    def setUp(self):self.docs={c['chunk_id']:c for c in chunks(size=35)};self.cs=list(self.docs.values())
    def test_rrf_formula_one_based(self):
        a,b=self.cs[:2];r=rrf([ranked(b),ranked(a)],[ranked(a)],self.docs,5);self.assertEqual(r[0]['chunk_id'],a['chunk_id']);self.assertAlmostEqual(r[0]['score'],1/62+1/61)
    def test_duplicates_keep_original_ranks(self):
        a,b=self.cs[:2];r=rrf([ranked(a),ranked(a),ranked(b)],[],self.docs,5);self.assertEqual(r[1]['dense_rank'],3)
    def test_rrf_ties_stable(self):
        a,b=self.cs[:2];r=rrf([ranked(a)],[ranked(b)],self.docs,5);self.assertEqual([x['chunk_id'] for x in r],sorted([a['chunk_id'],b['chunk_id']]))
    def test_rrf_nonfinite_and_conflict(self):
        for r in [ranked(self.cs[0],float('nan')),{'chunk_id':self.cs[0]['chunk_id'],'score':1,'metadata':{}}]:
            with self.subTest(row=r),self.assertRaises(ContractError):rrf([r],[],self.docs,5)
    def test_missing_branch_error_not_empty(self):
        class Bad:
            def search(self,*args):raise RuntimeBlocked('offline')
        with self.assertRaises(RuntimeBlocked):HybridAdapter(Bad(),Bad(),self.docs).search('query',3)
    def test_empty_query_does_not_touch_branches(self):self.assertEqual(HybridAdapter(None,None,self.docs).search(' ',3),[])
    def test_index_isolation_rejects_legacy(self):
        with self.assertRaises(ContractError):location('legal_scoped_collection','dense')
        self.assertTrue(location('fixed','dense').is_relative_to(DATA))
    def test_invalid_index_manifest(self):
        with self.assertRaises(ContractError):check_identity({'identity':{'strategy':'fixed'}},{'strategy':'structure'})
    def test_legacy_actual_rrf_equivalence(self):
        # Execute only the frozen dependency-free definitions, not a mock formula.
        names={'SearchResult','HybridSearchResult','RetrievalError','MetadataConflictError','_canonical','reciprocal_rank_fusion'}
        tree=ast.parse((ROOT/'backend/src/search.py').read_text());nodes=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in names]
        g={'dataclass':dataclasses.dataclass,'asdict':dataclasses.asdict,'Any':typing.Any,'Sequence':typing.Sequence,'Mapping':typing.Mapping,'json':json,'math':math,'copy':copy,'LOGGER':logging.getLogger('legacy_rrf_test'),'RRF_K':60,'FINAL_TOP_K':15}
        exec(compile(ast.Module(body=nodes,type_ignores=[]),'<frozen-legacy-rrf>','exec'),g)
        for dl,bl in [([0,1],[1,0]),([0,0,1],[]),([],[1]),([],[])]:
            a=[ranked(self.cs[i]) for i in dl];b=[ranked(self.cs[i]) for i in bl]
            convert=lambda rs:[g['SearchResult'](r['chunk_id'],r['metadata']['chunk_text'],r['score'],r['metadata']) for r in rs]
            expected=g['reciprocal_rank_fusion'](convert(a),convert(b),canonical_documents=self.docs,top_k=15)
            actual=rrf(a,b,self.docs,15)
            self.assertEqual([(r.chunk_id,r.score) for r in expected],[(r['chunk_id'],r['score']) for r in actual])

class RunnerTests(unittest.TestCase):
    def test_nine_cells(self):self.assertEqual(len(EXPERIMENTS),9);self.assertEqual(EXPERIMENTS['E9'],('structure','hybrid'))
    def test_synthetic_end_to_end_trace_reproducible(self):
        c=fixture();cs=chunks(c);docs={x['chunk_id']:x for x in cs}
        class FixedFixture:
            def search(self,*args):return [ranked(x) for x in cs]
        q={'question_id':'synthetic','payload_digest':'fixture','question':'fixture','canonical_evidence':[span(c['sources']['S1'],0,10)],'evidence_status':'KNOWN'}
        cfg={'depth':100,'top_k':[1,3],'budgets':[60,500],'restore':True}
        a=query_trace(q,FixedFixture(),docs,c,DiagnosticTokenizer(),cfg);b=query_trace(q,FixedFixture(),docs,c,DiagnosticTokenizer(),cfg)
        self.assertEqual(a['deterministic_digest'],b['deterministic_digest']);self.assertFalse(a['scientific_result'])
    def test_stale_candidate_digest(self):
        c=fixture();q={'payload_digest':'bad'}
        with self.assertRaises(ContractError):validate_candidate(q,c)
    def test_official_evaluation_disabled(self):
        with self.assertRaises(ContractError):run(DATA,Path('none'),'test',{'mode':'official'},DiagnosticTokenizer())

class ExtensionTests(unittest.TestCase):
    def setUp(self):
        import tests.test_v1_baseline as old
        self.fixture=old.BaselineFixtures();self.fixture.setUp();self.addCleanup(self.fixture.doCleanups)
        self.root=self.fixture.root
        p=self.root/GUARD;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/GUARD).read_bytes())
        p=self.root/BASELINE;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(self.fixture.manifest))
        ext=self.root/'docs/research_alignment/one.md';ext.parent.mkdir(parents=True);ext.write_text('authorized')
        self.reg={'version':'task631-exact-extension-1','baseline_manifest_sha256':file_hash(self.root/BASELINE),'guard_sha256':file_hash(self.root/GUARD),'exact_files':{'docs/research_alignment/one.md':file_hash(ext)}}
    def test_exact_extension_preserves_strict_status(self):
        r=verify_extension(self.root,self.reg,digest(self.reg));self.assertTrue(r['registered_extension_valid']);self.assertFalse(r['strict_original_compatible'])
    def test_modified_historical_file_still_fails(self):
        self.fixture.source.write_text('tampered');r=verify_extension(self.root,self.reg,digest(self.reg));self.assertFalse(r['historical_byte_integrity']);self.assertFalse(r['registered_extension_valid'])
    def test_unregistered_new_file_still_fails(self):
        (self.root/'docs/research_alignment/other.md').write_text('not registered');self.assertFalse(verify_extension(self.root,self.reg,digest(self.reg))['registered_extension_valid'])
    def test_changed_extension_fails(self):
        (self.root/'docs/research_alignment/one.md').write_text('changed')
        with self.assertRaises(ContractError):verify_extension(self.root,self.reg,digest(self.reg))
    def test_invalid_registration_digest(self):
        with self.assertRaises(ContractError):verify_extension(self.root,self.reg,'0'*64)
    def test_no_wildcard_registration(self):
        self.reg['exact_files']={'docs/research_alignment/*':'0'*64}
        with self.assertRaises(ContractError):verify_extension(self.root,self.reg,digest(self.reg))

class RuntimeAvailabilityTests(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec('pyvi') and importlib.util.find_spec('rank_bm25'),'PyVi/rank_bm25 unavailable; real BM25 smoke blocked')
    def test_real_bm25_import(self):
        from backend.src.search import BM25SearchEngine
        self.assertTrue(BM25SearchEngine)
    @unittest.skipUnless(importlib.util.find_spec('qdrant_client') and importlib.util.find_spec('torch'),'Qdrant/Torch unavailable; real dense/hybrid smoke blocked')
    def test_real_dense_import(self):
        from qdrant_client import QdrantClient
        self.assertTrue(QdrantClient)

if __name__=='__main__':unittest.main()
