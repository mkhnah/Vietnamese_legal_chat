"""Fetch only five small tokenizer assets, verified against frozen Task72 hashes. Never weights."""
import urllib.request
from .common import *

def restore():
    manifest=read(ROOT/'docs/task72_audit/tokenizer_manifest.json')
    if (manifest['model'],manifest['revision'])!=(MODEL,REVISION):raise ContractError('legacy tokenizer identity mismatch')
    if set(manifest['files'])!={'tokenizer.json','tokenizer_config.json','special_tokens_map.json','vocab.json','merges.txt'}:
        raise ContractError('unexpected tokenizer-only allowlist')
    for name,info in manifest['files'].items():
        p=TOKENIZER/name
        if p.exists():
            if sha(p)!=info['sha256']:raise ContractError('tokenizer tampered')
            continue
        url=f'https://huggingface.co/{MODEL}/resolve/{REVISION}/{name}'
        with urllib.request.urlopen(url,timeout=45) as response:raw=response.read(info['bytes']+1)
        if len(raw)!=info['bytes'] or __import__('hashlib').sha256(raw).hexdigest()!=info['sha256']:
            raise ContractError('downloaded tokenizer bytes differ from historical pin: '+name)
        write_bytes(p,raw)
    publish(TOKENIZER/'task72_tokenizer_manifest.json',manifest)
    return {'model':MODEL,'revision':REVISION,'files':manifest['files'],'weights_downloaded':False,'historical_hashes_matched':5}

if __name__=='__main__':print(canonical(restore()).decode())
