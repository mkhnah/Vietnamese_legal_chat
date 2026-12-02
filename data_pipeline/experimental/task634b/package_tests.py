import unittest,tempfile,zipfile,hashlib,json,subprocess,sys
from pathlib import Path
from .common import *
from .portable_readiness import verify
class PortableTests(unittest.TestCase):
    def setUp(self):
        self.r=read(DOCS/'portable_package_report_v2.json');self.t=tempfile.TemporaryDirectory(prefix='task634b-package-test-');self.addCleanup(self.t.cleanup);self.d=Path(self.t.name)
        self.archive=ROOT/self.r['archive'];self.assertEqual(sha(self.archive),self.r['archive_sha256'])
        with zipfile.ZipFile(self.archive) as z:
            for n in z.namelist():self.assertFalse(Path(n).is_absolute());self.assertNotIn('..',Path(n).parts)
            z.extractall(self.d)
    def test_exact_package_and_manifest(self):
        r=verify(self.d,self.r['package_manifest_digest']);self.assertEqual(r['files'],78);self.assertEqual(r['approved_training_payloads'],0)
    def test_no_benchmark_or_preview_payload_in_execution_code(self):
        needles=[q['question'].encode() for q in lines(DATA/'active_benchmark_candidates.jsonl')]
        with zipfile.ZipFile(self.archive) as z:
            for n in z.namelist():
                self.assertFalse(n.endswith('.jsonl'));self.assertNotIn('authoring.py',n)
                if n.endswith('.py'):
                    raw=z.read(n);self.assertFalse(any(s in raw for s in needles))
    def test_wrong_manifest_pin_fails(self):
        with self.assertRaises(ValueError):verify(self.d,'0'*64)
    def test_file_tamper_fails(self):
        p=self.d/'README.txt';p.write_text('TAMPER')
        with self.assertRaises(ValueError):verify(self.d,self.r['package_manifest_digest'])
    def test_unknown_file_fails(self):
        (self.d/'unregistered.txt').write_text('fixture')
        with self.assertRaises(ValueError):verify(self.d,self.r['package_manifest_digest'])
    def test_standalone_script_reports_missing_runtime_not_gpu_success(self):
        p=subprocess.run([sys.executable,'-B',str(self.d/'portable_readiness.py'),'--package-root',str(self.d),'--expected-manifest',self.r['package_manifest_digest'],'--model-path',str(self.d/'NO_WEIGHTS')],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr);x=json.loads(p.stdout);self.assertFalse(x['runtime']['model']['exact_weights']);self.assertFalse(x['runtime']['backward_executed']);self.assertFalse(x['runtime']['training_executed']);self.assertEqual(x['package']['training_status'],'BLOCKED')
if __name__=='__main__':unittest.main()
