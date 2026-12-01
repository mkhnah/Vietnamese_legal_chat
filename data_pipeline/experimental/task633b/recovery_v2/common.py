from data_pipeline.experimental.task633b.common import ROOT,DATA as BASE_DATA,DOCS as BASE_DOCS,CODE as BASE_CODE,OLD_DATA,PRIOR_PIN,ContractError,canonical,digest,sha,read,lines,load_contract,FREEZE,write,publish
from pathlib import Path
DATA=BASE_DATA
DOCS=BASE_DOCS/'recovery_v2'
CODE=BASE_CODE/'recovery_v2'
PARENT_PIN='87a5b93769f443311d3630d794b047c89ae4b744d887b7102616e9a6dd8aa45b'

def prior():
    from data_pipeline.experimental.task631b.guard import safe
    m=read(BASE_DOCS/'extension_manifest.json')
    if digest(m)!=PARENT_PIN:raise ContractError('v1 seal mismatch')
    snapshot=read(DOCS/'pre_task_snapshot.json')['files']
    for p,h in {**m['files'],**snapshot}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('v1/history drift: '+p)
    from data_pipeline.experimental.task633b.common import prior as older
    old=older();old.update(recovery_parent_files_matched=len(snapshot),v1_seal_digest_match=True)
    return old
