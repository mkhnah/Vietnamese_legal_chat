'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),crypto=require('node:crypto');
const root=__dirname,ui=require('./workspace_script.js');
const data=JSON.parse(fs.readFileSync(path.join(root,'batch1_review_inventory.json'),'utf8'));
const clone=x=>JSON.parse(JSON.stringify(x));
const blankMap=()=>Object.fromEntries(data.items.map(i=>[i.original_candidate_id,ui.blank(i,data.checks)]));
const revise=data.items.find(i=>i.revision),plain=data.items.find(i=>!i.revision);
function saved(item=revise,choice='KEEP_ORIGINAL',decision='ACCEPT_AS_SCOPED'){
 const r=ui.choose(item,data.checks,choice);
 // Synthetic in-memory test fixture. Never exported as a human review artifact.
 Object.assign(r,{actual_reviewer_identity:'TEST_FIXTURE_NOT_ACTUAL_REVIEWER',actual_review_timestamp:'2020-01-01T08:00:00+07:00',review_scope:'TEST_FIXTURE source scope',decision,rationale:'TEST_FIXTURE rationale',remaining_limitations:'TEST_FIXTURE scope only',saved:true,content_checklist:Object.fromEntries(data.checks.map(c=>[c,'OK']))});return r;
}
function sub(r){const map=blankMap();if(r)map[r.original_candidate_id]=r;return ui.submission(data,map);}
function bad(mut){const s=sub(saved());mut(s);assert.throws(()=>ui.validateImport(s,data));}
const canon=x=>Array.isArray(x)?'['+x.map(canon).join(',')+']':x&&typeof x==='object'?'{'+Object.keys(x).sort().map(k=>JSON.stringify(k)+':'+canon(x[k])).join(',')+'}':JSON.stringify(x);
const hash=x=>crypto.createHash('sha256').update(canon(x)).digest('hex');
test('all43 originals,22 revisions, canonical payload hashes match Python',()=>{assert.equal(data.items.length,43);assert.equal(new Set(data.items.map(i=>i.original_candidate_id)).size,43);assert.equal(hash(data.payload_bindings),data.batch_inventory_digest);let n=0;for(const i of data.items){assert.equal(hash(i.original_payload),i.original_payload_sha256);if(i.revision){n++;assert.equal(hash(i.revision.revision_payload),i.revision.revision_payload_sha256);assert.equal(i.revision.parent_payload_sha256,i.original_payload_sha256);}}assert.equal(n,22);});
test('blank all43 are pending with no identity, choice, approval or prechecks',()=>{const s=sub();assert.equal(ui.summary(data,blankMap()).pending,43);for(const r of s.records){assert.equal(r.saved,false);assert.equal(r.decision,null);assert.equal(r.payload_selection,null);assert.equal(r.actual_reviewer_identity,null);assert.equal(r.actual_review_timestamp,null);assert.ok(Object.values(r.content_checklist).every(v=>v===null));}});
test('payload selection alone never counts as review',()=>{const map=blankMap();map[revise.original_candidate_id]=ui.choose(revise,data.checks,'SELECT_REVISION');assert.equal(ui.summary(data,map).reviewed,0);});
test('switching original to revision invalidates previous decision and checklist',()=>{const old=saved();const next=ui.choose(revise,data.checks,'SELECT_REVISION');assert.notEqual(old.selected_payload_digest,next.selected_payload_digest);assert.equal(next.saved,false);assert.equal(next.decision,null);assert.ok(Object.values(next.content_checklist).every(v=>v===null));});
test('no SELECT_REVISION for originals without proposal',()=>assert.throws(()=>ui.choose(plain,data.checks,'SELECT_REVISION')));
test('saved original and saved revision bind different IDs/digests',()=>{for(const ch of ['KEEP_ORIGINAL','SELECT_REVISION']){const s=sub(saved(revise,ch));const map=ui.validateImport(s,data);assert.equal(ui.summary(data,map).reviewed,1);assert.equal(map[revise.original_candidate_id].payload_selection,ch);}});
test('digest mismatch rejected even for unsaved draft',()=>bad(s=>{s.records.find(r=>r.saved).selected_payload_digest='0'.repeat(64);}));
test('selected payload ID crosswiring rejected',()=>bad(s=>{s.records.find(r=>r.saved).selected_payload_id=plain.original_candidate_id;}));
test('duplicate original decisions rejected',()=>bad(s=>{s.records[1]=clone(s.records[0]);}));
test('missing or excess record rejected;43pending records permitted',()=>{bad(s=>s.records.pop());bad(s=>s.records.push(clone(s.records[0])));assert.equal(Object.keys(ui.validateImport(sub(),data)).length,43);});
test('stale inventory and schema rejected',()=>{bad(s=>s.batch_inventory_digest='old');bad(s=>s.schema_version='old');});
test('invalid JSON parsed as error before import',()=>assert.throws(()=>ui.validateImport(JSON.parse('{oops'),data)));
test('export import round trip preserves43records and exact user text',()=>{const r=saved(revise,'SELECT_REVISION');r.rationale='TEST_FIXTURE comma, quote"\nsecond line';const s=sub(r);assert.deepEqual(ui.submission(data,ui.validateImport(clone(s),data)),s);});
test('saved incomplete review is rejected, not filled or counted',()=>{bad(s=>s.records.find(r=>r.saved).review_scope=null);bad(s=>s.records.find(r=>r.saved).content_checklist[data.checks[0]]=null);});
test('timezone and calendar validation, impossible dates rejected',()=>{for(const t of ['2026-02-30T12:00:00Z','2026-11-27T12:00:00','2026-11-27T25:00:00Z','2026-11-27T12:00:00+99:00'])assert.equal(ui.timestampValid(t),false,t);assert.equal(ui.timestampValid('2024-02-29T12:00:00+07:00'),true);});
test('fake authenticated approval, Gold/signatures and release injections rejected',()=>{bad(s=>s.authenticated_approval_verified=true);bad(s=>s.training_export_eligible=true);bad(s=>s.signature='fake');bad(s=>s.records[0].authenticated_receipt='fake');bad(s=>s.records.find(r=>r.saved).review_record_status='HUMAN_REVIEWED');});
test('ACCEPT with ISSUE rejected; expert disposition not accepted',()=>{bad(s=>s.records.find(r=>r.saved).content_checklist[data.checks[0]]='ISSUE');const map=ui.validateImport(sub(saved(revise,'KEEP_ORIGINAL','NEEDS_EXPERT_REVIEW')),data);assert.equal(ui.summary(data,map).NEEDS_EXPERT_REVIEW,1);assert.equal(ui.summary(data,map).ACCEPT_AS_SCOPED,0);});
test('pending detection and storage namespace include inventory version',()=>{const map=blankMap();map[revise.original_candidate_id]=saved();assert.equal(ui.pendingIndices(data,map).length,42);assert.notEqual(ui.storageKey(data),ui.storageKey({...data,batch_inventory_digest:'stale'}));});
test('CSV escaping includes digest selection checklist and decision',()=>{const r=saved();r.rationale='TEST_FIXTURE "quoted", value\nline';const out=ui.csv(data,{...blankMap(),[r.original_candidate_id]:r});assert.ok(out.includes('selected_payload_digest'));assert.ok(out.includes('"TEST_FIXTURE ""quoted"", value\nline"'));assert.ok(out.includes(data.batch_inventory_digest));});
// Minimal DOM harness exercises actual event wiring, not a real browser renderer.
class Element{
 constructor(tag='div'){this.tagName=tag;this.children=[];this.value='';this.textContent='';this.hidden=false;this.disabled=false;this.listeners={};}
 appendChild(x){this.children.push(x);return x;}append(...xs){this.children.push(...xs);}replaceChildren(...xs){this.children=xs;}setAttribute(k,v){this[k]=v;}addEventListener(k,fn){this.listeners[k]=fn;}click(){this.onclick?.({target:this});}
}
function boot(storage=new Map()){
 const html=fs.readFileSync(path.join(root,'batch1_review_workspace.html'),'utf8'),ids=[...html.split('<script id="dataset"')[0].matchAll(/id="([^"]+)"/g)].map(m=>m[1]);const els=Object.fromEntries(ids.map(id=>[id,new Element()]));els.dataset={textContent:JSON.stringify(data)};
 const document={getElementById:id=>els[id]||(els[id]=new Element()),createElement:tag=>new Element(tag),addEventListener:()=>{}};const blobs=[];
 const localStorage={getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)};
 const context={document,localStorage,Blob,URL:{createObjectURL:b=>(blobs.push(b),'blob:test'),revokeObjectURL:()=>{}},setTimeout:fn=>fn(),Date,JSON,Set,Map,Object,Array,String,Number,Error};
 vm.runInNewContext(fs.readFileSync(path.join(root,'workspace_script.js'),'utf8'),context);return {els,storage,blobs};
}
test('DOM boots43navigation entries,10blank checks, original QA and source highlights',()=>{const b=boot();assert.equal(b.els.queue.children.length,43);assert.equal(b.els.checks.children.length,10);assert.ok(b.els.heading.textContent.includes('1 / 43'));assert.equal(b.els.question.textContent,data.items[0].original_payload.question);assert.ok(b.els.source.children.some(e=>e.tagName==='mark'));assert.equal(b.els.decision.value,'');assert.equal(b.els.actual_reviewer_identity.value,'');});
test('DOM original/revision selection renders correct payload and remains pending',()=>{const b=boot();const n=data.items.indexOf(revise);b.els.queue.children[n].click();b.els.payload_selection.value='SELECT_REVISION';b.els.payload_selection.onchange();assert.ok(b.els.selectedPayload.textContent.includes(revise.revision.revision_id));assert.ok(b.els.progressText.textContent.startsWith('0/43'));});
test('DOM autosave/resume draft retains text without inventing decision',()=>{const storage=new Map(),b=boot(storage);b.els.rationale.value='TEST_FIXTURE unsaved draft';b.els.rationale.listeners.input();const resumed=boot(storage);assert.equal(resumed.els.rationale.value,'TEST_FIXTURE unsaved draft');assert.equal(resumed.els.decision.value,'');assert.ok(resumed.els.progressText.textContent.startsWith('0/43'));});
test('DOM download/import JSON and CSV buttons execute offline roundtrip',async()=>{const b=boot();b.els.download.click();const exported=JSON.parse(await b.blobs[0].text());assert.equal(exported.records.length,43);await b.els.import.onchange({target:{files:[{text:async()=>JSON.stringify(exported)}]}});assert.ok(b.els.message.textContent.includes('Đã nhập'));b.els.downloadCSV.click();assert.ok((await b.blobs[1].text()).includes('selected_payload_digest'));});
test('DOM invalid import leaves existing draft intact',async()=>{const b=boot();b.els.rationale.value='TEST_FIXTURE preserved draft';b.els.rationale.listeners.input();await b.els.import.onchange({target:{files:[{text:async()=>'{bad'}]}});assert.ok(b.els.message.textContent.includes('Không nhập được'));assert.equal(b.els.rationale.value,'TEST_FIXTURE preserved draft');});
test('DOM filter navigation and pending controls wire to actual inventory',()=>{const b=boot();b.els.filter_domain.value='education';b.els.filter_domain.onchange();assert.equal(b.els.queue.children.filter(e=>!e.hidden).length,14);b.els.pending.click();assert.ok(b.els.heading.textContent.includes('Mẫu'));});
