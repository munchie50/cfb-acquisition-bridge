const fs=require("fs"),read=p=>fs.readFileSync(p,"utf8"),assert=require("node:assert/strict");
const sha=c=>require('crypto').createHash('sha1').update('blob '+Buffer.byteLength(c)+'\0'+c).digest('hex');
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
global.setTimeout=f=>f();
(async()=>{
for(let i=0;i<4;i++)for(let style=0;style<3;style++){
 const prog=JSON.parse(read('evidence/scheduler_qa/20261215_recovery/prompts.json'))[i].split('// @exec:')[1].split('\n').slice(1).join('\n').split(i?'\nWhen ':'\nIn subsequent')[0];
 const files={},events=[],tools={};
 let missed=0;
 const row={id:"12345678-1234-1234-abcd-123456789abc",recorded_status:"in_progress",scheduled_for:new Date().toISOString(),started_at:new Date().toISOString()};
 for(const label of ["github_fetch_commit","github_fetch_file","github_create_file","automations_peek","github_fetch"]){
  const name=style?("mcp__"+label.replace("_","__")).toUpperCase():"mcp__codex_apps__"+label;
  tools[name]=async({path,content,jawbone_id,url})=>{
    let v;
    if(label==="automations_peek")v={automations:[{id:jawbone_id,run_details:{last_run:row,run_history:{runs:[row]}}}]};
    if(label==="github_fetch_commit")v={commit:{sha:"a".repeat(40)}};
    if(label==="github_create_file"){assert(!files[path]);files[path]=content;v={commit_sha:"a".repeat(40)}}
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
 await new AsyncFunction('tools','ALL_TOOLS','store','text',prog)(tools,Object.keys(tools).map(name=>({name})),()=>{},v=>events.push(v));
 assert.equal(Object.keys(files).filter(p=>p.endsWith('_RUN_STARTED.json')).length,1);
 if(i===1)assert.equal(Object.keys(JSON.parse(Object.values(files)[0]).histories).length,4);
 assert.equal(i?events.at(-1).classification:events.at(-1).state,i?'RUN_INCOMPLETE':'CHECK_ACTIONS');
 console.log("PASS",i,style);
}
})().catch(e=>{console.error(e);process.exitCode=1})
