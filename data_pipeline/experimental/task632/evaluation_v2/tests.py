import unittest
from data_pipeline.experimental.task632.evaluation_v1.tests import ScoringTests
from .runner import contexts_equal
class ReplayTests(unittest.TestCase):
 def test_json_array_roundtrip_preserves_exact_context(self):
  self.assertTrue(contexts_equal({'events':[('parent',{'start':0,'end':10})]}, {'events':[['parent',{'end':10,'start':0}]]}))
 def test_actual_changed_span_rejected(self):
  self.assertFalse(contexts_equal({'events':[('parent',{'start':0,'end':10})]}, {'events':[['parent',{'end':9,'start':0}]]}))
if __name__=='__main__':unittest.main()
