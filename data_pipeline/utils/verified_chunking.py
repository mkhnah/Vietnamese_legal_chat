"""Lossless contiguous source spans for the rebuilt official-source corpus.

No set-of-words equivalence, reconstructed clauses, or exception allowlist is
accepted as proof of preservation. Concatenating spans reproduces the source.
"""
import re


def split_verified_record(record, tokenizer, max_tokens=800, target_tokens=600):
    from data_pipeline.utils.structure_aware_chunker import (
        inject_context_header, extract_context_header, count_tokens, generate_chunk_id)
    if tokenizer is None:
        raise ValueError('Verified production export requires the real BAAI/bge-m3 tokenizer')
    text=record['full_content']
    def size(value):
        return count_tokens(inject_context_header(record,value),tokenizer)
    if size(text)<=max_tokens:
        spans=[(0,len(text))]
    else:
        spans=[]; start=0
        while start<len(text):
            if not text[start:].strip():
                spans[-1]=(spans[-1][0],len(text));break
            if size(text[start:])<=target_tokens:
                spans.append((start,len(text)));break
            # Binary search whitespace boundaries; never delete punctuation,
            # reorder points, or silently cut an oversized source paragraph.
            ends=[start+m.end() for m in re.finditer(r'\s+',text[start:])]
            ends.append(len(text))
            lo,hi=0,len(ends)-1;best=None
            while lo<=hi:
                mid=(lo+hi)//2
                if size(text[start:ends[mid]])<=target_tokens:
                    best=ends[mid];lo=mid+1
                else:
                    hi=mid-1
            if best is None:
                raise ValueError('Source unit exceeds token budget: '+record['record_id'])
            # Prefer an explicit source paragraph/clause boundary reasonably
            # near the target. The remainder retains the same original text.
            legal=[start+m.end() for m in re.finditer(r'\n(?=(?:\d+\.|[a-zđ]\))\s)',text[start:best])]
            if legal and size(text[start:legal[-1]])>=target_tokens*0.55:
                best=legal[-1]
            spans.append((start,best));start=best
    clauses=[]
    for clause in record.get('clauses',[]):
        match=re.search(r'(?m)^'+re.escape(str(clause['clause_number']))+r'\.\s*',text)
        if match:
            clauses.append((match.start(),clause['clause_number']))
    out=[]
    for i,(start,end) in enumerate(spans):
        body=text[start:end];full=inject_context_header(record,body)
        clause_ids=[num for j,(cs,num) in enumerate(clauses)
                    if cs<end and (clauses[j+1][0] if j+1<len(clauses) else len(text))>start]
        level='article' if len(spans)==1 else 'clause_group' if len(clause_ids)>1 else 'point_group' if clause_ids else 'sentence_fallback'
        chunk={k:record.get(k) for k in ('law_id','law_name','domain','part','chapter','section','is_annex',
            'annex_title','article_number','article_title','status','source_file','source_hash')}
        chunk.update(chunk_id=generate_chunk_id(record,level,'' if len(spans)==1 else f'part{i+1}'),
            chunk_index=i+1,total_chunks=len(spans),chunk_level=level,chunk_header=extract_context_header(full),
            chunk_text=full,token_count=count_tokens(full,tokenizer),clause_ids=clause_ids,
            point_ids=re.findall(r'(?m)^([a-zđ])\)\s',body),
            source_char_span={'start':start,'end':end},token_count_method='BAAI/bge-m3 tokenizer',
            source_record_id=record['record_id'])
        for key in ('record_type','source_url','source_span','source_artifacts','source_content_sha256',
            'source_verification','version_kind','temporal_scope','current_law_eligible','validity_as_of',
            'version_relationships','source_tables','table_serialization','document_component_id','template_id',
            'content_kind','valid_from','valid_to'):
            if key in record:chunk[key]=record[key]
        out.append(chunk)
    return out
