// Replay the four installed prompts with virtual tools and clocks. No live writes.
const fs=require("fs"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const read=p=>fs.readFileSync(p,"utf8"),json=p=>JSON.parse(read(p));
const sha=c=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(c)+'\0'+c).digest('hex');
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
const roles=["MARKET_MONITOR","HEALTH","EVENING_AVAILABILITY","WEEKLY_QA"];
const folder="evidence/scheduler_qa/20261215_recovery/";
const release=json(folder+"dec30_scheduler_history.json");
let prompts=roles.map(role=>release.tasks[role].candidate_prompt);
if(process.argv[2]){
  const raw=read(process.argv[2]);
  if(raw.trimStart().startsWith("["))prompts=JSON.parse(raw);
  else prompts[0]=raw.trimStart().startsWith("{")?JSON.parse(raw).candidate_prompt:raw;
}
const controller="scripts/cfb_monitor_task.js",starter="scripts/cfb_producer_worker_start.js";
const reader=p=>read(p).match(/  function schedulerRuns\(v,id\) \{[^]*?\n  \}/)[0];
assert.equal(reader(controller),reader(starter));
const root="evidence/run_receipts/CFB_",health=json(root+"HEALTH_20261230_1630CT_RUN_STARTED.json");
const boxes=v=>({structuredContent:v}),asText=v=>({content:[{type:"text",text:JSON.stringify(v)}]});
const valid=["active","direct","mixed","deep","text","status-text","last-only","history-only"];
const invalid=["absent","unavailable","wrong-task","duplicate-task","malformed","nested-error"];
const inactive=["missing","ended","ambiguous","conflict","incomplete"];
const body=prompt=>prompt.split(/^\/\/ @exec:.*\r?\n/m)[1].split(/\/\/ END_EXEC|\r?\n\r?\n/)[0];
const timers=f=>f();
async function startup(i,style,mode){
  const role=roles[i],script=i===0?controller:starter,events=[],files={},tools={};
  const first=health.histories[role].runs[0],row={...first,recorded_status:"in_progress",completed_at:null};
  if(i===0)row.started_at=new Date(Date.parse(row.scheduled_for)-210000).toISOString();
  const instant=Date.parse(row.started_at)+30000;
  class Clock extends Date{constructor(...a){super(...(a.length?a:[instant]))}static now(){return instant}}
  let history=0,writes=0,blob;
  for(const label of ["github_fetch_commit","github_fetch_file","github_create_file","automations_peek","github_fetch","github_fetch_blob"]){
    const name=style?("mcp__"+label.replace("_","__")).toUpperCase():"mcp__codex_apps__"+label;
    tools[name]=async({path,content,jawbone_id,include_recent_runs,blob_sha})=>{
      let v;
      if(label==="automations_peek"){
        history++;assert.equal(include_recent_runs,true);
        if(mode==="unavailable")throw Error("history unavailable");
        const run=mode==="ended"?{...row,recorded_status:"completed"}:
          mode==="stale"?{...row,started_at:new Date(instant-3600000).toISOString()}:
          mode==="incomplete"?{...row,scheduled_for:null}:row;
        const runs=mode==="missing"?[]:mode==="ambiguous"?[row,{...row,id:"second"}]:
          mode==="conflict"?[row,{...row,recorded_status:"completed"}]:[run];
        const details={last_run:mode==="history-only"?null:runs[0],run_history:mode==="last-only"?null:{runs}};
        const task={id:mode==="wrong-task"?"other":jawbone_id,run_details:details};
        v={automations:mode==="duplicate-task"?[task,task]:[task]};
        if(mode==="direct")return v;
        if(mode==="mixed")return boxes({result:v});
        if(mode==="deep")return boxes(boxes(boxes(boxes(v))));
        if(mode==="text")return asText(v);
        if(mode==="status-text")return {content:[{type:"text",text:"Action completed."},...asText(v).content]};
        if(mode==="absent")return boxes({message:"unavailable"});
        if(mode==="nested-error")return boxes({isError:true,structuredContent:v});
        if(mode==="malformed")return boxes({automations:{}});
      }
      if(label==="github_fetch_blob"){
        blob=blob_sha;
        if(style===1)throw Error("offline fallback");
        v={content:read(script)};
      }
      if(label==="github_fetch_commit")v={commit:{sha:"a".repeat(40)}};
      if(label==="github_create_file"){writes++;assert(!files[path]);files[path]=content;v={commit_sha:"a".repeat(40)}}
      if(label==="github_fetch_file"){
        if(path.startsWith("scripts/"))files[path]=read(path);
        if(!files[path])return {isError:true,structuredContent:{error_code:"NOT_FOUND"}};
        v={content:files[path],sha:sha(files[path])};
      }
      if(label==="github_fetch")v={content:'{"workflow_runs":[]}'};
      return style===0?boxes(boxes(v)):style===1?{result:v}:asText(v);
    };
  }
  const invoke=new AsyncFunction('tools','ALL_TOOLS','store','text','Date','setTimeout',body(prompts[i]));
  let failure;
  try{await invoke(tools,Object.keys(tools).map(name=>({name})),()=>{},v=>events.push(v),Clock,timers)}
  catch(e){failure=e}
  assert.equal(history,i===1?4:1,String(failure||mode));
  if(i!==1){
    assert.equal(blob,sha(read(script)));
    assert.equal(Boolean(files[script]),style===1);
  }
  if(i===0&&!valid.includes(mode)){
    assert.equal(writes,0);assert(failure);
    assert.match(String(failure),/scheduler history failed/);assert.doesNotMatch(String(failure),/TypeError/);
    return;
  }
  if(failure)throw failure;
  assert.equal(writes,1);
  const paths=Object.keys(files).filter(p=>p.endsWith('_RUN_STARTED.json'));
  assert.equal(paths.length,1);
  const receipt=JSON.parse(files[paths[0]]);
  assert.equal(receipt.task_id,health.histories[role].task_id);
  assert.equal(events.at(-1).state,'CHECK_ACTIONS');
  if(i===1){
    assert.deepEqual(Object.keys(receipt.histories).sort(),[...roles].sort());
    for(const h of Object.values(receipt.histories)){
      if(valid.includes(mode))assert.deepEqual(h.runs,[row]);
      else{assert.deepEqual(h.runs,[]);assert(h.error);assert.doesNotMatch(h.error,/TypeError/)}
    }
  }else{
    if(i===0)assert.equal(receipt.run,"CFB_MARKET_MONITOR_20261230T190000Z_SLOT");
    else assert.equal(receipt.run,i===2?"CFB_EVENING_AVAILABILITY_20261229_1930CT":"CFB_WEEKLY_QA_20261227_0900CT");
    if(valid.includes(mode)){
      assert.equal(receipt.id,row.id);assert.equal(receipt.scheduled_for,row.scheduled_for);
      assert.equal(receipt.started_at,row.started_at);assert(!receipt.history_error);
    }else{
      assert.equal(receipt.id,null);assert.equal(receipt.scheduled_for,null);
      assert(receipt.history_error);assert.doesNotMatch(receipt.history_error,/TypeError/);
      assert.equal(events[0].history_error,receipt.history_error);
    }
  }
}
// Verify the immutable December receipts independently of the simulated starts.
async function verify(i,alter){
  const base=root+["","HEALTH_20261230_1630CT","EVENING_AVAILABILITY_20261229_1930CT","WEEKLY_QA_20261227_0900CT"][i];
  const path=base+"_RUN_STARTED.json",prior=json(path),end=json(base+"_RUN_CLOSURE.json");
  const audit=i===1?json(end.findings.path).audit:end.audit;
  const receipt={run:prior.run,path,commit:audit.head,blob:sha(read(path))};
  const code=body(prompts[i]).split("text(receipt);")[1];
  const invoke=new AsyncFunction("api","receipt","repo","prior","path","ref","ids","text","setTimeout",code);
  const ids={HEALTH:health.task_id};
  let result;
  const api=async(_,args)=>{
    const p=args.path,score=end.outputs?.scorecard;
    let content=read(p);
    // The cohort scorecard advances. Replay the exact blob bound at closure.
    if(p===score?.path&&sha(content)!==score.blob){
      assert.match(score.blob,/^[a-f0-9]{40}$/);
      content=require("node:child_process").execFileSync("git",["cat-file","blob",score.blob],{encoding:"utf8"});
    }
    if(alter&&p===end.terminal_candidate.path)content+=" ";
    return {content,sha:sha(content)};
  };
  await invoke(api,receipt,"offline",prior,path,receipt.commit,ids,v=>result=v,timers);
  assert.equal(result.workflow,audit.run);assert.deepEqual(result.end,end);
  if(i===1)assert.equal(result.natural,true);
}
(async()=>{
  for(const [i,role] of roles.entries()){
    const modes=[...valid,...invalid,...(i===1?[]:inactive),...(i>=2?["stale"]:[])];
    for(let style=0;style<3;style++)for(const mode of modes)
      await startup(i,style,mode).catch(e=>{console.error(role,style,mode);throw e});
    if(i){await verify(i,false);await assert.rejects(verify(i,true),/Changed/)}
    console.log("PASS",role,3*modes.length,"virtual starts",i?"and saved closure with tamper rejection":"");
  }
})().catch(e=>{console.error(e);process.exitCode=1});
