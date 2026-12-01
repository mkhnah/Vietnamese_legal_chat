"""Standalone scientific SVG figures via installed ReportLab graphics; no dependency install."""
import json,hashlib
from pathlib import Path
from reportlab.graphics.shapes import Drawing,String,Rect,Line
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics import renderSVG
from reportlab.lib import colors
import reportlab
ROOT=Path(__file__).resolve().parents[4];DOCS=ROOT/'docs/task73_remediation/v2/task633b/finalization_v1';DATA=ROOT/'data_pipeline/data/v2/experiments/task633b/finalization_v1'
summary=json.loads((DATA/'analysis_summary.json').read_text());rows=summary['metrics'][:6];palette=[colors.HexColor(x) for x in ['#236654','#478bc4','#d09a31','#b34b42']]
registry=[]

def save(d,name,title):
    dest=DOCS/'figures'/name;dest.parent.mkdir(parents=True,exist_ok=True)
    raw=renderSVG.drawToString(d).encode()
    if dest.exists():
        if dest.read_bytes()!=raw:raise ValueError('immutable chart differs')
    else:
        with dest.open('xb') as f:f.write(raw)
    registry.append({'file':str(dest.relative_to(DOCS)),'title':title,'sha256':hashlib.sha256(raw).hexdigest()})

def bars(name,title,series,legends,ymax=None,ytitle='Outputs /24',stacked=False,footer='24 paired questions; descriptive technical evaluation only.'):
    d=Drawing(900,410);d.add(String(45,380,title,fontName='Helvetica-Bold',fontSize=17))
    chart=VerticalBarChart();chart.x=65;chart.y=80;chart.width=785;chart.height=255;chart.data=series
    chart.categoryAxis.categoryNames=[r['group'] for r in rows];chart.valueAxis.valueMin=0
    chart.valueAxis.valueMax=ymax if ymax is not None else max(max(x) for x in series)*1.15 or 1
    chart.valueAxis.labels.fontSize=10;chart.categoryAxis.labels.fontSize=12;chart.groupSpacing=12;chart.barSpacing=2
    if stacked:chart.categoryAxis.style='stacked'
    for i in range(len(series)):chart.bars[i].fillColor=palette[i%len(palette)];chart.bars[i].strokeColor=None
    d.add(chart);d.add(String(20,347,ytitle,fontSize=10))
    x=65
    for i,label in enumerate(legends):
        d.add(Rect(x,45,10,10,fillColor=palette[i%len(palette)],strokeColor=None));d.add(String(x+15,46,label,fontSize=10));x+=max(135,len(label)*6+35)
    d.add(String(45,18,footer,fontSize=9,fillColor=colors.HexColor('#505a57')))
    save(d,name,title)

bars('technical_compliance.svg','Generation and strict technical validity',[[100*r[k] for r in rows] for k in ['generation_success_rate','schema_compliance_rate','citation_valid_rate_all_outputs','truncation_rate']],['Inference success','Strict schema','Citation valid /all','Truncated'],100,'Percent of24 outputs','',footer='Citation validity is label membership, not semantic grounding. Parse failures remain unassessable.')
bars('latency.svg','Inference latency: median and P95',[[r['latency_seconds_median'] for r in rows],[r['latency_seconds_p95'] for r in rows]],['Median','P95 (type7)'],ytitle='Seconds',footer='Actual warm/non-counterbalanced runs; do not infer latency superiority.')
bars('answerability.svg','Primary response actions (parse failures remain separate)',[[r['answerability_'+k] for r in rows] for k in ['ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE','UNPARSEABLE']],['ANSWER','CLARIFY','INSUFFICIENT','UNPARSEABLE'],24,stacked=True,footer='Actions are model outputs, not correctness labels.21 answerable +2 clarification +1 unanswerable questions.')
bars('gpu_memory.svg','Per-arm PyTorch generation memory peaks',[[r['gpu_peak_allocated_bytes']/1024**2 for r in rows],[r['gpu_peak_reserved_bytes']/1024**2 for r in rows]],['Allocated','Reserved'],ytitle='MiB',footer='Generation stages only; excludes higher allocated load peak. Not total device/process/unified memory.')
for key,title in [('input_tokens','Input token distribution'),('output_tokens','Output token distribution')]:
    d=Drawing(900,430);d.add(String(45,398,title,fontSize=17,fontName='Helvetica-Bold'))
    ymax=max(r[key+'_max'] for r in rows)*1.08;bottom=80;top=350;left=80;width=760
    def y(v):return bottom+(top-bottom)*v/ymax
    for i in range(6):
        x=left+(i+.5)*width/6;r=rows[i]
        d.add(Line(x,y(r[key+'_min']),x,y(r[key+'_max']),strokeColor=palette[0]))
        for q in ['min','max']:d.add(Line(x-10,y(r[key+'_'+q]),x+10,y(r[key+'_'+q]),strokeColor=palette[0]))
        d.add(Rect(x-23,y(r[key+'_q25']),46,y(r[key+'_q75'])-y(r[key+'_q25']),fillColor=colors.HexColor('#d9e9e2'),strokeColor=palette[0]))
        d.add(Line(x-23,y(r[key+'_median']),x+23,y(r[key+'_median']),strokeColor=palette[0],strokeWidth=2))
        d.add(String(x+27,y(r[key+'_p95'])-3,'*',fontSize=15,fillColor=palette[2]));d.add(String(x-8,55,r['group'],fontSize=12))
    for i in range(6):
        value=ymax*i/5;d.add(Line(65,y(value),860,y(value),strokeColor=colors.HexColor('#dfe5e2'),strokeWidth=.4));d.add(String(20,y(value)-3,str(round(value)),fontSize=10))
    d.add(String(45,25,'Box: Q25-Q75; line: median; whiskers: min-max; *: P95. n=24 per arm, actual tokenizer counts.',fontSize=10))
    save(d,key+'.svg',title)
# Paired status matrix: all24 question IDs have an explicit mapping in the report.
audit=[json.loads(x) for x in (DOCS/'per_request_error_audit.jsonl').read_text().splitlines()];paired=json.loads((DATA/'paired_question_audit.json').read_text())
d=Drawing(900,790);d.add(String(40,760,'Paired technical findings by frozen question',fontName='Helvetica-Bold',fontSize=17))
for j in range(6):d.add(String(290+j*80,725,'G'+str(j),fontSize=12))
for i,q in enumerate(paired):
    yy=695-i*24;d.add(String(40,yy+5,'Q%02d  %s'%(i+1,q['question_id'][-12:]),fontSize=10))
    for j in range(6):
        a=next(x for x in audit if x['question_id']==q['question_id'] and x['group']=='G'+str(j));labels=a['technical_labels']
        tag='ENUM' if 'OUTPUT_SCHEMA_VIOLATION' in labels else 'FENCE' if 'MARKDOWN_CODE_FENCE' in labels else 'JSON+T' if 'TRUNCATED_OUTPUT' in labels else 'CITE' if 'INVALID_CITATION_ID' in labels else 'CTX' if 'RETRIEVAL_CONTEXT_INSUFFICIENCY' in labels else '.'
        color=colors.HexColor('#f0d4cf') if tag in ('ENUM','FENCE','JSON+T') else colors.HexColor('#f2e5c5') if tag in ('CITE','CTX') else colors.HexColor('#e2ede7')
        d.add(Rect(275+j*80,yy,66,21,fillColor=color,strokeColor=colors.white));d.add(String(279+j*80,yy+6,tag,fontSize=9))
d.add(String(40,70,'ENUM: schema enum; FENCE: Markdown; JSON+T: malformed JSON and truncated; CITE: unknown label;',fontSize=10))
d.add(String(40,52,'CTX: annotated evidence missing; .: none of these technical flags, not semantic correctness.',fontSize=10))
d.add(String(40,30,'Rows are24 paired questions, not144 independent samples. Q01-Q24 mapping in ERROR_ANALYSIS.md.',fontSize=10))
save(d,'paired_errors.svg','Paired technical findings')
# Annotated support context presence among21 answerable questions.
counts=[sum(x['expected_answerability']=='ANSWERABLE' and x['context']['complete_annotated_evidence'] for x in audit if x['group']==r['group']) for r in rows]
bars('annotated_evidence.svg','Complete annotated input evidence on21 answerable questions',[counts],['Complete annotated evidence'],21,ytitle='Questions /21',footer='G0 is intentionally no-context. Canonical span coverage does not certify semantic/dependency completeness.')
raw=json.dumps({'renderer':'ReportLab graphics '+reportlab.Version,'format':'standalone SVG','source_summary_sha256':hashlib.sha256((DATA/'analysis_summary.json').read_bytes()).hexdigest(),'figures':registry},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
p=DOCS/'figures/manifest.json'
with p.open('xb') as f:f.write(raw)
print('SVG figures',len(registry))
