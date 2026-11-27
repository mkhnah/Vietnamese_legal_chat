"""Canonical interval metrics. UNKNOWN is null; chunk relevance is only diagnostic."""
import math
from .core import ContractError,union
from .context import compact

def length(spans):return sum(s['end']-s['start'] for s in compact(spans))
def overlap(a,b):
    if a['source_id']!=b['source_id']:return 0
    if a['source_hash']!=b['source_hash']:raise ContractError('cross-snapshot relevance')
    return max(0,min(a['end'],b['end'])-max(a['start'],b['start']))
def intersection_size(left,right):return sum(overlap(a,b) for a in compact(left) for b in compact(right))
def full(required,got):return intersection_size(required,got)==length(required)
def gain(chunk,required):
    if not intersection_size(chunk['spans'],required):return 0
    return 2 if any(full([s],chunk['spans']) for s in required) else 1

def evaluate(ranked,required,k,universe=None,status='KNOWN'):
    if type(k) is not int or k<1:raise ContractError('k must be positive')
    keys=('recall','precision','precision_padded','mrr','ndcg','canonical_coverage','complete_required_evidence')
    if status!='KNOWN' or not required:
        return {**dict.fromkeys(keys,None),'status':'UNKNOWN' if status!='KNOWN' else 'NOT_APPLICABLE','required_count':len(required)}
    # Dedup repeated chunks before ranking; overlap cannot inflate canonical coverage.
    seen=set();unique=[]
    for c in ranked:
        if c['chunk_id'] not in seen:seen.add(c['chunk_id']);unique.append(c)
    rows=unique[:k];got=[s for c in rows for s in c['spans']]
    req=list({(s['source_id'],s['source_hash'],s['start'],s['end']):s for s in required}.values())
    grades=[gain(c,req) for c in rows];hits=sum(g>0 for g in grades)
    dcg=lambda gs:sum((2**g-1)/math.log2(i+2) for i,g in enumerate(gs))
    ndcg=None
    if universe is not None:
        qrels={c['chunk_id']:gain(c,req) for c in universe}
        if any(c['chunk_id'] not in qrels for c in rows):raise ContractError('ranked chunk outside qrel universe')
        ideal=dcg(sorted(qrels.values(),reverse=True)[:k])
        ndcg=dcg(grades)/ideal if ideal else None
    return {'recall':sum(full([s],got) for s in req)/len(req),'precision':hits/len(rows) if rows else 0.0,
            'precision_padded':hits/k,'mrr':next((1/(i+1) for i,g in enumerate(grades) if g),0.0),'ndcg':ndcg,
            'canonical_coverage':intersection_size(got,req)/length(req),'complete_required_evidence':int(full(req,got)),
            'required_count':len(req),'returned_count':len(rows),'status':'KNOWN','ndcg_scope':'chunk_diagnostic_variant_specific'}

def efficiency(context,required,tokenizer,status='KNOWN'):
    if status!='KNOWN' or not required:return None
    total=context['token_count']
    if not total:return 0.0
    useful=set()
    for a,b in tokenizer.offsets(context['text']):
        for seg in context['segments']:
            # Tokens fully contained in a canonical segment only; synthetic headers count in denominator.
            if seg['context_start']<=a<b<=seg['context_end']:
                s=seg['span'];mapped={**s,'start':s['start']+a-seg['context_start'],'end':s['start']+b-seg['context_start']}
                if full([mapped],required):useful.add((mapped['source_id'],mapped['start'],mapped['end']))
    return len(useful)/total
