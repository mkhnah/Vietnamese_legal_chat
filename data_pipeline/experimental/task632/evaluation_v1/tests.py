"""Meaningful metric-denominator, restoration attribution and trace-reuse checks."""
import unittest
from data_pipeline.experimental.task631.core import ContractError
from data_pipeline.experimental.task631b.runner import validate_saved_trace
from .runner import metrics,facet_coverage,raw_redundancy

def sp(a,b):return {'source_id':'s','source_hash':'h','start':a,'end':b}
def chunk(cid,a,b):return {'chunk_id':cid,'spans':[sp(a,b)]}

class ScoringTests(unittest.TestCase):
    def setUp(self):self.q={'canonical_evidence':[sp(0,10)],'required_legal_facets':[{'facet':'condition','evidence_spans':[sp(0,10)]}]}
    def test_union_not_chunk_count_controls_recall(self):
        ranked=[chunk('a',0,5),chunk('b',5,10)]
        self.assertEqual(metrics(self.q,ranked,1,ranked,True)['recall'],0)
        self.assertEqual(metrics(self.q,ranked,2,ranked,True)['recall'],1)
    def test_unknown_denominator_does_not_become_zero(self):
        r=metrics(self.q,[],5,[],False)
        self.assertIsNone(r['recall']);self.assertIsNone(r['canonical_coverage']);self.assertIsNone(facet_coverage(self.q,[],False))
    def test_facet_requires_full_span(self):
        self.assertEqual(facet_coverage(self.q,[sp(0,9)],True),0)
        self.assertEqual(facet_coverage(self.q,[sp(0,10)],True),1)
    def test_actual_and_padded_precision_separate(self):
        ranked=[chunk('a',0,10)];r=metrics(self.q,ranked,5,ranked,True)
        self.assertEqual(r['precision'],1);self.assertEqual(r['precision_padded'],.2)
    def test_redundancy_cannot_inflate_union(self):
        self.assertEqual(raw_redundancy([chunk('a',0,10),chunk('b',0,10)]),.5)
    def test_tampered_reused_trace_rejected(self):
        with self.assertRaises(ContractError):validate_saved_trace({'status':'OK','trace_integrity':'bad'}, {}, {'question_id':'x','payload_digest':'y'})

if __name__=='__main__':unittest.main()
