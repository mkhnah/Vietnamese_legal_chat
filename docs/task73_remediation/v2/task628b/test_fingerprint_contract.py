"""Independent regression of the v1 JSON-string versus evidence raw hash boundary."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import hashlib
import json
import unicodedata
import unittest
from reconcile_fingerprints import ROOT,BASE,v1_digest,prepare


class FingerprintContractTests(unittest.TestCase):
    def test_json_string_and_raw_utf8_are_different_domains(self):
        text='Điều 41. Mục tiêu'
        self.assertNotEqual(v1_digest(text),hashlib.sha256(text.encode()).hexdigest())

    def test_nfc_strip_contract(self):
        self.assertEqual(v1_digest(' '+unicodedata.normalize('NFD','Điều 41')+'\n'),v1_digest('Điều 41'))

    def test_all_actual_v1_fingerprints(self):
        corrected,outputs=prepare()
        self.assertEqual(corrected['source_fingerprint_mismatches'],[])
        checks=corrected['source_fingerprint_verification']['checks']
        self.assertEqual(len(checks),2452)
        self.assertTrue(all(r['verified'] for r in checks))
        for path,data in outputs.items():self.assertEqual((ROOT/path).read_bytes(),data)

    def test_verified_supersedes_pinned_first_pass(self):
        verified=json.loads((ROOT/BASE/'legacy_benchmark_leakage_audit_verified.json').read_text())
        ref=verified['supersedes']
        self.assertEqual(hashlib.sha256((ROOT/ref['path']).read_bytes()).hexdigest(),ref['sha256'])
        self.assertEqual(verified['source_fingerprint_verification']['actual_mismatches'],0)


if __name__=='__main__':unittest.main()
