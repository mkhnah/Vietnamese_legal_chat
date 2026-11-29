const test=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),crypto=require('node:crypto');
globalThis.crypto=crypto.webcrypto;
const ui=require('../data_pipeline/experimental/task632/review.js');
const qs=fs.readFileSync('data_pipeline/data/v2/experiments/task632/revisions/candidates.jsonl','utf8').trim().split('\n').map(JSON.parse);
const data={questions:qs,dataset_digest:crypto.createHash('sha256').update(ui.canonical(qs)).digest('hex')};
const maps=()=>Object.fromEntries(qs.map(q=>[q.question_id,ui.blank(q)]));
const fixtureReview=()=>{const m=maps(),q=qs[0],r=m[q.question_id];Object.assign(r,{reviewer:'SYNTHETIC TEST ONLY',review_timestamp:'2026-11-27T10:00:00+07:00',scope:'fixture',decision:'ACCEPT_AS_DEVELOPMENT',rationale:'fixture',limitations:'fixture',checks:Object.fromEntries(ui.CHECKS.map(k=>[k,'OK'])),saved:true});return m;};
test('five revision payloads and multisource hashes verified',async()=>{assert.equal(qs.length,5);await ui.verifyDataset(data);});
test('no reviewer identity or prechecked decisions',()=>{for(const r of Object.values(maps())){assert.equal(r.reviewer,null);assert.equal(r.decision,null);assert.equal(r.saved,false);assert.ok(Object.values(r.checks).every(x=>x===null));}});
test('draft roundtrip import/export',()=>assert.deepEqual(ui.importReview(ui.envelope(data,maps()),data),maps()));
test('invalid selected payload digest rejected',()=>{const b=ui.envelope(data,maps());b.records[0].payload_digest='bad';assert.throws(()=>ui.importReview(b,data));});
test('duplicate question ID rejected',()=>{const b=ui.envelope(data,maps());b.records[1]=b.records[0];assert.throws(()=>ui.importReview(b,data));});
test('gold upgrade rejected',()=>{const b=ui.envelope(data,maps());b.is_gold=true;assert.throws(()=>ui.importReview(b,data));});
test('fake extra approval field rejected',()=>{const b=ui.envelope(data,maps());b.records[0].expert_approved=true;assert.throws(()=>ui.importReview(b,data));});
test('saved incomplete provenance rejected',()=>{const b=ui.envelope(data,maps());b.records[0].saved=true;assert.throws(()=>ui.importReview(b,data));});
test('synthetic valid decision remains unauthenticated',()=>{const b=ui.envelope(data,fixtureReview());assert.equal(ui.progress(data,ui.importReview(b,data)),1);assert.equal(b.authenticated_approval,false);assert.equal(b.training_export_eligible,false);});
test('accept with unresolved exception rejected',()=>{const b=ui.envelope(data,fixtureReview());b.records[0].checks[ui.CHECKS[2]]='ISSUE';assert.throws(()=>ui.importReview(b,data));});
test('correction requires correction text',()=>{const b=ui.envelope(data,fixtureReview());b.records[0].decision='NEEDS_CORRECTION';assert.throws(()=>ui.importReview(b,data));});
test('impossible dates rejected',()=>{for(const t of ['2026-02-30T10:00:00Z','2026-11-27T25:00:00Z','2026-11-27T10:00:00'])assert.equal(ui.validTime(t),false);});
test('unicode codepoint highlights reconstruct exact source',()=>{const q={source_text:'a😀Điều b',canonical_evidence:[{start:1,end:6}]};assert.equal(ui.ranges(q).map(x=>x.text).join(''),q.source_text);assert.equal(ui.ranges(q)[1].text,'😀Điều');});
test('source/payload tampering detected',async()=>{const q=JSON.parse(JSON.stringify(qs));q[0].reference_answer_proposal+=' tamper';await assert.rejects(ui.verifyDataset({...data,questions:q}));});
test('progress never counts drafts',()=>{const m=fixtureReview();m[qs[0].question_id].saved=false;assert.equal(ui.progress(data,m),0);});
test('pending backup missing item rejected',()=>{const b=ui.envelope(data,maps());b.records.pop();assert.throws(()=>ui.importReview(b,data));});
test('additional dependency source tampering rejected',async()=>{const q=structuredClone(qs);q[3].sources[1].text+='tamper';const payload={...q[3]};delete payload.payload_digest;q[3].payload_digest=crypto.createHash('sha256').update(ui.canonical(payload)).digest('hex');await assert.rejects(ui.verifyDataset({questions:q,dataset_digest:crypto.createHash('sha256').update(ui.canonical(q)).digest('hex')}));});
test('old workspace review cannot approve new revisions',()=>{const b=ui.envelope(data,maps());b.version='task631-review-1';assert.throws(()=>ui.importReview(b,data));});
test('embedded offline workspace dataset and script match artifacts',()=>{
 const html=fs.readFileSync('docs/task73_remediation/v2/task632/revision_review.html','utf8');
 const embedded=JSON.parse(html.match(/id="dataset">([\s\S]*?)<\/script>/)[1]);assert.deepEqual(embedded,data);
 assert.ok(html.includes(fs.readFileSync('data_pipeline/experimental/task632/review.js','utf8')));
 assert.ok(!html.includes('<script src=')&&!html.includes('fetch('));
});
test('offline DOM workflow: five blank records, diff, multisource, save, autosave, navigation, export/import',async()=>{
 const vm=require('node:vm');
 class El{
  constructor(){this.value='';this.textContent='';this.children=[];this.handlers={};this.files=[];}
  appendChild(e){this.children.push(e);return e;} replaceChildren(){this.children=[];}
  addEventListener(k,f){this.handlers[k]=f;} click(){if(this.onclick)this.onclick();}
 }
 const els={};let anchor;const storage=new Map();
 const document={getElementById:id=>els[id]||(els[id]=new El()),createElement:t=>{const e=new El();if(t==='a')anchor=e;return e;}};
 document.getElementById('dataset').textContent=JSON.stringify(data);
 const context={document,crypto:crypto.webcrypto,TextEncoder,Blob,URL,setTimeout,localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)}};
 vm.runInNewContext(fs.readFileSync('data_pipeline/experimental/task632/review.js','utf8'),context);
 for(let i=0;i<100&&!els.save?.onclick;i++)await new Promise(r=>setTimeout(r,10));
 assert.ok(els.save.onclick,'workspace initialized after verification');
 assert.equal(els.queue.children.length,5);assert.ok(els.progress.textContent.startsWith('0/5'));
 assert.equal(els.reviewer.value,'');assert.equal(els.decision.value,'');assert.ok(els.diff.textContent.includes('revision answer'));
 els.queue.value='3';els.queue.onchange();assert.equal(els.source.children.filter(e=>e.textContent.startsWith('DOC::')).length,2);
 for(const k of ui.FIELDS)els[k].value='SYNTHETIC TEST ONLY';
 els.review_timestamp.value='2026-11-29T10:00:00+07:00';els.decision.value='ACCEPT_AS_DEVELOPMENT';
 ui.CHECKS.forEach((k,i)=>els['check'+i].value='OK');els.save.onclick();
 assert.ok(els.progress.textContent.startsWith('1/5'));assert.ok(storage.size===1);
 els.next.onclick();els.prev.onclick();assert.equal(els.reviewer.value,'SYNTHETIC TEST ONLY');
 els.rationale.value='SYNTHETIC edit';els.rationale.handlers.input();assert.ok(els.progress.textContent.startsWith('0/5'));
 els.export.onclick();assert.equal(anchor.download,'task632_revision_review.json');
 const backup=storage.values().next().value;els.import.files=[{text:async()=>backup}];await els.import.onchange({target:els.import});assert.ok(els.status.textContent.startsWith('Đã nhập'));
});
