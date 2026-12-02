from data_pipeline.experimental.task634.common import ROOT,DOCS as PARENT_DOCS,DATA as PARENT_DATA,CODE as PARENT_CODE,HRDATA,FINAL,ContractError,canonical,digest,sha,read,lines,inventory,safe,REVIEW_PIN
from data_pipeline.experimental.task634.common import write as parent_write
DOCS=PARENT_DOCS/'adjudication_v1';DATA=PARENT_DATA/'adjudication_v1';CODE=PARENT_CODE/'adjudication_v1'
PARENT_PIN='5bf9058cbf45beab7e8f444bf1c2b92a7c1f1f3b4356c3a53916de68dad3ed7f'
RECEIPT_PIN='12740b40c2c1b1aac877d772ca522d4b6f705387f9a836190c81fe592e7b7317'
def write(path,raw):
    if not any(path.is_relative_to(p) for p in (DOCS,DATA,CODE)):raise ContractError('outside new adjudication namespace')
    parent_write(path,raw)
def publish(path,obj):write(path,canonical(obj)+b'\n')
def prior():
    m=read(PARENT_DOCS/'extension_manifest.json')
    if digest(m)!=PARENT_PIN:raise ContractError('parent Task634 seal mismatch')
    old={**m['historical_files'],**m['extension_files']};before=read(DOCS/'pre_task_snapshot.json')['files']
    if not set(old)<=set(before):raise ContractError('missing historical parent path')
    for p,h in {**before,**old}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('historical drift '+p)
    from data_pipeline.experimental.task634.common import prior as older
    return {**older(),'parent_task634_files_matched':len(before),'parent_task634_literal_digest_match':True}
