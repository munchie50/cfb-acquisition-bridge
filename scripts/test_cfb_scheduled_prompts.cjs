const fs=require("fs"),read=p=>fs.readFileSync(p,"utf8"),assert=require("node:assert/strict");
const sha=c=>require('crypto').createHash('sha1').update('blob '+Buffer.byteLength(c)+'\0'+c).digest('hex');
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
// Startup only. Pass a local live Monitor prompt to check it against the controller.
const prompts=JSON.parse(read('evidence/scheduler_qa/20261215_recovery/prompts.json'));
const raw=read(process.argv[2]||'evidence/scheduler_qa/20261215_recovery/dec17_monitor_repair.json');
prompts[0]=raw.trimStart().startsWith("{")?JSON.parse(raw).candidate_prompt:raw;
const controller="scripts/cfb_monitor_task.js",pin=sha(read(controller));
global.setTimeout=f=>f();
(async()=>{
for(let i=0;i<4;i++)for(let style=0;style<3;style++)
for(const mode of i?["active"]:["active","missing","ended","ambiguous","unavailable"]){
 const body=prompts[i].split(/^\/\/ @exec:.*\r?\n/m)[1];
 const prog=body.includes("// END_EXEC")?body.split("// END_EXEC")[0]:body.split(/\r?\n\r?\n/)[0];
 const files={},events=[],tools={};
 let missed=0,history=0,writes=0,blob;
 const row={id:"12345678-1234-1234-abcd-123456789abc",recorded_status:"in_progress",scheduled_for:new Date().toISOString(),started_at:new Date().toISOString()};
 if(i===0)row.started_at=new Date(Date.parse(row.scheduled_for)-210000).toISOString();
 if(mode==="ended")row.recorded_status="completed";
 for(const label of ["github_fetch_commit","github_fetch_file","github_create_file","automations_peek","github_fetch","github_fetch_blob"]){
  const name=style?("mcp__"+label.replace("_","__")).toUpperCase():"mcp__codex_apps__"+label;
  tools[name]=async({path,content,jawbone_id,url,blob_sha})=>{
    let v;
    if(label==="automations_peek"){
      history++;
      if(mode==="unavailable")throw Error("history unavailable");
      const runs=mode==="missing"?[]:mode==="ambiguous"?[row,{...row,id:"second"}]:[row];
      v={automations:[{id:jawbone_id,run_details:{last_run:runs[0],run_history:{runs}}}]};
    }
    if(label==="github_fetch_blob"){
      blob=blob_sha;
      if(style===1)throw Error("offline fallback");
      v={content:read(controller)};
    }
    if(label==="github_fetch_commit")v={commit:{sha:"a".repeat(40)}};
    if(label==="github_create_file"){writes++;assert(!files[path]);files[path]=content;v={commit_sha:"a".repeat(40)}}
    if(label==="github_fetch_file"){
      if(path.startsWith("scripts/"))files[path]=read(path);
      if(path.endsWith("_RUN_CLOSURE.json")&&missed++===1)files[path]=JSON.stringify({run:JSON.parse(Object.values(files).find(v=>v.startsWith("{"))).run,classification:"RUN_INCOMPLETE"});
      if(!files[path])return {isError:true,structuredContent:{error_code:"NOT_FOUND"}};
      v={content:files[path],sha:sha(files[path])}
    }
    if(label==="github_fetch")v={content:'{"workflow_runs":[]}'};
    return style===0?{structuredContent:{structuredContent:v}}:style===1?{result:v}:{content:[{type:"text",text:JSON.stringify(v)}]};
  };
 }
 const invoke=new AsyncFunction('tools','ALL_TOOLS','store','text',prog);
 let failure;
 try{await invoke(tools,Object.keys(tools).map(name=>({name})),()=>{},v=>events.push(v))}
 catch(e){failure=e}
 if(i===0){
   assert(history>0, String(failure||"Monitor skipped history"));
   if(prompts[0].includes("github_fetch_blob")){
     assert.equal(blob,pin);
     assert.equal(Boolean(files[controller]),style===1);
   }
   if(mode!=="active"){
     assert.equal(writes,0);
     const report=String(failure||JSON.stringify(events.at(-1)));
     assert.doesNotMatch(report,/RUN_PASS|CHECK_ACTIONS/);
     assert.match(report,mode==="unavailable"?/history unavailable|history.*error|history.*fail/i:/unique active|active.*invocation/i);
     continue;
   }
 }
 if(failure)throw failure;
 assert.equal(Object.keys(files).filter(p=>p.endsWith('_RUN_STARTED.json')).length,1);
 if(i===1)assert.equal(Object.keys(JSON.parse(Object.values(files)[0]).histories).length,4);
 assert.equal(i?events.at(-1).classification:events.at(-1).state,i?'RUN_INCOMPLETE':'CHECK_ACTIONS');
 if(i===0){
   const receipt=JSON.parse(Object.entries(files).find(([p])=>p.endsWith("_RUN_STARTED.json"))[1]);
   assert.equal(receipt.id,row.id);
   assert.equal(receipt.scheduled_for,row.scheduled_for);
   assert.equal(receipt.run,"CFB_MARKET_MONITOR_"+row.scheduled_for.slice(0,19).replace(/[-:]/g,"")+"Z_SLOT");
 }
 console.log("STARTUP ONLY",i,style);
}
})().catch(e=>{console.error(e);process.exitCode=1})
