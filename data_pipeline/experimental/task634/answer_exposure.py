"""Complete bounded lexical answer/peer screen; shared legal quotations are not automatic question leakage."""
from collections import defaultdict,Counter
import json
from .audit import payloads,historical_texts,normalized,shingles,question
from .common import *
def run():
    selected=payloads()[1];history,catalog,_=historical_texts();answers=[];index=defaultdict(set);exact=defaultdict(list)
    for i,r in enumerate(history):
        text=r['answer'];mode='REFERENCE_OR_LEGACY_OUTPUT'
        if r['kind']=='ACTUAL_GENERATION':
            try:value=json.loads(text)
            except ValueError:value=None
            if isinstance(value,dict) and isinstance(value.get('answer'),str):text=value['answer'];mode='JSON_ANSWER_DIAGNOSTIC_NOT_PRIMARY_SCHEMA_VERDICT'
            else:mode='UNPARSEABLE_RAW_ONLY_NO_SEMANTIC_REPAIR'
        norm=normalized(text);ss=shingles(text);answers.append((norm,ss,mode))
        exact[norm].append(i)
        for s in ss:index[s].add(i)
    rows=[]
    for b,p in selected:
        text=p['proposed_answer'];norm=normalized(text);ss=shingles(text);poss=set()
        for s in ss:poss|=index.get(s,set())
        near=[]
        for j in sorted(poss):
            score=len(ss&answers[j][1])/len(ss|answers[j][1]) if ss|answers[j][1] else 0
            if score>=.7:near.append({'kind':history[j]['kind'],'id':history[j]['id'],'jaccard_5word':score,'comparison_mode':answers[j][2]})
        peers=[]
        for bb,pp in selected:
            if bb['selected_payload_id']==b['selected_payload_id']:continue
            other=shingles(pp['proposed_answer']);score=len(ss&other)/len(ss|other) if ss|other else 0
            if score>=.7:peers.append({'selected_payload_id':bb['selected_payload_id'],'answer_normalized_exact':norm==normalized(pp['proposed_answer']),'answer_jaccard_5word':score,'question_normalized_exact':normalized(question(p))==normalized(question(pp))})
        rows.append({'selected_payload_id':b['selected_payload_id'],'payload_sha256':b['selected_payload_sha256'],'exact_answer_matches':[{'kind':history[j]['kind'],'id':history[j]['id']} for j in exact[norm]],'near_answer_matches':near,'peer_answer_matches':peers,'question_answer_semantic_independence':'UNKNOWN','interpretation':'Complete lexical screen at declared threshold; shared source quotation/reference phrasing is not proof of question leakage, memorization, or authorization. Review complete provenance/components.','training_export_eligible':False})
    write(DATA/'answer_exposure_audit.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    publish(DOCS/'answer_exposure_summary.json',{'selected_payloads':70,'exact_answer_match_candidates':sum(bool(r['exact_answer_matches']) for r in rows),'near_answer_match_candidates':sum(bool(r['near_answer_matches']) for r in rows),'peer_answer_match_candidates':sum(bool(r['peer_answer_matches']) for r in rows),'primary_semantic_verdicts':0,'historical_row_observations':len(history),'scope':'Normalized full answer equality and complete inverted5-word shingle screen>=0.70; no top-N cutoff; no claim-level semantic judgment','sha256':sha(DATA/'answer_exposure_audit.jsonl')})
    print(canonical(read(DOCS/'answer_exposure_summary.json')).decode())
if __name__=='__main__':run()
