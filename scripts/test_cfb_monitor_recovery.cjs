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
  const prompt=json("evidence/scheduler_qa/20261215_recovery/dec17_monitor_repair.json").candidate_prompt;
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
  const draft={...x,head:rejected,attempt:1,run:41,capture:"updated test prices",capture_blob:sha("updated test prices")};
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
main().catch(e=>{console.error(e);process.exitCode=1});
