async function startWorker(role, bridge, head, at=new Date()) {
  const repo="munchie50/cfb-acquisition-bridge";
  const ids={EVENING_AVAILABILITY:"6ae76df60e0c819182e2cfab1b83846a",WEEKLY_QA:"6ae76c7a6d38819190b5cae3bdd6cc53",MARKET_MONITOR:"6ae766e788d881919726d0eeb44450dd"};
  if (!ids[role]) throw Error("Unknown scheduled role");
  function value(r) {
    if (r.isError) throw Error(JSON.stringify(r.content).slice(0,500));
    const data=r.structuredContent;
    return data?.structuredContent??data;
  }
  // Both task controllers load as standalone functions. Keep this reader identical.
  function schedulerRuns(v,id) {
    for(let depth=0;depth<8;depth++){
      if(v?.isError||v?.error||v?.error_code)throw Error("Scheduler history unavailable");
      if(Array.isArray(v?.automations)){
        const matches=v.automations.filter(t=>t?.id===id);
        if(matches.length!==1)throw Error("Missing or duplicate scheduler task");
        const details=matches[0].run_details,runs=details?.run_history?.runs??[];
        if(!details||!Array.isArray(runs))throw Error("Invalid scheduler run history");
        return [details.last_run,...runs].filter(Boolean);
      }
      const inner=v?.structuredContent??v?.result;
      if(inner!=null){v=inner;continue}
      if(typeof v==="string"){try{v=JSON.parse(v);continue}catch{break}}
      if(!Array.isArray(v?.content))break;
      // A connector can put a status message before its JSON response.
      const parsed=[];
      for(const block of v.content){
        if(block?.type!=="text")continue;
        try{const item=JSON.parse(block.text);if(item&&typeof item==="object")parsed.push(item)}catch{}
      }
      if(parsed.length!==1)break;
      v=parsed[0];
    }
    throw Error("Scheduler task list unavailable");
  }
  let current=null, historyError=null;
  try {
    const raw=await bridge.mcp__codex_apps__automations_peek({jawbone_id:ids[role],include_recent_runs:true});
    const records=schedulerRuns(raw,ids[role]);
    const active=records.filter(r=>r.recorded_status==="in_progress"&&Math.abs(at-Date.parse(r.started_at))<30*60000);
    const unique=new Map(active.map(r=>[r.id,r]));
    if(unique.size!==1)throw Error("No unique active scheduler run, count "+unique.size);
    const row=active[0];
    if(typeof row.id!=="string"||!row.id.trim()||typeof row.started_at!=="string"||
       typeof row.scheduled_for!=="string"||!Number.isFinite(Date.parse(row.scheduled_for)))
      throw Error("Missing scheduler identity");
    if(records.some(r=>r.id===row.id&&(r.recorded_status!=="in_progress"||r.completed_at||
       r.started_at!==row.started_at||r.scheduled_for!==row.scheduled_for)))
      throw Error("Conflicting scheduler records");
    current=row;
  } catch(e) { historyError=String(e).slice(0,240); }
  const started=current?.started_at??at.toISOString();
  const startClock=new Date(started);
  const chicago=new Intl.DateTimeFormat("en-US",{timeZone:"America/Chicago",hourCycle:"h23",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",weekday:"short"});
  const parts=Object.fromEntries(chicago.formatToParts(current?.scheduled_for?new Date(current.scheduled_for):startClock).map(p=>[p.type,p.value]));
  const minutes=Number(parts.hour)*60+Number(parts.minute);
  const slots={MARKET_MONITOR:[420,780],EVENING_AVAILABILITY:[1170],WEEKLY_QA:[540]}[role];
  const candidates=slots.filter(slot=>Math.abs(slot-minutes)<=30);
  const stamp=startClock.toISOString().slice(0,19).replace(/[-:]/g,"")+"Z";
  const key=candidates.length===1?parts.year+parts.month+parts.day+"_"+String(Math.floor(candidates[0]/60)).padStart(2,"0")+String(candidates[0]%60).padStart(2,"0")+"CT":stamp+"_"+(current?.id.replace(/-/g,"")??"NO_SCHED_ID");
  const run="CFB_"+role+"_"+key;
  const path="evidence/run_receipts/"+run+"_RUN_STARTED.json";
  const data={schema:"CFB_ROLE_HANDOFF_V1",trigger:"scheduled",continuation_owner:"CFB_RECEIPT_WORKER_V1",run,role,
    task_id:ids[role],id:current?.id??null,scheduled_for:current?.scheduled_for??null,started_at:started,pinned_main:head,history_error:historyError};
  const content=JSON.stringify(data,null,2)+"\n";
  let commit;
  try {
    commit=value(await bridge.mcp__codex_apps__github_create_file({repository_full_name:repo,branch:"main",path,content,message:"Start scheduled "+run})).commit_sha;
  } catch(e) {
    if (!/conflict|already exists|409|422/i.test(String(e))) throw e;
    const result=value(await bridge.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/commits?sha=main&path="+path+"&per_page=2"}));
    const changes=JSON.parse(result.content);
    if (changes.length!==1) throw Error("Ambiguous original startup");
    commit=changes[0].sha;
  }
  const saved=value(await bridge.mcp__codex_apps__github_fetch_file({repository_full_name:repo,path,ref:commit}));
  const original=JSON.parse(saved.content);
  if (original.run!==run || original.task_id!==ids[role] || (original.id && data.id && original.id!==data.id) ||
      (original.scheduled_for && data.scheduled_for && original.scheduled_for!==data.scheduled_for) || original.continuation_owner!==data.continuation_owner)
    throw Error("Startup readback differs");
  const receipt={run,path,blob:saved.sha,commit};
  if(!original.id||!original.scheduled_for)receipt.history_error=original.history_error||"Unmatched scheduler startup";
  return receipt;
}
