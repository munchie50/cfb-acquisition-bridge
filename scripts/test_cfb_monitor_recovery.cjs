// Offline replay. All writes and clocks are virtual. Run from repository root.
const fs=require("fs"),assert=require("node:assert/strict"),crypto=require("crypto");
const read=p=>fs.readFileSync(p,"utf8"), json=p=>JSON.parse(read(p));
const code=read("scripts/cfb_monitor_task.js");
const loadController=()=>eval("("+code+")");
const receipts="evidence/run_receipts/",ops="evidence/operational/";
const old="CFB_MARKET_MONITOR_20261215T130109Z_53ad2673ed788324a1999c0dd9f8805e";
const manual="CFB_MARKET_MONITOR_20261215T224408Z_MANUAL";
const packet=json(ops+old+"_REVIEW_INPUT.json"), x=packet.review_input;
const startup=json(receipts+old+"_RUN_STARTED.json");
const sha=content=>crypto.createHash("sha1").update("blob "+Buffer.byteLength(content)+"\0"+content).digest("hex");
const release=json("evidence/scheduler_qa/20261215_recovery/dec25_monitor_repair.json");
const candidate=process.argv[2]?read(process.argv[2]):json("evidence/scheduler_qa/20261215_recovery/dec30_scheduler_history.json").tasks.MARKET_MONITOR.candidate_prompt;
assert(candidate.includes(sha(code)),"candidate must load the actual installed controller");
// Only historical callers get the new pin in memory. The deployed prompt is tested verbatim.
function legacy(p){
  assert(p.includes(release.prior_controller));
  return p.replace(release.prior_controller,sha(code));
}
const store=new Map(),calls=[],active={...startup,recorded_status:"in_progress"};
let delay=0,crash="",denied=false,missing=false;
const contentFor=p=>store.has(p)?store.get(p):fs.existsSync(p)?read(p):undefined;
const closure=json(receipts+manual+"_RUN_CLOSURE.json");
const delivery=json(receipts+manual+"_PUBLICATION.json");
const createId=p=>p===delivery.request.path?delivery.collection.head:p.endsWith("_RUN_STARTED.json")?x.head:sha(p);
function mock(style){
  const t={};
  for(const label of ["github_fetch_file","github_fetch","github_fetch_commit","github_create_file","github_fetch_blob","github_fetch_workflow_job_logs","automations_peek"]){
    const key=style===0?"mcp__codex_apps__"+label:style===1?"mcp__"+label.replace("_","__"):("MCP__"+label.replace("_","__")).toUpperCase();
    t[key]=async({path,content,url,blob_sha})=>{
      calls.push(label);
      let d;
      if(label==="automations_peek")d={automations:[{id:startup.task_id,run_details:{last_run:active}}]};
      if(label==="github_fetch_commit")d={commit:{sha:startup.pinned_main}};
      if(label==="github_create_file"){
        if(store.has(path))return {isError:true,content:[{text:"409 conflict"}]};
        store.set(path,content);
        if(path.endsWith(crash)&&crash){crash="";throw Error("session lost")}
        d={commit_sha:createId(path)};
      }
      if(label==="github_fetch_file"){
        if(denied) return {isError:true,content:[{text:"403 forbidden"}]};
        const v=contentFor(path);
        if(v===undefined||(path.endsWith("_REVIEW_INPUT.json")&&(missing||delay-->0)))return {isError:true,structuredContent:{error_code:"NOT_FOUND"}};
        d={content:path===closure.outputs.index.path?"":v,sha:sha(v)};
      }
      if(label==="github_fetch_blob"){assert.equal(blob_sha,closure.outputs.index.blob);d={content:read(closure.outputs.index.path)}}
      if(label==="github_fetch_workflow_job_logs")d={content:"##[error]source changed"};
      if(label==="github_fetch"){
        const p=new URL(url).searchParams.get("path");
        d={content:JSON.stringify(p?[{sha:createId(p)}]:url.endsWith("/jobs")?{jobs:[{name:"collect",id:42,conclusion:"failure"}]}:{workflow_runs:[{id:8,path:".github/workflows/cfb_monitor_collection.yml",event:"push",head_sha:x.head,status:"completed"}]})};
      }
      return style===0?{structuredContent:d}:style===1?{result:{structuredContent:d}}:{content:[{type:"text",text:JSON.stringify(d)}]};
    }
  }
  return t;
}
const run=(style,step,r,a)=>{const tools=mock(style);return loadController()(tools,step,r,a,"main",Object.keys(tools).map(name=>({name})))};
async function main(){
  const trace=json("evidence/scheduler_qa/CFB_MONITOR_20261215_OCT29_REGRESSION_TRACE.json");
  const oct=trace.original_history.find(r=>r.id==="2639a2cf-5734-8332-9c2e-af52804b61a9");
  assert.equal(oct.recorded_status,"no_update");assert(Date.parse(oct.completed_at)-Date.parse(oct.started_at)<1500);
  for(const stamp of ["115755Z","180541Z"]){
    const base=receipts+"CFB_MARKET_MONITOR_20261029T"+stamp;
    const end=read(base+"_RUN_CLOSURE.md");
    assert(end.includes(sha(read(base+"_TERMINAL_CANDIDATE.md")))&&end.trim().endsWith("RUN_PASS")&&end.includes("36 future prediction PASS"));
  }
  global.setTimeout=f=>f(); Date.now=()=>Date.parse(x.source)+30000;
  const orig={...packet.startup,run:old,commit:x.head};
  const prompt=legacy(json("evidence/scheduler_qa/20261215_recovery/dec17_monitor_repair.json").candidate_prompt);
  const block=prompt.split(/^\/\/ @exec:.*\r?\n/m)[1].split("// END_EXEC")[0];
  const live=mock(0),AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
  live.mcp__codex_apps__github_fetch_blob=async({blob_sha})=>{
    assert.equal(blob_sha,sha(code));return {structuredContent:{content:code}};
  };
  const session=new Map();
  const replay=async(prog=block,a)=>{

    let event;
    await new AsyncFunction("tools","ALL_TOOLS","store","text","load","a",prog)(live,[],(k,v)=>session.set(k,v),out=>event=out,k=>session.get(k),a);
    return event;
  };
  const fresh=await replay();
  assert.equal(fresh.state,"CHECK_ACTIONS");
  const r=await run(2,"start");assert.deepEqual(await run(1,"start"),r);
  active.id="different";await assert.rejects(run(2,"start"),/owned/);active.id=startup.id;
  active.recorded_status="completed";await assert.rejects(run(0,"start"),/unique/);active.recorded_status="in_progress";
  const input=ops+r.run+"_REVIEW_INPUT.json",worker=ops+r.run+"_WORKER_SOURCE.json";
  const pkt={...packet,startup:{path:r.path,blob:r.blob},run:r.run};
  store.set(input,JSON.stringify(pkt));
  delay=3;
  const board=await replay();assert.equal(board.state,"REVIEW");assert.equal(board.games.length,40);
  assert.match(board.next,/submit/);assert.equal(board.capture,x.capture_blob);
  assert.equal(session.get("monitorEvidence").run,r.run);
  assert.deepEqual(session.get("monitorEvidence").games,board.games);
  await run(2,"progress",undefined,{capture:x.capture_blob,notes:"interrupted research"});
  assert.equal((await run(1,"resume")).progress.notes,"interrupted research");
  store.set(worker,JSON.stringify({...json(ops+old+"_WORKER_SOURCE.json"),startup:pkt.startup,run:r.run}));
  assert.deepEqual(board.games,(await run(0,"prepare",orig)).games);
  const valid=store.get(worker),swap=JSON.parse(valid);
  swap.collection.capture="changed";store.set(worker,JSON.stringify(swap));
  await assert.rejects(run(1,"resume"),/Worker mismatch/);store.set(worker,valid);
  missing=true;assert.match(JSON.stringify(await run(2,"prepare",r)),/source changed/);missing=false;
  denied=true;await assert.rejects(run(2,"prepare",r),/403/);denied=false;
  store.set(input,JSON.stringify({...pkt,review_input:{...x,head:"wrong"}}));await assert.rejects(run(0,"prepare",r),/Unrelated/);store.set(input,JSON.stringify(pkt));
  const req=json(delivery.request.path);
  const a={capture:x.capture_blob,summary:req.summary,card:read(req.companion.path),reasoning:read(req.review.path),checked:x.decision_rows.map(g=>g.game_id),changes:[],gaps:[],sources:[{url:"https://example.invalid/test",at:x.source,findings:"isolated replay only"}],stages:Object.fromEntries(Object.entries(req.research_completion.stages).map(([k,v])=>[k,v.basis]))};
  await assert.rejects(run(1,"submit",r,{...a,capture:"other"}),/Explicit/);
  await assert.rejects(run(2,"submit",r,{...a,checked:[]}),/Missing due/);
  const prior=x.decision_rows.find(g=>g.state==="PASS");
  await assert.rejects(run(0,"submit",r,{...a,changes:[{...prior,reason:"replace"}]}),/Preserve/);
  // Exercise the exact second call shown to the reviewer, including stored state recovery.
  const initial=new Map(store);
  await assert.rejects(replay(board.submit,{...a,checked:[]}),/Missing due/);
  assert.equal(store.size,initial.size);
  const submitted=await replay(board.submit,a);
  assert.equal(submitted.state,"CHECK_ACTIONS");
  assert(store.has(ops+r.run+"_ASSESSMENT.json"));
  assert(store.has(receipts+r.run+"_PUBLICATION_REQUEST.json"));
  const written=store.size;
  await replay();assert.equal(store.size,written);
  store.clear();for(const [path,content] of initial)store.set(path,content);
  console.log("PASS saved Monitor block, REVIEW, exact submit call, required coverage, request and idempotent resume");
  for(const suffix of ["_ASSESSMENT.json","_SOURCE_REVIEW.json","_BOWL_CARD.md","_REVIEW.md","_PUBLICATION_REQUEST.json"]){
    crash=suffix;await assert.rejects(run(2,suffix.startsWith("_ASSESS")?"submit":"resume",undefined,a),/session lost/);
  }
  const target=receipts+r.run+"_PUBLICATION_REQUEST.json";
  assert.deepEqual(JSON.parse(store.get(target)).decision_rows,x.decision_rows);
  const count=store.size;assert.equal((await run(1,"resume")).state,"CHECK_ACTIONS");assert.equal(store.size,count);
  // An actual changed-price rejection is different from a failed collection or a pending job.
  const first=store.get(target), rejected=createId(target), priorReceipt=JSON.parse(first);
  const draft={...x,decision_rows:x.decision_rows.map(v=>Object.fromEntries(Object.entries(v).reverse())),head:rejected,attempt:1,run:41,capture:"updated test prices",capture_blob:sha("updated test prices")};
  let pending=false, changed=false, other=false;
  const mockRetry=async(step,judgment)=>{
    const t=mock(0), key="mcp__codex_apps__github_", fetch=t[key+"fetch"], file=t[key+"fetch_file"];
    t[key+"fetch"]=async args=>{
      const url=new URL(args.url);
      if(url.searchParams.has("path"))return fetch(args);
      if(url.searchParams.get("head_sha")&&url.searchParams.get("head_sha")!==rejected)return fetch(args);
      const jobs=["collect","publish-reviewed"].map((name,id)=>({name,id,head_sha:rejected,run_attempt:1,conclusion:id?"failure":"success"}));
      const flow={id:41,path:".github/workflows/cfb_monitor_collection.yml",head_sha:rejected,event:"push",status:pending?"in_progress":"completed",run_attempt:1,conclusion:"failure"};
      return {structuredContent:{content:JSON.stringify(url.pathname.endsWith("/jobs")?{jobs}:{workflow_runs:[flow]})}};
    };
    t[key+"fetch_workflow_job_logs"]=async({job_id})=>({structuredContent:{content:job_id?
      (other?"ValueError: Authority advanced":"ValueError: CBS offers changed after review; inspect the new artifact before resubmitting"):
      x.source+" CFB_REVIEW_INPUT="+JSON.stringify(draft)}});
    t[key+"fetch_file"]=async args=>{
      const b=[packet.index,packet.market,packet.decision,packet.evening].find(v=>v.path===args.path);
      return b?{structuredContent:{sha:changed?"moved":b.blob}}:file(args);
    };
    return loadController()(t,step,r,judgment);
  };
  pending=true;assert.equal((await mockRetry("resume")).state,"CHECK_ACTIONS");pending=false;
  other=true;assert.equal((await mockRetry("resume")).state,"CHECK_ACTIONS");other=false;
  draft.attempt=2;await assert.rejects(mockRetry("resume"),/Unrelated price/);draft.attempt=1;
  changed=true;await assert.rejects(mockRetry("resume"),/Changed authority/);changed=false;
  const source=draft.source;draft.source=new Date(Date.now()-901000).toISOString();
  await assert.rejects(mockRetry("resume"),/expired/);draft.source=source;
  const update=await mockRetry("resume");
  assert.equal(update.state,"REPRICE");assert.equal(update.quotes,draft.capture);
  assert.equal(update.previousRequest,sha(first));
  await assert.rejects(mockRetry("submit",a),/Fresh price/);
  const revised={...a,capture:update.capture,previousRequest:update.previousRequest,reconciliation:"Reviewed changed spread"};
  await assert.rejects(mockRetry("submit",revised),/Reassess/);
  assert.equal(store.size,count);
  revised.card+=" Revised limit";revised.reasoning+=" Revised spread";
  const pendingRow=x.decision_rows.find(row=>row.state==="INCONCLUSIVE");
  await assert.rejects(mockRetry("submit",{...revised,changes:[{game_id:pendingRow.game_id,state:"PASS",reason:"A|B"}]}),/Invalid decision reason/);
  assert.equal(store.size,count);
  crash="_REVIEW_2.md";await assert.rejects(mockRetry("submit",revised),/session lost/);
  const sent=await mockRetry("resume");
  assert.equal(sent.state,"VERIFY");
  assert.equal(sent.request.path,receipts+r.run+"_PUBLICATION_REQUEST_2.json");
  assert.equal(sent.request_commit,createId(sent.request.path));assert.equal(store.get(target),first);
  const next=JSON.parse(store.get(sent.request.path));
  assert.deepEqual(next.decision_rows,priorReceipt.decision_rows);assert.equal(next.capture_blob,draft.capture_blob);
  assert(store.get(next.review.path).includes(revised.reconciliation));
  assert(store.get(next.companion.path).includes(revised.card));
  const n=store.size;assert.equal((await mockRetry("resume")).state,"CHECK_ACTIONS");assert.equal(store.size,n);
  console.log("PASS explicit reprice, authority, expiry, immutable numbered retry, partial recovery and duplicate prevention");
  // Follow the new request through independently read mock outputs. Never give this scheduled credit.
  const put=(path,value)=>{store.set(path,value);return {path,blob:sha(value)}};
  const outputs={review:next.review,companion:next.companion,market:packet.market,decision:packet.decision,
    source:put("test/capture",draft.capture),handoff:put("test/handoff",r.run)};
  outputs.sheet=put("test/sheet",outputs.market.blob+" "+outputs.decision.blob);
  const pointers=[{...outputs.sheet,purpose:"CURRENT_HOT_SHEET"},{...outputs.companion,purpose:"CURRENT_BOWL_COMPANION"}];
  outputs.index=put("test/index","\x60\x60\x60cfb-frontier-json\n"+JSON.stringify({pointers})+"\n\x60\x60\x60");
  const publication={run:r.run,outputs,request:{path:sent.request.path,blob:sent.request.blob},collection:{run_id:42,head:sent.request_commit}};
  put(receipts+r.run+"_PUBLICATION.json",JSON.stringify(publication));
  put(receipts+r.run+"_RUN_CLOSURE.json",JSON.stringify({run:r.run,role:r.role,classification:"RUN_PASS",gaps:[],outputs,audit:{run:42,status:"success",head:"mock"}}));
  // Run the actual saved startup block. The slot is already delivered, so no new writes.
  const before=store.size,restored=await replay();assert.equal(store.size,before);
  assert.equal(restored.state,"RUN_PASS");assert.equal(restored.links.length,2);
  assert(restored.card.includes("Revised limit"));
  store.set(next.companion.path,"tampered");
  await assert.rejects(replay(),/Binding mismatch/);
  console.log("PASS installed-format Monitor block, numbered delivery, both readers, altered card rejection");
  const manualReceipt={...req.startup,run:manual,commit:"retained"};
  for(const style of [0,1,2]){
    const v=await run(style,"resume",manualReceipt);assert.equal(v.state,"RUN_PASS");assert.equal(v.workflow,49666852545);assert.equal(v.card,read(req.companion.path));assert.equal(v.links.length,2);
  }
  const end=receipts+manual+"_RUN_CLOSURE.json";
  store.set(end,JSON.stringify({...closure,audit:{status:"failed"}}));await assert.rejects(run(0,"resume",manualReceipt),/Unverified/);
  store.set(end,JSON.stringify({...closure,classification:"RUN_INCOMPLETE"}));assert.equal((await run(2,"resume",manualReceipt)).state,"RUN_INCOMPLETE");store.delete(end);
  const invalid={...req,research_completion:{...req.research_completion,stages:{}}};
  store.set(delivery.request.path,JSON.stringify(invalid));
  store.set(receipts+manual+"_PUBLICATION.json",JSON.stringify({...delivery,request:{...delivery.request,blob:sha(JSON.stringify(invalid))}}));
  await assert.rejects(run(0,"resume",manualReceipt),/Missing verified research/);
  store.delete(delivery.request.path);store.delete(receipts+manual+"_PUBLICATION.json");
  store.set(req.companion.path,"corrupt");await assert.rejects(run(1,"resume",manualReceipt),/Binding mismatch/);
  console.log("PASS October historical terminals, early exit, 3 connector forms, blob/log fallback, slow and failed collection, identity, due review, capture, prior PASS, five interruptions, duplicate, manual reader replay and verifier negatives");
}
// The Dec 19 producer lost the cache at REVIEW. Only the virtual repository survives each call.
async function coldReview(){
  const folder="evidence/scheduler_qa/20261215_recovery/";
  const before=legacy(json(folder+"dec18_heartbeat_trial.json").tasks.find(t=>t.id===startup.task_id).candidate);
  const block=p=>p.split(/^\/\/ @exec:.*\r?\n/m)[1].split("// END_EXEC")[0];
  const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
  const run="CFB_MARKET_MONITOR_20261219T190000Z_SLOT",base=receipts+run,op=ops+run;
  const input=json(op+"_REVIEW_INPUT.json"),start=json(input.startup.path),draft=input.review_input;
  const actor={...start,recorded_status:"in_progress"};
  const stamp=Date.parse(draft.source)+50000;
  Date.now=()=>stamp;
  const saved=json(receipts+"CFB_MARKET_MONITOR_20261219T205614Z_MANUAL_PUBLICATION.json");
  const reviewed=json(saved.request.path);
  const proof=Object.entries(reviewed.research_completion.stages).map(([k,v])=>[k,v.basis]);
  const a={capture:draft.capture_blob,checked:draft.decision_rows.map(r=>r.game_id),summary:reviewed.summary,
    reasoning:read(reviewed.review.path),card:read(reviewed.companion.path),stages:Object.fromEntries(proof),
    sources:[{url:"https://example.invalid/replay",at:draft.source,findings:"offline coverage test only"}],changes:[],gaps:[]};
  for(const day of [18,19])for(const hour of [13,19]){
    const name="CFB_MARKET_MONITOR_202612"+day+"T"+hour+"0000Z_SLOT_ENDED_RECOVERY";
    const end=json(receipts+name+"_RUN_CLOSURE.json");
    assert.equal(end.classification,"RUN_INCOMPLETE");
    assert.equal(end.findings.blob,sha(read(end.findings.path)));
    assert.equal(json(end.findings.path).natural_delivery_credit,false);
  }
  store.clear();
  let late=true,omit=false;
  const writes=[];
  async function cell(program,assessment=a,style=0){
    const t=mock(style),keys=Object.keys(t),key=k=>keys.find(n=>n.toLowerCase().endsWith(k));
    const wrap=d=>style===0?{structuredContent:{structuredContent:d}}:style===1?{result:d}:{content:[{type:"text",text:JSON.stringify(d)}]};
    const file=t[key("fetch_file")],create=t[key("create_file")],fetch=t[key("fetch")];
    t[key("peek")]=async()=>wrap({automations:[{id:start.task_id,run_details:{last_run:actor}}]});
    t[key("fetch_blob")]=async({blob_sha})=>{
      assert.equal(blob_sha,sha(code));
      if(style===1)throw Error("fallback to main");
      return wrap({content:code});
    };
    t[key("fetch_file")]=async args=>{
      if((late&&args.path===op+"_WORKER_SOURCE.json")||(omit&&args.path===input.startup.path))
        return {isError:true,structuredContent:{error_code:"NOT_FOUND"}};
      return file(args);
    };
    t[key("fetch")]=async args=>{
      const path=new URL(args.url).searchParams.get("path");
      if(path===input.startup.path)return wrap({content:JSON.stringify([{sha:draft.head}])});
      return fetch(args);
    };
    t[key("create_file")]=async args=>{writes.push(args.path);return create(args)};
    const out=[],memory=new Map();
    const fn=new AsyncFunction("tools","ALL_TOOLS","store","load","text","a","findings",program);
    await fn(t,keys.map(name=>({name})),(k,v)=>memory.set(k,v),k=>memory.get(k),v=>out.push(v),assessment,"retained fixture review");
    return out.find(v=>v?.state)??out.at(-1);
  }
  assert.equal(sha(read(input.startup.path)),input.startup.blob);
  const old=await cell(block(before));
  assert.equal(old.capture,draft.capture_blob);
  await assert.rejects(cell('const run=eval("("+load("monitor")+")");text(await run("progress",{capture:load("monitorEvidence").capture,notes:findings}))'),/reading 'capture'/);
  assert.doesNotMatch(block(candidate),/\b(?:load|store)\(/);
  const board=await cell(block(candidate));
  assert.equal(board.state,"REVIEW");assert.equal(board.games.length,40);
  assert.deepEqual(board.games,old.games);assert.equal(board.capture,old.capture);
  assert.equal(board.previousReview,read(input.screen.path));
  const helper=board.submit.slice(0,board.submit.lastIndexOf("\n")+1);
  const progress=helper+board.progressCall;
  const refresh=helper+board.refresh;
  actor.recorded_status="completed";await assert.rejects(cell(progress),/unique active/);actor.recorded_status="in_progress";
  actor.id="unknown";await assert.rejects(cell(board.submit),/owned/);actor.id=start.id;
  omit=true;await assert.rejects(cell(progress),/startup write failed/);omit=false;
  await assert.rejects(cell(board.submit.replace(run,"CFB_MARKET_MONITOR_20261219T130000Z_SLOT")),/Different active slot/);
  await assert.rejects(cell(board.submit,{...a,capture:"stale"}),/Explicit current review/);
  await assert.rejects(cell(board.submit,{...a,checked:[]}),/Missing due/);
  await assert.rejects(cell(board.submit,{...a,sources:[]}),/Explicit current review/);
  Date.now=()=>stamp+901000;
  await assert.rejects(loadController()(mock(0),"submit",{...input.startup,run,commit:draft.head},a),/Capture expired/);
  Date.now=()=>stamp;
  assert.equal(writes.length,0);
  const note=await cell(progress,undefined,1);
  assert.equal(note.path,op+"_PROGRESS.json");
  assert.equal(JSON.parse(store.get(note.path)).capture,board.capture);
  late=false;
  const fresh=await cell(refresh,undefined,2);
  assert.equal(fresh.progress.notes,"retained fixture review");assert.equal(fresh.capture,board.capture);
  assert.deepEqual(fresh.games,board.games);assert(fresh.sources.length);
  const resumed=await cell(block(candidate));assert.equal(resumed.progressCall,null);
  assert.equal((await cell(resumed.submit)).state,"CHECK_ACTIONS");
  const target=base+"_PUBLICATION_REQUEST.json",req=JSON.parse(store.get(target));
  assert.deepEqual(req.decision_rows,draft.decision_rows);assert.equal(req.capture_blob,board.capture);
  assert.equal((await cell(board.submit)).state,"CHECK_ACTIONS");
  assert.deepEqual(writes,[op+"_PROGRESS.json",op+"_ASSESSMENT.json",op+"_SOURCE_REVIEW.json",op+"_BOWL_CARD.md",op+"_REVIEW.md",target]);
  // Only a separate verifier's delivery and both reader bindings may release the result.
  const put=(path,value)=>{store.set(path,value);return {path,blob:sha(value)}};
  const outputs={review:req.review,companion:req.companion,market:input.market,decision:input.decision,
    source:put("test/cbs",draft.capture),handoff:put("test/handoff",run)};
  assert.equal(outputs.source.blob,board.capture);
  outputs.sheet=put("test/sheet",outputs.market.blob+" "+outputs.decision.blob);
  const pointers=[{...outputs.sheet,purpose:"CURRENT_HOT_SHEET"},{...outputs.companion,purpose:"CURRENT_BOWL_COMPANION"}];
  outputs.index=put("test/index","\x60\x60\x60cfb-frontier-json\n"+JSON.stringify({pointers})+"\n\x60\x60\x60");
  put(base+"_PUBLICATION.json",JSON.stringify({run,outputs,request:{path:target,blob:sha(store.get(target))},collection:{run_id:19,head:createId(target)}}));
  put(base+"_RUN_CLOSURE.json",JSON.stringify({run,role:start.role,classification:"RUN_PASS",gaps:[],outputs,audit:{run:19,status:"success",head:"isolated"}}));
  const result=await cell(block(candidate));assert.equal(result.state,"RUN_PASS");assert.equal(result.links.length,2);
  store.set(outputs.sheet.path,"altered");await assert.rejects(cell(block(candidate)),/Binding mismatch/);
  assert.equal(writes.length,6);
  console.log("PASS Dec 18/19 incomplete history preserved, Dec 19 cache failure reproduced, 40 rows unchanged, empty cache at progress, refresh, submit, retry and both reader checks");
}
// Replay the Dec 25 mismatched clock using its real slot, quote packet and scheduler row.
// All subsequent files, Actions responses and clock advances live only in memory.
async function restart(){
  store.clear();
  const row=release.evidence,actor={id:row.id,scheduled_for:row.scheduled_for,started_at:row.started_at,recorded_status:"in_progress"};
  const start=json(row.original_receipt),run=start.run,op=ops+run,base=receipts+run;
  const input=op+"_REVIEW_INPUT.json",original=json(input),x=original.review_input;
  const marker=base+"_MARKET_REFRESH.json",replacement=op+"_REFRESH_INPUT.json";
  const request=base+"_PUBLICATION_REQUEST.json",observation=op+"_START_OBSERVATION.json";
  const instant=Date.parse(row.started_at),at=n=>new Date(instant+n).toISOString();
  let clock=instant,drift=false,duplicate=false,changed=false,extra=false,invalidParent=false;
  Date.now=()=>clock;
  assert.equal(start.id,actor.id);assert.equal(x.head,row.original_commit);
  assert.equal(sha(read(row.original_receipt)),original.startup.blob);
  const wf={id:110,path:".github/workflows/cfb_monitor_collection.yml",head_sha:sha(marker),event:"push",
    head_branch:"main",status:"in_progress",run_attempt:1,conclusion:null};
  const jobs=["collect","research-role"].map(name=>({name,run_id:wf.id,head_sha:wf.head_sha,run_attempt:1,conclusion:"success"}));
  const writes=[],key="mcp__codex_apps__",wrap=structuredContent=>({structuredContent});
  const files=()=>[...Object.values(original).filter(b=>b?.path&&b.blob).map(b=>({type:"blob",path:b.path,
    sha:changed&&b===original.decision?"changed":b.blob})),{type:"blob",path:input,sha:sha(read(input))},
    ...[...store.entries()].map(([path,s])=>({type:"blob",path,sha:sha(s)}))];
  const tools=mock(0),gh=key+"github_",create=tools[gh+"create_file"];
  tools[key+"automations_peek"]=async()=>wrap({automations:[{id:start.task_id,run_details:{last_run:actor,
    run_history:{runs:[{...actor,...(drift?{started_at:start.started_at}:{})},...(extra?[{...actor,id:"second"}]:[])]}}}]});
  tools[gh+"fetch_blob"]=async({blob_sha})=>{assert.equal(blob_sha,sha(code));return wrap({content:code})};
  tools[gh+"create_file"]=async a=>{writes.push(a.path);return create(a)};
  tools[gh+"fetch"]=async({url})=>{
    const u=new URL(url),path=u.searchParams.get("path");
    let data;
    if(path){
      const first=path===row.original_receipt;
      const entry={sha:first?x.head:sha(path),parents:[{sha:invalidParent?"other":start.pinned_main}],
        commit:{committer:{date:first?"2026-12-25T18:56:35Z":at(0)}}};
      data=duplicate?[entry,entry]:[entry];
    }else if(u.pathname.includes("/git/trees/"))data={truncated:false,tree:files()};
    else if(u.pathname.endsWith("/jobs"))data={jobs};
    else data={workflow_runs:[wf]};
    return wrap({content:JSON.stringify(data)});
  };
  const invoke=async(prog,a)=>{
    const out=[],Fn=Object.getPrototypeOf(async function(){}).constructor;
    await new Fn("tools","ALL_TOOLS","text","a",prog)(tools,[],v=>out.push(v),a);
    return out[0];
  };
  const block=candidate.split(/^\/\/ @exec:.*\r?\n/m)[1].split("// END_EXEC")[0];
  const resume=()=>invoke(block);
  for(const [k,v,re] of [["id","other",/owned/],["started_at",at(6000),/Unverified/],
    ["started_at","2026-12-25T18:55:00Z",/Unverified/],["recorded_status","completed",/unique active/]]){
    const value=actor[k];actor[k]=v;await assert.rejects(resume(),re);actor[k]=value;
  }
  drift=true;await assert.rejects(resume(),/Conflicting active/);drift=false;
  invalidParent=true;await assert.rejects(resume(),/Unverified/);invalidParent=false;
  duplicate=true;await assert.rejects(resume(),/Ambiguous/);duplicate=false;
  extra=true;await assert.rejects(resume(),/unique active/);extra=false;
  assert.equal(writes.length,0);
  actor.started_at=start.started_at;clock=Date.parse(x.source)+30000;
  const stale=await resume();assert.equal(stale.state,"REVIEW");
  actor.started_at=row.started_at;clock=instant;
  const waiting=await invoke(stale.submit,{});
  assert.equal(waiting.state,"CHECK_ACTIONS");assert.equal(waiting.workflow.sha,sha(marker));
  const recorded=JSON.parse(store.get(observation)),m=JSON.parse(store.get(marker));
  assert.equal(recorded.original_start,start.started_at);assert.equal(recorded.observed_start,row.started_at);
  assert.deepEqual(m.startup,original.startup);assert.equal(m.input.blob,sha(read(input)));
  assert.equal(m.expired_capture,x.capture_blob);
  assert.equal((await resume()).state,"CHECK_ACTIONS");
  assert.deepEqual(writes,[observation,marker]);
  wf.status="completed";wf.conclusion="success";clock+=60000;
  await assert.rejects(resume(),/missing/);
  const second=structuredClone(original),fresh=second.review_input;
  second.refresh={path:marker,blob:sha(store.get(marker))};
  Object.assign(fresh,{run:wf.id,attempt:1,head:wf.head_sha,source:at(45000)});
  fresh.decision_rows=fresh.decision_rows.map(v=>Object.fromEntries(Object.entries(v).reverse()));
  const put=()=>store.set(replacement,JSON.stringify(second));put();
  changed=true;await assert.rejects(resume(),/Changed refresh authority/);changed=false;
  jobs[0].conclusion="failure";await assert.rejects(resume(),/Unverified refresh workflow/);jobs[0].conclusion="success";
  for(const [obj,k,v] of [[fresh,"source",at(90000)],[fresh,"source",x.source],[fresh,"head",x.head],
    [fresh,"attempt",2],[fresh,"run",111],[fresh.decision_rows[0],"state","CHANGED"],[second.refresh,"blob","wrong"]]){
    const keep=obj[k];obj[k]=v;put();await assert.rejects(resume(),/refresh input/);obj[k]=keep;put();
  }
  const ready=await resume();assert.equal(ready.state,"REVIEW");assert.equal(ready.games.length,40);
  assert.equal(ready.capture,stale.capture);assert.equal(ready.observed,at(45000));
  assert.equal(ready.refreshInput,sha(store.get(replacement)));
  assert.equal((await resume()).refreshInput,ready.refreshInput);
  const sample=json(receipts+"CFB_MARKET_MONITOR_20261219T205614Z_MANUAL_PUBLICATION_REQUEST.json");
  const a={checked:fresh.decision_rows.map(g=>g.game_id),summary:"offline test",card:"isolated refreshed card",
    reasoning:"isolated refreshed review",sources:[{url:"https://example.invalid",at:at(49000),findings:"test only"}],
    changes:[],gaps:[],stages:Object.fromEntries(Object.keys(sample.research_completion.stages).map(k=>[k,"test"]))};
  await assert.rejects(invoke(ready.submit,a),/Reassess/);
  a.reconciliation="Checked refreshed numbers";
  await assert.rejects(invoke(ready.submit,{...a,refreshInput:"other"}),/Wrong refreshed/);
  await assert.rejects(invoke(ready.submit,{...a,sources:[{...a.sources[0],at:x.source}]}),/Reassess/);
  await assert.rejects(invoke(ready.submit,{...a,checked:[]}),/Missing due/);
  clock+=901000;await assert.rejects(resume(),/expired refresh/);clock-=901000;
  assert.deepEqual(writes,[observation,marker]);
  const initial=new Map(store);
  // The original attempt was interrupted after assessment but before first request.
  const oldAssessment=JSON.stringify({run,startup:original.startup.blob,commit:x.head,review:{capture:x.capture_blob}});
  store.set(op+"_ASSESSMENT.json",oldAssessment);
  const recovered=await resume();assert.equal(recovered.state,"REVIEW");
  assert.equal((await invoke(recovered.submit,a)).state,"CHECK_ACTIONS");
  assert.equal(store.get(op+"_ASSESSMENT.json"),oldAssessment);
  assert.equal(JSON.parse(store.get(request)).review.path,op+"_REVIEW_REFRESH.md");
  store.clear();for(const item of initial)store.set(...item);writes.length=2;
  crash="_ASSESSMENT.json";await assert.rejects(invoke(ready.submit,a),/session lost/);
  await resume();await resume();
  assert.equal(writes.filter(p=>p===request).length,1);
  assert.equal(writes.filter(p=>p===marker).length,1);
  assert.equal(writes.filter(p=>p.endsWith("_RUN_STARTED.json")).length,0);
  const sent=JSON.parse(store.get(request));
  assert.deepEqual(sent.startup,original.startup);assert.deepEqual(sent.decision_rows,x.decision_rows);
  assert.equal(sent.capture_blob,fresh.capture_blob);assert(store.get(sent.review.path).includes(a.reconciliation));
  const source=JSON.parse(store.get(op+"_SOURCE_REVIEW.json"));
  assert.equal(source.collection.input.blob,ready.refreshInput);assert.equal(source.collection.recovered_by,fresh.source);
  console.log("PASS Dec 25 original receipt and later observation, stale submit, single refresh, same-price reassessment, conflicts, expiry, interrupted writes and first request");
}
async function decisionText(){
  // Replay the original submission before any checkpoint, using only saved inputs.
  const name="CFB_MARKET_MONITOR_20261230T190000Z_SLOT",op=ops+name,base=receipts+name;
  const assessment=json(op+"_ASSESSMENT.json"),expected=json(base+"_PUBLICATION_REQUEST.json");
  const receipt={run:name,...expected.startup,commit:assessment.commit};
  Date.now=()=>Date.parse(assessment.worker.collection.recovered_by)+300000;
  const tools=mock(0),key="mcp__codex_apps__github_fetch_file",file=tools[key];
  tools[key]=async args=>{
    if(!store.has(args.path)&&(args.path.startsWith(base+"_")||args.path===op+"_ASSESSMENT.json"))
      return {isError:true,structuredContent:{error_code:"NOT_FOUND"}};
    return file(args);
  };
  const submit=review=>loadController()(tools,"submit",receipt,review);
  const game="401874395",pick=rows=>rows.find(r=>r.game_id===game);
  store.clear();
  const attempt=async(reason,extra={})=>{
    const review=structuredClone(assessment.review);
    Object.assign(pick(review.changes),{reason},extra);
    await assert.rejects(submit(review),new RegExp("Invalid decision reason for "+game));
    assert.equal(store.size,0);
  };
  for(const bad of [null,12,"","  ","\u0085","a|b","a\x60b","\t","a\nb","a\rb","a\x00b","<tag>","a > b"])
    await attempt(bad);
  await attempt("bound >200",{state:"CONDITIONAL",review_ref:"proof"});
  await attempt("bound >200",{review_ref:"proof"});
  const test=structuredClone(assessment.review);
  pick(test.changes).reason="wind <15, margin >= +3.5, total <=52, yards > 200";
  const sample=await submit(test);
  assert.equal(pick(JSON.parse(store.get(sample.request.path)).decision_rows).reason,
    "wind less than 15, margin at least +3.5, total at most 52, yards more than 200");
  store.clear();
  const sent=await submit(assessment.review);
  assert.equal(sent.state,"VERIFY");
  const row=pick(expected.decision_rows);
  assert.match(row.reason,/ISU rush >200/);
  row.reason=row.reason.replace("ISU rush >200","ISU rush more than 200");
  assert.deepEqual(JSON.parse(store.get(sent.request.path)),expected);
  assert.equal(store.get(op+"_ASSESSMENT.json"),read(op+"_ASSESSMENT.json"));
  console.log("PASS Dec 30 all 40 rows and original assessment, numeric comparisons, unsafe text and proof protection before save");
}
main().then(coldReview).then(restart).then(decisionText).catch(e=>{console.error(e);process.exitCode=1});
