'use strict';
const DECISIONS=['ACCEPT_AS_SCOPED','NEEDS_CORRECTION','DEFER','EXCLUDE','NEEDS_EXPERT_REVIEW'];
const FIELDS=['actual_reviewer_identity','actual_review_timestamp','review_scope','decision','rationale','remaining_limitations'];
function blank(item,checks){return {selected_candidate_id:item.selected_candidate_id,reviewed_payload_sha256:item.reviewed_payload_sha256,content_checklist:Object.fromEntries(checks.map(c=>[c,null])),...Object.fromEntries(FIELDS.map(k=>[k,null])),saved:false};}
function issues(r,item,checks){
 const errors=[];
 if(r.selected_candidate_id!==item.selected_candidate_id||r.reviewed_payload_sha256!==item.reviewed_payload_sha256)errors.push('ID hoặc digest không khớp phiên bản.');
 for(const key of FIELDS)if(typeof r[key]!=='string'||!r[key].trim())errors.push('Cần điền '+key+'.');
 if(!DECISIONS.includes(r.decision))errors.push('Quyết định chưa hợp lệ.');
 if(typeof r.actual_review_timestamp!=='string'||!/(Z|[+-]\d{2}:\d{2})$/.test(r.actual_review_timestamp)||!/^\d{4}-\d{2}-\d{2}T/.test(r.actual_review_timestamp)||!Number.isFinite(Date.parse(r.actual_review_timestamp)))errors.push('Timestamp cần ISO8601 hợp lệ có timezone.');
 for(const c of checks)if(!['OK','ISSUE','NOT_APPLICABLE'].includes((r.content_checklist||{})[c]))errors.push('Chưa đối chiếu: '+c+'.');
 if(r.decision==='ACCEPT_AS_SCOPED'&&checks.some(c=>r.content_checklist[c]==='ISSUE'))errors.push('Có mục còn lỗi; cần xử lý hoặc chọn quyết định khác trước ACCEPT.');
 return errors;
}
function validateImport(value,data){
 if(value.inventory_digest!==data.inventory_digest||value.schema_version!==data.schema_version)throw Error('Inventory/version không khớp.');
 if(value.authenticated_approval_verified===true||value.release_eligible===true||value.training_export_eligible===true)throw Error('Workspace không nhận authenticated approval hoặc release flags.');
 if(!Array.isArray(value.records)||value.records.length!==data.items.length)throw Error('Cần đúng28records của inventory này.');
 const map={},seen=new Set();
 for(const r of value.records){
  const item=data.items.find(i=>i.selected_candidate_id===r.selected_candidate_id);
  if(!item||seen.has(r.selected_candidate_id)||r.reviewed_payload_sha256!==item.reviewed_payload_sha256)throw Error('ID trùng, không tồn tại hoặc stale digest.');
  seen.add(r.selected_candidate_id);const next=blank(item,data.checks);
  for(const k of FIELDS)next[k]=typeof r[k]==='string'?r[k]:null;
  for(const c of data.checks)next.content_checklist[c]=['OK','ISSUE','NOT_APPLICABLE'].includes((r.content_checklist||{})[c])?r.content_checklist[c]:null;
  next.saved=r.saved===true&&issues(next,item,data.checks).length===0;map[item.selected_candidate_id]=next;
 }
 return map;
}
function submission(data,map){
 const records=data.items.map(item=>{const r=map[item.selected_candidate_id]||blank(item,data.checks);return {...r,sample_number:item.sample_number,review_record_status:r.saved&&issues(r,item,data.checks).length===0?'DECLARED_CONTENT_REVIEW_UNAUTHENTICATED':'DRAFT_NOT_COUNTED'};});
 return {schema_version:data.schema_version,inventory_digest:data.inventory_digest,snapshot_scope:'SNAPSHOT_ONLY',submission_kind:'UNAUTHENTICATED_RESEARCHER_CONTENT_REVIEW_SUBMISSION',authenticated_approval_verified:false,release_eligible:false,training_export_eligible:false,stage2_execution_authorized:false,records};
}
if(typeof module!=='undefined')module.exports={blank,issues,validateImport,submission};
if(typeof document!=='undefined'){
 const data=JSON.parse(document.getElementById('dataset').textContent),$=id=>document.getElementById(id),key='pilot28-'+data.inventory_digest;
 let index=0,map=Object.fromEntries(data.items.map(i=>[i.selected_candidate_id,blank(i,data.checks)]));
 try{const stored=localStorage.getItem(key);if(stored)map=validateImport(JSON.parse(stored),data);}catch(e){$('storage').textContent='Chưa khôi phục draft: '+e.message+' Hãy dùng JSON backup.';}
 function current(){return data.items[index];}
 function persist(){try{localStorage.setItem(key,JSON.stringify(submission(data,map)));$('storage').textContent='Draft ở browser này. Tải JSON để backup.';}catch(e){$('storage').textContent='Browser không lưu draft được. Hãy tải JSON trước khi đóng.';}}
 function progress(){const done=data.items.filter(i=>map[i.selected_candidate_id].saved&&issues(map[i.selected_candidate_id],i,data.checks).length===0).length;$('progressText').textContent=done+'/28 đã ghi nhận';$('progress').value=done;Array.from($('queue').children).forEach((b,i)=>{b.className=(i===index?'active ':'')+(map[data.items[i].selected_candidate_id].saved?'done':'');});}
 function capture(){const item=current(),r=map[item.selected_candidate_id];for(const k of FIELDS)r[k]=$(k).value||null;data.checks.forEach((c,i)=>r.content_checklist[c]=$('check'+i).value||null);r.saved=false;persist();progress();}
 function render(){const item=current(),r=map[item.selected_candidate_id];$('heading').textContent='Mẫu '+String(item.sample_number).padStart(2,'0');$('type').textContent=item.question_type+' • Risk đề xuất '+item.risk;$('identity').textContent=item.selected_candidate_id+'\nPayload SHA256: '+item.reviewed_payload_sha256;for(const k of ['question','answer'])$(k).textContent=item[k];$('citation').textContent=item.citation;$('source').textContent=item.source_text;for(const k of FIELDS)$(k).value=r[k]||'';data.checks.forEach((c,i)=>$('check'+i).value=r.content_checklist[c]||'');$('message').textContent=r.saved?'Đã lưu quyết định do bạn nhập. Chưa xác thực approval.':'Chưa lưu quyết định cho mẫu này.';progress();}
 data.items.forEach((item,i)=>{const button=document.createElement('button');button.type='button';button.textContent=String(item.sample_number).padStart(2,'0');button.setAttribute('aria-label','Mẫu '+item.sample_number);button.onclick=()=>{index=i;render();};$('queue').appendChild(button);});
 data.checks.forEach((c,i)=>{const label=document.createElement('label');label.className='check';const text=document.createElement('span');text.textContent=c+'?';const select=document.createElement('select');select.id='check'+i;for(const [value,title] of [['','Chưa đối chiếu'],['OK','Đạt'],['ISSUE','Còn vấn đề'],['NOT_APPLICABLE','Không áp dụng']]){const option=document.createElement('option');option.value=value;option.textContent=title;select.appendChild(option);}select.onchange=capture;label.append(text,select);$('checks').appendChild(label);});
 for(const k of FIELDS)$(k).addEventListener('input',capture);
 $('reviewForm').onsubmit=e=>e.preventDefault();
 $('now').onclick=()=>{$('actual_review_timestamp').value=new Date().toISOString();capture();};
 $('save').onclick=()=>{capture();const r=map[current().selected_candidate_id],errors=issues(r,current(),data.checks);if(errors.length){$('message').textContent=errors.join('\n');return;}r.saved=true;persist();progress();$('message').textContent='Đã lưu '+r.decision+'. Đây là bản ghi nội dung do bạn khai báo, chưa xác thực approval. Tải JSON để backup.';};
 $('prev').onclick=()=>{index=Math.max(0,index-1);render();};$('next').onclick=()=>{index=Math.min(data.items.length-1,index+1);render();};
 $('download').onclick=()=>{const blob=new Blob([JSON.stringify(submission(data,map),null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='pilot28_content_review.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);};
 $('import').onchange=async e=>{try{const file=e.target.files[0];if(!file)return;const next=validateImport(JSON.parse(await file.text()),data);map=next;persist();render();$('message').textContent='Đã nhập backup cùng inventory. Đây chưa phải authenticated approval.';}catch(err){$('message').textContent='Không nhập được: '+err.message;}};
 render();
}
