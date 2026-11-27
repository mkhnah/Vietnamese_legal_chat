'use strict';
// Adapted from frozen Task6.30A pilot workspace: blank/validate/submission,
// explicit save, localStorage, DOM textContent and backup IO. No network.
const DECISIONS=['ACCEPT_AS_SCOPED','NEEDS_CORRECTION','DEFER','EXCLUDE','NEEDS_EXPERT_REVIEW'];
const FIELDS=['actual_reviewer_identity','actual_review_timestamp','review_scope','decision','rationale','remaining_limitations'];
const RECORD_KEYS=['original_candidate_id','payload_selection','selected_payload_id','selected_payload_digest','content_checklist',...FIELDS,'saved','review_record_status'];
const TOP_KEYS=['schema_version','batch_inventory_digest','snapshot_scope','submission_kind','authenticated_approval_verified','release_eligible','training_export_eligible','records'];
function blank(item,checks){return {original_candidate_id:item.original_candidate_id,payload_selection:null,selected_payload_id:null,selected_payload_digest:null,content_checklist:Object.fromEntries(checks.map(c=>[c,null])),...Object.fromEntries(FIELDS.map(k=>[k,null])),saved:false};}
function payload(item,choice){if(choice==='KEEP_ORIGINAL')return {id:item.original_candidate_id,digest:item.original_payload_sha256,data:item.original_payload};if(choice==='SELECT_REVISION'&&item.revision)return {id:item.revision.revision_id,digest:item.revision.revision_payload_sha256,data:item.revision.revision_payload};return null;}
function choose(item,checks,choice){const p=payload(item,choice);if(!p)throw Error('Payload selection không hợp lệ.');return {...blank(item,checks),payload_selection:choice,selected_payload_id:p.id,selected_payload_digest:p.digest};}
function timestampValid(t){
 if(typeof t!=='string'||!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-](?:0\d|1[0-4]):[0-5]\d)$/.test(t)||!Number.isFinite(Date.parse(t)))return false;
 const [y,m,d]=t.slice(0,10).split('-').map(Number);const [h,min,s]=t.slice(11,19).split(':').map(Number);
 return m>=1&&m<=12&&d>=1&&d<=new Date(Date.UTC(y,m,0)).getUTCDate()&&h<24&&min<60&&s<60;
}
function issues(r,item,checks){
 const errors=[],p=payload(item,r.payload_selection);
 if(r.original_candidate_id!==item.original_candidate_id||!p||r.selected_payload_id!==p.id||r.selected_payload_digest!==p.digest)errors.push('Chưa chọn payload hoặc ID/digest không khớp.');
 for(const key of FIELDS)if(typeof r[key]!=='string'||!r[key].trim())errors.push('Cần điền '+key+'.');
 if(!DECISIONS.includes(r.decision))errors.push('Quyết định chưa hợp lệ.');
 if(!timestampValid(r.actual_review_timestamp))errors.push('Timestamp cần ngày giờ ISO8601 hợp lệ có timezone.');
 if(!r.content_checklist||Object.keys(r.content_checklist).sort().join('|')!==[...checks].sort().join('|'))errors.push('Checklist không khớp.');
 for(const c of checks)if(!['OK','ISSUE','NOT_APPLICABLE'].includes((r.content_checklist||{})[c]))errors.push('Chưa đối chiếu: '+c+'.');
 if(r.decision==='ACCEPT_AS_SCOPED'&&checks.some(c=>(r.content_checklist||{})[c]==='ISSUE'))errors.push('Có mục còn lỗi; chưa thể ACCEPT.');
 return errors;
}
function validateImport(value,data){
 if(!value||typeof value!=='object'||Array.isArray(value)||Object.keys(value).some(k=>!TOP_KEYS.includes(k))||TOP_KEYS.some(k=>!(k in value)))throw Error('JSON envelope không hợp lệ hoặc có approval ngoài scope.');
 if(value.batch_inventory_digest!==data.batch_inventory_digest||value.schema_version!==data.schema_version||value.snapshot_scope!=='SNAPSHOT_ONLY'||value.submission_kind!=='UNAUTHENTICATED_RESEARCHER_CONTENT_REVIEW_SUBMISSION')throw Error('Inventory/version/scope không khớp.');
 for(const k of ['authenticated_approval_verified','release_eligible','training_export_eligible'])if(value[k]!==false)throw Error('Không nhận authenticated approval hoặc release flags.');
 if(!Array.isArray(value.records)||value.records.length!==data.items.length)throw Error('Cần đủ '+data.items.length+' records; pending có thể để trống.');
 const map={},seen=new Set();
 for(const r of value.records){
  if(!r||typeof r!=='object'||Array.isArray(r)||Object.keys(r).some(k=>!RECORD_KEYS.includes(k))||RECORD_KEYS.some(k=>!(k in r)))throw Error('Record có trường không hỗ trợ.');
  const item=data.items.find(i=>i.original_candidate_id===r.original_candidate_id);
  if(!item||seen.has(r.original_candidate_id))throw Error('Original ID trùng hoặc không tồn tại.');seen.add(r.original_candidate_id);
  const p=payload(item,r.payload_selection);
  if(r.payload_selection!==null&&(!p||r.selected_payload_id!==p.id||r.selected_payload_digest!==p.digest))throw Error('Selected payload ID/digest không khớp hoặc stale.');
  if(r.payload_selection===null&&(r.selected_payload_id!==null||r.selected_payload_digest!==null))throw Error('Pending selection chứa stale payload.');
  if(!r.content_checklist||Object.keys(r.content_checklist).sort().join('|')!==[...data.checks].sort().join('|')||data.checks.some(c=>![null,'OK','ISSUE','NOT_APPLICABLE'].includes(r.content_checklist[c])))throw Error('Checklist không hợp lệ.');
  const next=p?choose(item,data.checks,r.payload_selection):blank(item,data.checks);
  for(const k of FIELDS){if(r[k]!==null&&typeof r[k]!=='string')throw Error('Human field không hợp lệ.');next[k]=r[k];}
  next.content_checklist={...r.content_checklist};
  if(typeof r.saved!=='boolean')throw Error('saved phải boolean.');
  if(r.saved&&issues(next,item,data.checks).length)throw Error('Saved decision thiếu thông tin; sửa record thay vì tự điền.');
  const expected=r.saved?'DECLARED_CONTENT_REVIEW_UNAUTHENTICATED':'DRAFT_NOT_COUNTED';if(r.review_record_status!==expected)throw Error('Unsupported review/approval status.');
  next.saved=r.saved;map[item.original_candidate_id]=next;
 }
 return map;
}
function submission(data,map){return {schema_version:data.schema_version,batch_inventory_digest:data.batch_inventory_digest,snapshot_scope:'SNAPSHOT_ONLY',submission_kind:'UNAUTHENTICATED_RESEARCHER_CONTENT_REVIEW_SUBMISSION',authenticated_approval_verified:false,release_eligible:false,training_export_eligible:false,records:data.items.map(item=>{const r=map[item.original_candidate_id]||blank(item,data.checks);const saved=r.saved&&issues(r,item,data.checks).length===0;return {...r,saved,review_record_status:saved?'DECLARED_CONTENT_REVIEW_UNAUTHENTICATED':'DRAFT_NOT_COUNTED'};})};}
function summary(data,map){const counts=Object.fromEntries(DECISIONS.map(x=>[x,0]));let reviewed=0;for(const item of data.items){const r=map[item.original_candidate_id];if(r&&r.saved&&issues(r,item,data.checks).length===0){reviewed++;counts[r.decision]++;}}return {total:data.items.length,reviewed,pending:data.items.length-reviewed,...counts};}
function pendingIndices(data,map){return data.items.map((i,n)=>[i,n]).filter(([i])=>!map[i.original_candidate_id]?.saved||issues(map[i.original_candidate_id],i,data.checks).length).map(([,n])=>n);}
function storageKey(data){return 'task630b-review-'+data.batch_inventory_digest;}
function csv(data,map){const cols=['batch_inventory_digest','original_candidate_id','payload_selection','selected_payload_id','selected_payload_digest',...FIELDS,...data.checks,'saved','review_record_status'];
 const escape=v=>'"'+String(v??'').replace(/"/g,'""')+'"';return '\uFEFF'+[cols,...submission(data,map).records.map(r=>cols.map(k=>k==='batch_inventory_digest'?data.batch_inventory_digest:k in r?r[k]:r.content_checklist[k]))].map(row=>row.map(escape).join(',')).join('\r\n');}
if(typeof module!=='undefined')module.exports={blank,payload,choose,issues,timestampValid,validateImport,submission,summary,pendingIndices,storageKey,csv};
if(typeof document!=='undefined'){
 const data=JSON.parse(document.getElementById('dataset').textContent),$=id=>document.getElementById(id),key=storageKey(data);
 let index=0,map=Object.fromEntries(data.items.map(i=>[i.original_candidate_id,blank(i,data.checks)]));
 try{const stored=localStorage.getItem(key);if(stored)map=validateImport(JSON.parse(stored),data);}catch(e){$('storage').textContent='Không khôi phục draft: '+e.message+' Hãy dùng JSON backup.';}
 const current=()=>data.items[index];
 function persist(){try{localStorage.setItem(key,JSON.stringify(submission(data,map)));$('storage').textContent='Draft tự lưu trên browser này. Tải JSON để backup.';}catch(e){$('storage').textContent='Không lưu localStorage được; hãy tải JSON trước khi đóng.';}}
 function progress(){const s=summary(data,map);$('progressText').textContent=s.reviewed+'/'+s.total+' đã ghi nhận · '+s.pending+' còn chờ';$('progress').value=s.reviewed;$('progress').max=s.total;$('counts').textContent='Accepted '+s.ACCEPT_AS_SCOPED+' · Cần sửa '+s.NEEDS_CORRECTION+' · Hoãn '+s.DEFER+' · Loại '+s.EXCLUDE+' · Chờ chuyên gia '+s.NEEDS_EXPERT_REVIEW;
  [...$('queue').children].forEach((b,i)=>{const item=data.items[i];b.className=(i===index?'active ':'')+(map[item.original_candidate_id].saved?'done':'');b.hidden=['domain','question_type','risk','ai_recommendation'].some(f=>$('filter_'+f).value&&$('filter_'+f).value!==item[f]);});
 }
 function capture(){const r=map[current().original_candidate_id];for(const k of FIELDS)r[k]=$(k).value||null;data.checks.forEach((c,i)=>r.content_checklist[c]=$('check'+i).value||null);r.saved=false;persist();progress();}
 function sourceHighlight(item){const el=$('source');el.replaceChildren();const ranges=item.evidence_spans.map(s=>[s.start,s.end]);const chars=Array.from(item.source_text);let from=0;
  const edges=[...new Set([0,chars.length,...ranges.flat()])].sort((a,b)=>a-b);
  for(let k=1;k<edges.length;k++){const a=edges[k-1],b=edges[k],node=document.createElement(ranges.some(([s,e])=>s<=a&&e>=b)?'mark':'span');node.textContent=chars.slice(a,b).join('');el.appendChild(node);from=b;}
 }
 function render(){const item=current(),r=map[item.original_candidate_id];$('heading').textContent='Batch1 · Mẫu '+(index+1)+' / '+data.items.length;$('type').textContent=item.domain+' · '+item.question_type+' · '+item.risk+' · AI: '+item.ai_recommendation;$('identity').textContent=item.original_candidate_id+'\nOriginal payload SHA256: '+item.original_payload_sha256;
  $('question').textContent=item.original_payload.question;$('answer').textContent=item.original_payload.proposed_answer;$('citation').textContent=item.citation;$('temporal').textContent='Nguồn nguyên bản snapshot; chưa xác minh luật hiện hành/hợp nhất. '+JSON.stringify(item.source_temporal_scope.declared_version_relationships);
  sourceHighlight(item);$('assessment').textContent=item.ai_assessment.ai_assessment+'\n\nNội dung phải bảo toàn: '+item.ai_assessment.legal_content_to_preserve+'\n\nIssues: '+JSON.stringify(item.ai_assessment.detected_issues)+'\n\nGiới hạn: '+item.ai_assessment.remaining_limitations.join('\n');
  $('criteria').replaceChildren();for(const [key,val] of Object.entries(item.ai_assessment.criteria)){const tr=document.createElement('p');tr.textContent=key+': '+val.observation;$('criteria').appendChild(tr);}
  $('revisionPanel').hidden=!item.revision;
  if(item.revision){$('revisedQuestion').textContent=item.revision.revision_payload.question;$('revisedAnswer').textContent=item.revision.revision_payload.proposed_answer;$('diff').textContent=item.revision.before_after_diff;$('revisionRationale').textContent=item.revision.rationale;}
  $('selectRevision').disabled=!item.revision;$('payload_selection').value=r.payload_selection||'';
  const p=payload(item,r.payload_selection);$('selectedPayload').textContent=p?'Đang review: '+p.id+'\nSHA256: '+p.digest+'\n'+p.data.question+'\n\n'+p.data.proposed_answer:'Chọn payload rồi đối chiếu checklist. Lựa chọn này chưa phải approval.';
  for(const k of FIELDS)$(k).value=r[k]||'';data.checks.forEach((c,i)=>$('check'+i).value=r.content_checklist[c]||'');$('message').textContent=r.saved?'Đã lưu quyết định do bạn khai báo, chưa xác thực approval.':'Chưa lưu quyết định cho mẫu này.';progress();
 }
 data.items.forEach((item,i)=>{const b=document.createElement('button');b.type='button';b.textContent=String(i+1).padStart(2,'0');b.title=item.original_candidate_id;b.onclick=()=>{index=i;render();};$('queue').appendChild(b);});
 for(const f of ['domain','question_type','risk','ai_recommendation']){for(const val of [...new Set(data.items.map(i=>i[f]))].sort()){const op=document.createElement('option');op.value=val;op.textContent=val;$('filter_'+f).appendChild(op);}$('filter_'+f).onchange=()=>{progress();const available=[...$('queue').children].findIndex(b=>!b.hidden);if(available>=0&&$('queue').children[index].hidden){index=available;render();}};}
 data.checks.forEach((c,i)=>{const label=document.createElement('label');label.className='check';const span=document.createElement('span');span.textContent=c;const select=document.createElement('select');select.id='check'+i;for(const [v,title] of [['','Chưa đối chiếu'],['OK','Đạt'],['ISSUE','Còn vấn đề'],['NOT_APPLICABLE','Không áp dụng']]){const op=document.createElement('option');op.value=v;op.textContent=title;select.appendChild(op);}select.onchange=capture;label.append(span,select);$('checks').appendChild(label);});
 for(const k of FIELDS)$(k).addEventListener('input',capture);
 $('payload_selection').onchange=()=>{const choice=$('payload_selection').value;if(!choice){map[current().original_candidate_id]=blank(current(),data.checks);}else{map[current().original_candidate_id]=choose(current(),data.checks,choice);}persist();render();};
 $('reviewForm').onsubmit=e=>e.preventDefault();$('now').onclick=()=>{$('actual_review_timestamp').value=new Date().toISOString();capture();};
 $('save').onclick=()=>{capture();const r=map[current().original_candidate_id],errors=issues(r,current(),data.checks);if(errors.length){$('message').textContent=errors.join('\n');return;}r.saved=true;persist();progress();$('message').textContent='Đã lưu '+r.decision+'. Tải JSON để backup; chưa phải authenticated approval.';};
 $('prev').onclick=()=>{index=Math.max(0,index-1);render();};$('next').onclick=()=>{index=Math.min(data.items.length-1,index+1);render();};$('pending').onclick=()=>{const ps=pendingIndices(data,map);index=ps.find(i=>i>index)??ps[0]??index;render();};
 document.addEventListener('keydown',e=>{if(!e.altKey)return;if(e.key==='ArrowRight'){$('next').click();e.preventDefault();}if(e.key==='ArrowLeft'){$('prev').click();e.preventDefault();}if(e.key.toLowerCase()==='p'){$('pending').click();e.preventDefault();}});
 function download(content,type,name){const url=URL.createObjectURL(new Blob([content],{type})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
 $('download').onclick=()=>download(JSON.stringify(submission(data,map),null,2),'application/json','batch1_content_review.json');$('downloadCSV').onclick=()=>download(csv(data,map),'text/csv;charset=utf-8','batch1_content_review.csv');
 $('import').onchange=async e=>{try{const f=e.target.files[0];if(!f)return;map=validateImport(JSON.parse(await f.text()),data);persist();render();$('message').textContent='Đã nhập backup cùng inventory. Chưa phải authenticated approval.';}catch(err){$('message').textContent='Không nhập được: '+err.message;}};
 render();
}
