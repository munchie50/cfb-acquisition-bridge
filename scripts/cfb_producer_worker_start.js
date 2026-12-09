async function startWorker(role, bridge, head, at=new Date()) {
  const repo="munchie50/cfb-acquisition-bridge";
  const ids={EVENING_AVAILABILITY:"6ae76df60e0c819182e2cfab1b83846a",WEEKLY_QA:"6ae76c7a6d38819190b5cae3bdd6cc53",MARKET_MONITOR:"6ae766e788d881919726d0eeb44450dd"};
  if (!ids[role]) throw Error("Unknown scheduled role");
  function value(r) {
    if (r.isError) throw Error(JSON.stringify(r.content).slice(0,500));
    const data=r.structuredContent;
    return data?.structuredContent??data;
  }
  let current=null, historyError=null;
  try {
    const d=value(await bridge.mcp__codex_apps__automations_peek({jawbone_id:ids[role],include_recent_runs:true}));
    const row=d.automations.find(t=>t.id===ids[role]);
    const active=[row.run_details.last_run,...row.run_details.run_history.runs]
      .filter(r=>r?.recorded_status==="in_progress" && Math.abs(at-new Date(r.started_at))<30*60000);
    const unique=new Map(active.map(r=>[r.id,r]));
    if (unique.size===1) current=[...unique.values()][0];
  } catch(e) { historyError=String(e); }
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
  return {run,path,blob:saved.sha,commit};
}
