'use strict';
// Pure data tests only. No browser storage, human decision file or repository write.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const w=require('./workspace_script.js');
const html=fs.readFileSync(path.join(__dirname,'pilot_review_workspace.html'),'utf8');
const data=JSON.parse(html.match(/<script id="dataset" type="application\/json">([\s\S]*?)<\/script>/)[1]);
function blankMap(){return Object.fromEntries(data.items.map(i=>[i.selected_candidate_id,w.blank(i,data.checks)]));}
test('28 blank defaults, no saved/approved reviews',()=>{const s=w.submission(data,blankMap());assert.equal(s.records.length,28);assert(s.records.every(r=>!r.saved&&r.decision===null&&r.actual_review_timestamp===null));assert.equal(s.stage2_execution_authorized,false);assert.equal(s.authenticated_approval_verified,false);});
test('blank decisions fail completion validation',()=>{assert(w.issues(w.blank(data.items[0],data.checks),data.items[0],data.checks).length>0);});
test('pending JSON backup roundtrips inventory and payload digests',()=>{const s=w.submission(data,blankMap()),m=w.validateImport(s,data);assert.equal(Object.keys(m).length,28);assert(Object.values(m).every(r=>!r.saved));});
test('stale viewed payload digest rejected',()=>{const s=w.submission(data,blankMap());s.records[0].reviewed_payload_sha256='stale';assert.throws(()=>w.validateImport(s,data));});
test('duplicate IDs and wrong inventory rejected',()=>{const s=w.submission(data,blankMap());s.records[1]=s.records[0];assert.throws(()=>w.validateImport(s,data));s.inventory_digest='different';assert.throws(()=>w.validateImport(s,data));});
test('authenticated approval and export injection rejected',()=>{for(const key of ['authenticated_approval_verified','release_eligible','training_export_eligible']){const s=w.submission(data,blankMap());s[key]=true;assert.throws(()=>w.validateImport(s,data));}});
test('timestamp without timezone and unsaved decisions not counted',()=>{const r=w.blank(data.items[0],data.checks);r.actual_review_timestamp='2026-11-24T12:00:00';assert(w.issues(r,data.items[0],data.checks).some(x=>x.includes('timezone')));const m=blankMap();m[data.items[0].selected_candidate_id]=r;assert.equal(w.submission(data,m).records[0].review_record_status,'DRAFT_NOT_COUNTED');});
