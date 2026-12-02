# Optional code-only recovery check trên session cũ

Upload `task634b_execution_code_v2.zip` vào `/content` rồi chạy cell dưới. Chỉ kiểm package/runtime/assets, không inference/backward/train; không cần cài dependency, tải weights hoặc restart. Chưa có approved training payload nên không dùng archive này để thay full sealed repository ở notebook stage6.

```python
from pathlib import Path
import hashlib,zipfile,uuid,subprocess,json
archive=Path('/content/task634b_execution_code_v2.zip')
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='c4410581499fe030b525e1530289fb62331d9549cab96235bd449a733133ed38'
root=Path('/content')/('task634b_code_'+uuid.uuid4().hex)
root.mkdir()
with zipfile.ZipFile(archive) as z:
    for n in z.namelist():
        assert not Path(n).is_absolute() and '..' not in Path(n).parts
    z.extractall(root)
state=Path('/content')/('task634b_readiness_'+uuid.uuid4().hex)
state.mkdir()
py=Path('/content/task633b_venv/bin/python')
assert py.is_file(), 'reuse exact existing venv; no install is attempted'
p=subprocess.run([str(py),'-B',str(root/'portable_readiness.py'),
    '--package-root',str(root),'--expected-manifest','23d478f3e415b0af79a77aa86693f59e598087e4ffd3988fd1e9b021e43e54fb',
    '--model-path','/content/task633b_exact_model'],text=True,capture_output=True)
(state/'stdout.log').write_text(p.stdout)
(state/'stderr.log').write_text(p.stderr)
print(p.stdout);print(p.stderr);print('Full logs:',state)
assert p.returncode==0
# Preserve even failure logs before leaving the session.
logzip=state.with_suffix('.zip')
with zipfile.ZipFile(logzip,'x') as z:
    for f in state.iterdir():
        if f.is_file():z.write(f,f.name)
print('Export logs:',logzip)
```

Nếu assertion ở cuối cell dừng trước zip, có thể chạy riêng đoạn logzip để lưu logs; giữ nguyên notebook session output khi lỗi xảy ra trước subprocess. Cell12 của notebook13-stage export STATE độc lập sau failure. Không đụng previous Task633B startup logs, weights hoặc run-state namespaces.
