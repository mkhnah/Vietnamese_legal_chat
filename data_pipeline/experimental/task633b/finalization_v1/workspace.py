from .common import *
def build():
    data=read(DATA/'review/blind_dataset.json')
    if data['actual_trace_count']!=24 or sum(len(g['context_variants']) for g in data['groups'])!=24:raise ContractError('pilot inventory')
    if digest({k:v for k,v in data.items() if k!='dataset_digest'})!=data['dataset_digest']:raise ContractError('pilot digest')
    text=(CODE/'review_template.html').read_text().replace('DATA_JSON',canonical(data).decode().replace('<','\\u003c'))
    write(DOCS/'blind_generation_review.html',text.encode())
    return {'one_workspace':str((DOCS/'blind_generation_review.html').relative_to(ROOT)),'outputs':24,'unique_answer_groups':len(data['groups']),'human_reviews':0}
if __name__=='__main__':print(canonical(build()).decode())
