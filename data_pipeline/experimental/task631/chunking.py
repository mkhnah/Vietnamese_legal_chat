"""Three token-aware strategies with lossless canonical spans and bounded rendering."""
from .core import ContractError,digest,text_hash,span,validate_span,union
import re
import statistics

STRATEGIES=('fixed','recursive','structure')
DEFAULT_SEPARATORS=(r'\n\s*\n',r'\n',r'(?<=[.!?;])\s+',r'\s+')

def header(s):
    return f"[{s['document_number']} | {s['title']} | {s['source_id']}]\n"

def make_chunk(contract,s,strategy,config,a,b,index,continuation):
    us=[u for u in contract['by_source'][s['source_id']] if u['span']['start']<b and u['span']['end']>a]
    # Root units map identity but must never automatically expand every hit to a full article.
    children=[u for u in us if u['type'] not in ('ARTICLE','SUPPLEMENT')]
    parents=sorted({u['parent'] for u in children if u['parent']})
    body=s['text'][a:b];synthetic=header(s)
    identity={'strategy':strategy,'config':config,'source_id':s['source_id'],'source_hash':s['source_hash'],'spans':[[a,b]]}
    return {'chunk_id':'T631-'+digest(identity),'strategy':strategy,'source_id':s['source_id'],'source_hash':s['source_hash'],
        'spans':[span(s,a,b)],'evidence_unit_ids':[u['id'] for u in us],'parent_references':parents,
        'restoration':{'parent_candidates':parents,'explicit_dependencies':[],'unresolved_references':s['dependencies'],'semantic_completeness':'UNKNOWN'},
        'synthetic_header':synthetic,'body':body,'chunk_text':synthetic+body,'content_hash':text_hash(synthetic+body),
        'chunk_index':index,'continuation':continuation,'domain':s['domain'],'law_id':s['document_number'],
        'law_name':s['title'],'article_number':s['article_number'],
        'clause_ids':sorted({str(u['clause_id']).split('::CLAUSE-')[-1] for u in us if u['clause_id'] is not None}),
        'point_ids':sorted({str(u['point_id']).split('::POINT-')[-1] for u in us if u['point_id'] is not None})}

def split_source(contract,s,strategy,tokenizer,size=600,overlap=60,separators=DEFAULT_SEPARATORS):
    if strategy not in STRATEGIES or type(size) is not int or size<1 or type(overlap) is not int or not 0<=overlap<size:
        raise ContractError('invalid chunk configuration')
    config={'size':size,'overlap':overlap,'separators':list(separators),'tokenizer':tokenizer.identity}
    text=s['text'];n=len(text);h=header(s)
    if tokenizer.count(h)>=size: raise ContractError('header exceeds token limit')
    offsets=tokenizer.offsets(text)
    boundaries=sorted({0,n,*[b for a,b in offsets]})
    structural=set()
    for u in contract['by_source'][s['source_id']]:
        if u['type'] in ('CLAUSE','POINT','UNNUMBERED'):
            structural.update((u['span']['start'],u['span']['end']))
    boundary_sets=([sorted(structural)] if strategy=='structure' else [])
    if strategy in ('structure','recursive'):
        boundary_sets += [[m.end() for m in re.finditer(pattern,text)] for pattern in separators]
    a=0;out=[]
    while a<n:
        # Exact recount after proposed token offsets prevents normalization/header overrun.
        eligible=[b for b in boundaries if b>a]
        lo,hi=0,len(eligible)-1;best=None
        while lo<=hi:
            mid=(lo+hi)//2;b=eligible[mid]
            if tokenizer.count(h+text[a:b])<=size:best=b;lo=mid+1
            else:hi=mid-1
        if best is None:
            # A tokenizer token may span a very long source run. Character fallback is explicit.
            best=a+1
            if tokenizer.count(h+text[a:best])>size:raise ContractError('unrepresentable source unit')
        if best<n and strategy!='fixed':
            for bs in boundary_sets:
                choices=[b for b in bs if a<b<=best and tokenizer.count(text[a:b])>=max(1,(size-tokenizer.count(h))//2)]
                if choices:
                    best=max(choices);break
        # Keep trailing whitespace in the source span even though it may have no tokens.
        if not text[best:].strip() and tokenizer.count(h+text[a:])<=size:best=n
        crossing=[u['id'] for u in contract['by_source'][s['source_id']] if u['type'] not in ('ARTICLE','SUPPLEMENT') and u['span']['start']<best<u['span']['end']]
        chunk=make_chunk(contract,s,strategy,config,a,best,len(out),{'split_units':crossing,'is_continuation':a>0,'fallback':bool(crossing)})
        chunk['token_count']=tokenizer.count(chunk['chunk_text'])
        if chunk['token_count']>size:raise ContractError('chunk token overflow')
        out.append(chunk)
        if best==n:break
        if overlap:
            local=[x for x,y in offsets if a<x<best]
            next_a=local[max(0,len(local)-overlap)] if local else best
            a=next_a if next_a>a else best
        else:a=best
    for i,c in enumerate(out):
        c['continuation']['previous_chunk_id']=out[i-1]['chunk_id'] if i else None
        c['continuation']['next_chunk_id']=out[i+1]['chunk_id'] if i+1<len(out) else None
    return out

def validate_chunks(chunks,contract,tokenizer=None,max_tokens=None):
    ids=set();covered={};occurrences=0
    for c in chunks:
        if c['chunk_id'] in ids:raise ContractError('duplicate chunk ID')
        ids.add(c['chunk_id'])
        body=''.join(validate_span(s,contract['sources']) for s in c['spans'])
        if body!=c['body'] or c['chunk_text']!=c['synthetic_header']+body or text_hash(c['chunk_text'])!=c['content_hash']:
            raise ContractError('citation reconstruction/content hash mismatch')
        primary=contract['sources'].get(c['source_id'])
        if not primary or c['source_hash']!=primary['source_hash'] or c['spans'][0]['source_id']!=c['source_id']:
            raise ContractError('chunk source identity mismatch')
        if c['law_id']!=primary['document_number'] or c['article_number']!=primary['article_number'] or c['domain']!=primary['domain'] or c['synthetic_header']!=header(primary):
            raise ContractError('citation metadata mismatch')
        expected=[u for sid in {sp['source_id'] for sp in c['spans']} for u in contract['by_source'][sid] if any(u['span']['source_id']==sp['source_id'] and u['span']['start']<sp['end'] and u['span']['end']>sp['start'] for sp in c['spans'])]
        if set(c['evidence_unit_ids'])!={u['id'] for u in expected}:
            raise ContractError('incorrect canonical evidence mapping')
        parents=sorted({u['parent'] for u in expected if u['type'] not in ('ARTICLE','SUPPLEMENT') and u['parent']})
        if c['parent_references']!=parents or c['restoration']['parent_candidates']!=parents:
            raise ContractError('incorrect canonical parent mapping')
        if c['clause_ids']!=sorted({str(u['clause_id']).split('::CLAUSE-')[-1] for u in expected if u['clause_id'] is not None}) or c['point_ids']!=sorted({str(u['point_id']).split('::POINT-')[-1] for u in expected if u['point_id'] is not None}):
            raise ContractError('incorrect clause/point citation')
        for eid in c['evidence_unit_ids']+c['parent_references']:
            if eid not in contract['evidence']:raise ContractError('orphan evidence ID')
        for s in c['spans']:
            covered.setdefault(s['source_id'],[]).append([s['start'],s['end']]);occurrences+=s['end']-s['start']
        if tokenizer and (tokenizer.count(c['chunk_text'])!=c['token_count'] or (max_tokens and c['token_count']>max_tokens)):
            raise ContractError('wrong token count/overflow')
    if set(covered)!=set(contract['sources']):raise ContractError('source universe mismatch')
    for sid,s in contract['sources'].items():
        if union(covered[sid])!=[[0,len(s['text'])]]:raise ContractError('silent source loss')
    total=sum(len(s['text']) for s in contract['sources'].values());counts=sorted(c['token_count'] for c in chunks)
    return {'source_count':len(covered),'source_coverage':1.0,'chunks':len(chunks),'duplicate_or_orphan_ids':0,
        'redundancy':(occurrences-total)/total,'tokens':{'min':min(counts),'max':max(counts),'mean':statistics.mean(counts),'median':statistics.median(counts),'p95':counts[__import__('math').ceil(.95*len(counts))-1]}}
