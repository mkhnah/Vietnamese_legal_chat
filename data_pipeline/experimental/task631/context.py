"""Budgeted canonical context assembly; provenance is separate from synthetic headings."""
from .core import ContractError,validate_span,span,union
from .chunking import header

def compact(spans):
    groups={}
    for s in spans: groups.setdefault((s['source_id'],s['source_hash']),[]).append((s['start'],s['end']))
    return [{'source_id':rid,'source_hash':h,'start':a,'end':b} for (rid,h),ints in sorted(groups.items()) for a,b in union(ints)]

def render(spans,sources):
    text='';segments=[]
    for s in compact(spans):
        r=sources[s['source_id']];head=header(r)+f"[span {s['start']}:{s['end']}]\n"
        text+=head;start=len(text);body=validate_span(s,sources);text+=body
        segments.append({'context_start':start,'context_end':len(text),'span':s})
        text+='\n\n'
    return text,segments

def assemble(chunks,contract,tokenizer,budget,restore=True,dependencies=(),siblings=()):
    if type(budget) is not int or budget<0:raise ContractError('invalid budget')
    kept=[];events=[];unresolved=[];selected=[]
    sources=contract['sources'];units=contract['evidence']
    for c in chunks:
        retrieved=c['spans']; additions=[]
        for s in retrieved:validate_span(s,sources)
        if restore:
            for eid in c['evidence_unit_ids']:
                u=units[eid]
                # Restore complete affected clauses, including subject, introduction and all points.
                if u['type']=='CLAUSE':additions.append(('parent_context',u['span']))
            for sid in {s['source_id'] for s in retrieved}:
                for u in contract['by_source'][sid]:
                    if u['type']=='UNNUMBERED' and u['parent'] and units[u['parent']]['type'] in ('ARTICLE','SUPPLEMENT'):
                        additions.append(('article_intro_or_unnumbered_context',u['span']))
        for kind,items in [('dependency_expansion',dependencies),('optional_sibling',siblings)]:
            for item in items:
                if item.get('trigger_source_id') not in {s['source_id'] for s in retrieved}:continue
                eid=item.get('evidence_id')
                if eid not in units:
                    unresolved.append({'kind':kind,'reference':item,'status':'UNKNOWN'});continue
                additions.append((kind,units[eid]['span']))
        unresolved.extend(c['restoration']['unresolved_references'])
        bundle=compact(retrieved+[s for _,s in additions]);proposed=compact(kept+bundle)
        text,segs=render(proposed,sources);tokens=tokenizer.count(text)
        if tokens>budget:
            events.append({'chunk_id':c['chunk_id'],'status':'SKIPPED_OVER_BUDGET','required_tokens':tokens,'budget':budget,'retrieved':retrieved,'restored':additions})
            continue
        kept=proposed;selected.append(c['chunk_id'])
        events.append({'chunk_id':c['chunk_id'],'status':'INCLUDED','retrieved':retrieved,'restored':additions})
    text,segs=render(kept,sources)
    return {'text':text,'segments':segs,'spans':kept,'token_count':tokenizer.count(text) if text else 0,'tokenizer':tokenizer.identity,
            'budget':budget,'restoration_enabled':restore,'selected_chunk_ids':selected,'events':events,
            'unresolved_references':unresolved,'legal_completeness':'UNKNOWN','overflow':any(e['status']=='SKIPPED_OVER_BUDGET' for e in events)}
