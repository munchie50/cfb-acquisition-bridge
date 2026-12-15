async function monitor(native,step="resume",receipt,review,branch="main",catalog=[]) {
  const repo="munchie50/cfb-acquisition-bridge",role="MARKET_MONITOR";
  const task="6ae766e788d881919726d0eeb44450dd";
  const pause=ms=>new Promise(resolve=>setTimeout(resolve,ms));
  const tools={};
  for(const label of ["automations_peek","github_fetch","github_fetch_commit","github_fetch_file","github_create_file","github_fetch_blob","github_fetch_workflow_job_logs"]){
    const key="mcp__codex_apps__"+label,alias="mcp__"+label.replace("_","__");
    const name=[key,alias,...catalog.map(x=>x.name)].find(n=>[key,alias].includes(n.toLowerCase())&&typeof native[n]==="function");
    tools[key]=async args=>{
      if(!name)throw Error("Missing callable "+label);
      const raw=await native[name](args);
      let d=raw.structuredContent??raw.result;
      if(!d)for(const b of raw.content??[])if(b.type==="text"){try{d=JSON.parse(b.text);break}catch{}}
      d=d?.structuredContent??d??raw;
      if(raw.isError||d.isError||d.error||d.error_code){
        if(label==="github_fetch_file"&&(d.error_code==="NOT_FOUND"||d.error_data?.status===404||/\b404\b/.test(JSON.stringify(raw.content))))return {structuredContent:null};
        throw Error(label+" "+JSON.stringify(raw).slice(0,700));
      }
      return {structuredContent:d};
    };
  }
  const api=async(op,args)=>(await tools["mcp__codex_apps__github_"+op](args)).structuredContent;
  const history=async path=>{
    const url="https://api.github.com/repos/"+repo+"/commits?sha="+branch+"&path="+path+"&per_page=2";
    const rows=JSON.parse((await api("fetch",{url})).content);
    if(rows.length!==1||!rows[0].sha)throw Error("Ambiguous creation "+path);
    return rows[0].sha;
  };
  const get=(path,ref=branch)=>api("fetch_file",{repository_full_name:repo,path,ref});
  const head=async()=> (await api("fetch_commit",{repo_full_name:repo,commit_sha:branch})).commit.sha;
  const read=async b=>{
    const v=await get(b.path);
    if(!v||v.sha!==b.blob)throw Error("Binding mismatch "+b.path);
    if(!v.content)v.content=(await api("fetch_blob",{repository_full_name:repo,blob_sha:b.blob})).content;
    if(!v.content)throw Error("Empty binding "+b.path);
    return v.content;
  };
  const json=value=>JSON.stringify(value,null,2)+"\n";
  async function save(path,content){
    let ref;
    try{ref=(await api("create_file",{repository_full_name:repo,branch,path,content,message:"Record "+path.split("/").pop()})).commit_sha}
    catch(e){if(!/409|422|already exists|conflict/i.test(String(e)))throw e}
    const got=await get(path,ref||branch);
    if(!got||got.content!==content)throw Error("Readback conflict "+path);
    if(path.endsWith('_PUBLICATION_REQUEST.json'))return {path,blob:got.sha,commit:ref||await history(path)};
    return {path,blob:got.sha};
  }
  if(!receipt){
    if(branch!=="main")throw Error("Scheduled startup on main only");
    const data=(await tools.mcp__codex_apps__automations_peek({jawbone_id:task,include_recent_runs:true})).structuredContent;
    const d=data.automations.find(t=>t.id===task)?.run_details;
    const active=new Map([d?.last_run,...(d?.run_history?.runs||[])].filter(x=>x?.recorded_status==="in_progress").map(x=>[x.id,x]));
    if(active.size!==1)throw Error("No unique active Monitor invocation");
    const current=[...active.values()][0];
    if(!current.id||!current.started_at||!current.scheduled_for)throw Error("Missing scheduler identity");
    const slot=new Date(current.scheduled_for).toISOString().slice(0,19).replace(/[-:]/g,"")+"Z";
    const run="CFB_MARKET_MONITOR_"+slot+"_SLOT",path="evidence/run_receipts/"+run+"_RUN_STARTED.json";
    let saved=await get(path),commit,fresh=false;
    if(!saved){
      const body={schema:"CFB_ROLE_HANDOFF_V1",trigger:"scheduled",run,role,task_id:task,id:current.id,
        scheduled_for:current.scheduled_for,started_at:current.started_at,pinned_main:await head()};
      try{commit=(await api("create_file",{repository_full_name:repo,branch,path,content:json(body),message:"Start scheduled "+run})).commit_sha;fresh=!!commit}
      catch(e){if(!/409|422|already exists|conflict/i.test(String(e)))throw e}
    }
    commit=commit||await history(path);
    const original=await get(path,commit),prior=JSON.parse(original.content);
    if((saved&&saved.sha!==original.sha)||prior.run!==run||prior.role!==role||prior.trigger!=="scheduled"||
       prior.id!==current.id||prior.task_id!==task||prior.scheduled_for!==current.scheduled_for||prior.started_at!==current.started_at)
      throw Error("Slot already owned or altered "+run);
    receipt={run,role,path,blob:original.sha,commit};
    if(step==="start")return receipt;
    if(step==="resume"&&fresh)step="prepare";
  }
  const {run,path,blob,commit}=receipt;
  if(!/^CFB_MARKET_MONITOR_[A-Za-z0-9_]+$/.test(run)||path!=="evidence/run_receipts/"+run+"_RUN_STARTED.json"||
      (branch!=="main"&&!run.endsWith("_ISOLATED"))||!commit)throw Error("Invalid receipt");
  const ops="evidence/operational/"+run,base="evidence/run_receipts/"+run;
  const parse=async path=>{const a=await get(path);return a?JSON.parse(a.content):null};
  const wait=async(path,delays)=>{
    for(const delay of delays){
      if(delay)await pause(delay*1000);
      const x=await parse(path);if(x)return x;
    }
    return null;
  };
  async function status(sha) {
    const fetch=async p=>JSON.parse((await api("fetch",{url:"https://api.github.com/repos/"+repo+"/actions/"+p})).content);
    const runs=await fetch("runs?head_sha="+sha);
    const wf=runs.workflow_runs.find(x=>x.head_sha===sha&&x.path===".github/workflows/cfb_monitor_collection.yml"&&x.event==="push");
    if(!wf)return {pending:true,sha};
    const jobs=(await fetch("runs/"+wf.id+"/jobs")).jobs;
    const result={id:wf.id,sha,pending:wf.status!=="completed",jobs:jobs.map(j=>[j.name,j.conclusion||j.status])};
    for(const j of jobs.filter(j=>j.conclusion==="failure")){
      const log=(await api("fetch_workflow_job_logs",{repo_full_name:repo,job_id:j.id})).content;
      (result.errors??=[]).push(log.split("\n").filter(x=>/Error:|##\[error\]/.test(x)).slice(-3).map(x=>x.slice(0,300)));
    }
    return result;
  }
  const checkpoint=ops+"_ASSESSMENT.json";
  if(["resume","submit","gap","progress"].includes(step)){
    const delivery=await parse(base+"_PUBLICATION.json");
    let target=delivery?.request?.path||base+"_PUBLICATION_REQUEST.json";
    if(delivery&&!target.startsWith(base+"_PUBLICATION_REQUEST"))throw Error("Other request");
    let pending=await get(target);
    if(delivery&&!pending)throw Error("Missing published request");
    if(pending){
      if(!delivery){
        for(let i=2;;i++){
          const next=base+"_PUBLICATION_REQUEST_"+i+".json",v=await get(next);
          if(!v)break;
          target=next;pending=v;
        }
      }
      const req=JSON.parse(pending.content);
      if(req.run!==run||req.startup.blob!==blob||req.startup.path!==path)throw Error("Other request");
      review={request:{path:target,blob:pending.sha},request_commit:await history(target)};
      step="verify";
    }else{
      const closed=await parse(base+"_RUN_CLOSURE.json");
      if(closed){
        if(closed.run!==run||closed.classification!=="RUN_INCOMPLETE")throw Error("Unexpected closure");
        return {state:"RUN_INCOMPLETE",closure:closed};
      }
      const prior=await parse(checkpoint);
      if(prior){
        if(prior.run!==run||prior.startup!==blob||prior.commit!==commit)throw Error("Other assessment");
        if(step==="submit"&&json(prior.review)!==json(review))throw Error("Conflicting assessment");
        review=prior.review;step="submit";
      }else if(step==="resume")step="prepare";
    }
  }
  if(step==="verify"){
    const closure=await wait(base+"_RUN_CLOSURE.json",[0,25,20,20,15]);
    if(!closure){
      const flow=await status(review.request_commit);
      return {state:"CHECK_ACTIONS",workflow:flow};
    }
    if(closure.run!==run||closure.role!==role)throw Error("Other closure");
    if(closure.classification!=="RUN_PASS")return {state:"RUN_INCOMPLETE",closure};
    const d=await parse(base+"_PUBLICATION.json");
    if(!d||d.run!==run||d.collection.run_id!==closure.audit?.run||d.collection.head!==review.request_commit||d.request.path!==review.request.path||d.request.blob!==review.request.blob||closure.gaps.length||closure.audit?.status!=="success")throw Error("Unverified publication");
    const req=JSON.parse(await read(d.request));
    const rc=req.research_completion;
    if(req.run!==run||req.startup.blob!==blob||req.startup.path!==path||req.capture_blob!==d.outputs.source.blob||
       rc?.run!==run||rc.classification!=="RUN_PASS"||rc.gaps?.length!==0||
       !["six_market_review","personnel_review","venue_price_review","opportunity_screen","postseason_review"].every(k=>
       ["COMPLETE","NOT_APPLICABLE"].includes(rc.stages?.[k]?.status)&&rc.stages[k].basis?.trim()&&
       (k==="postseason_review"||rc.stages[k].status==="COMPLETE")))throw Error("Missing verified research");
    for(const k of ["review","companion"])if(req[k].blob!==d.outputs[k].blob||rc[k].blob!==req[k].blob)throw Error("Different research");
    const out=closure.outputs;
    for(const k of ["sheet","index","companion","source","review","decision","market","handoff"])
      if(!out[k]?.blob||out[k].blob!==d.outputs[k]?.blob||out[k].path!==d.outputs[k].path)throw Error("Different saved "+k);
    const [sheet,card,index]=await Promise.all([read(out.sheet),read(out.companion),read(out.index)]);
    const nav=JSON.parse(index.split("\x60\x60\x60cfb-frontier-json\n").pop().split("\x60\x60\x60")[0]);
    for(const [k,label] of [["sheet","CURRENT_HOT_SHEET"],["companion","CURRENT_BOWL_COMPANION"]]){
      const selected=nav.pointers.filter(p=>p.purpose.split(":")[0]===label);
      if(selected.length!==1||selected[0].blob!==out[k].blob||selected[0].path!==out[k].path)throw Error("Reader selection mismatch");
    }
    if(!sheet.includes(out.market.blob)||!sheet.includes(out.decision.blob)||!card.includes(run))throw Error("Reader content mismatch");
    return {state:"RUN_PASS",run,workflow:closure.audit.run,summary:sheet.slice(0,1100),card,links:["sheet","companion"].map(k=>"https://github.com/"+repo+"/blob/"+closure.audit.head+"/"+out[k].path)};
  }
  if(step==="gap"){
    if(branch!=="main"||!review.gaps?.length)throw Error("Provide concrete errors");
    const src=await get("scripts/cfb_research_gap.js");
    if(src.sha!=="e99dd461ffa1757ddf2bb45b9fd75f358bd3b9df")throw Error("Gap helper changed");
    const b=await save(ops+"_GAP_REVIEW.md",run+"\n"+review.gaps.join("\n")+"\n");
    return await eval("("+src.content+"\n)")(tools,receipt,b,review.gaps);
  }
  const packet=await wait(ops+"_REVIEW_INPUT.json",step==="prepare"?[0,35,17,15,12]:[0]);
  if(!packet)return {state:"CHECK_ACTIONS",receipt,workflow:await status(commit)};
  const x=packet.review_input,rows=x.decision_rows;
  if(packet.run!==run||packet.startup.blob!==blob||packet.startup.path!==path||x.head!==commit||!x.capture_blob||!rows.length||new Set(rows.map(r=>r.game_id)).size!==rows.length)throw Error("Unrelated review packet");
  let worker=await wait(ops+"_WORKER_SOURCE.json",[0]);
  if(worker&&(worker.run!==run||worker.startup.blob!==blob||worker.collection?.capture!==x.capture_blob||worker.collection.head!==commit||worker.collection.run!==x.run||worker.collection.attempt!==x.attempt))throw Error("Worker mismatch");
  if(!worker && packet.weekly_markets) {
    worker={groups:[],gaps:[{error:"Optional personnel source pending or unavailable. Research directly."}],
      fixtures:Object.entries(packet.weekly_markets).map(([game_id,v])=>({game_id,teams:[v.away,v.home]})),
      weekly_markets:packet.weekly_markets,collection:{run:x.run,head:commit,attempt:x.attempt,capture:x.capture_blob,recovered_by:x.source}};
  }
  if(step==="prepare"){
    if(!worker)return {state:"CHECK_ACTIONS",workflow:await status(commit),input:ops+"_REVIEW_INPUT.json"};
    const [old,evening,model,progress]=await Promise.all([read(packet.prior),read(packet.evening),read(packet.lineage),parse(ops+"_PROGRESS.json")]);
    if(progress&&(progress.run!==run||progress.capture!==x.capture_blob))throw Error("Stale review notes");
    const models=JSON.parse(model).rows;
    return {state:"REVIEW",receipt,run,progress,capture:x.capture_blob,observed:x.source,profile:x.profile,
      prior:old,evening:evening.slice(0,2200),previousReview:await read(packet.screen),sources:worker.groups.map(g=>[g.url,g.retrieved_utc,g.observations?.slice(0,2)]),gaps:worker.gaps.map(g=>[g.url,g.error]),
      games:rows.map(r=>{const m=models.find(t=>t.game_id===r.game_id),w=worker.weekly_markets[r.game_id];
        return [r.game_id,m.batch,m.away_team,m.home_team,m.kickoff_utc,r.state,r.reconciliation_utc,w.exclusion||w.markets.map(q=>[q.line,q.price,q.point_cushion??q.breakeven,q.model_probability])]}),
      order:"away spread/ML, home spread/ML, over, under. Third number raw cushion or ML break-even. Fourth is model win probability for ML."};
  }
  if(step==="progress"){
    if(!review?.notes?.trim()||review.capture!==x.capture_blob)throw Error("Expected bound review notes");
    return save(ops+"_PROGRESS.json",json({run,capture:x.capture_blob,notes:review.notes}));
  }
  if(!worker)throw Error("Resume prepare before submission");
  if(step!=="submit"||!review||review.capture!==x.capture_blob||!review.summary?.trim()||
     !review.card?.trim()||!review.reasoning?.trim()||!review.sources?.length||
     !review.sources.every(s=>/^https:\/\//.test(s.url)&&s.findings&&Number.isFinite(Date.parse(s.at)))||
     !Array.isArray(review.gaps)||!Array.isArray(review.checked))throw Error("Explicit current review, sources, checked IDs, summary, card and gaps required");
  const now=Date.now(),models=JSON.parse(await read(packet.lineage)).rows;
  if(!Number.isFinite(Date.parse(x.source))||now<Date.parse(x.source)||now-Date.parse(x.source)>900000)throw Error("Capture expired; refresh collection");
  const ids=new Set(review.checked);
  for(const r of rows){
    const m=models.find(m=>m.game_id===r.game_id);
    if(!m)throw Error("Unknown fixture");
    const kickoff=Date.parse(m.operational_kickoff_utc);
    if(kickoff>now && (kickoff-now<=72*3600000||Date.parse(m.latest_decision_deadline_utc)<=now+24*3600000)&&!ids.has(r.game_id))throw Error("Missing due review "+r.game_id);
  }
  for(const id of ids)if(!rows.some(r=>r.game_id===id))throw Error("Unknown checked game "+id);
  for(const change of review.changes||[]){
    const i=rows.findIndex(r=>r.game_id===change.game_id);
    if(i<0||!ids.has(change.game_id)||!change.reason)throw Error("Unreviewed change");
    if(change.state==="PASS"&&rows[i].state==="PASS")throw Error("Preserve prior PASS reason in ledger");
    if(change.state==="PASS"&&rows[i].state==="INCONCLUSIVE"){
      rows[i]={...rows[i],state:"PASS",reason:change.reason,reconciliation_utc:null};
    }else rows[i]=change;
  }
  for(const r of rows)if(r.state==="INCONCLUSIVE"&&Date.parse(r.reconciliation_utc)<=now)throw Error("Decision due "+r.game_id);
  const names=["six_market_review","personnel_review","venue_price_review","opportunity_screen","postseason_review"];
  if(!names.every(k=>review.stages?.[k]?.trim()))throw Error("Five stage findings required");
  const stages=Object.fromEntries(names.map(k=>[k,{status:review.gaps.length?"INCOMPLETE":"COMPLETE",basis:review.stages[k]}]));
  // Commit judgment before any derived write. Replay the same packet even if optional findings arrive later.
  const savedReview=await parse(checkpoint);
  if(savedReview&&json(savedReview.review)!==json(review))throw Error("Conflicting assessment");
  if(savedReview)worker=savedReview.worker;
  await save(checkpoint,json({run,startup:blob,commit,review,worker}));
  const source=await save(ops+"_SOURCE_REVIEW.json",json({run,role,startup:{path,blob,commit},index:packet.index,sheet:packet.sheet,fixtures:worker.fixtures,groups:[...worker.groups,...review.sources],gaps:review.gaps,worker_errors:worker.gaps,collection:worker.collection,screen:worker.weekly_markets}));
  const heading=run+" • "+x.source+" • CBS mixed-book observation "+x.capture_blob+"\n\n";
  const companion=await save(ops+"_BOWL_CARD.md","# Market Monitor • current card\n\n"+heading+review.card+"\n");
  const evidence=await save(ops+"_REVIEW.md","# Market Monitor review\n\n"+heading+review.reasoning+"\n\n"+review.summary+"\n\nChecked "+review.checked.join(", ")+"\n\n"+names.map(k=>review.stages[k]).join("\n\n")+"\n\nSources "+source.path+" "+source.blob+"\nEvening "+packet.evening.path+" "+packet.evening.blob+"\n");
  const {startup,index,market,decision,evening}=packet;
  const request={run,startup,index,market,decision,evening,review:evidence,companion,capture_blob:x.capture_blob,decision_rows:rows,summary:review.summary,
    research_completion:{run,review:evidence,companion,classification:review.gaps.length?"RUN_INCOMPLETE":"RUN_PASS",gaps:review.gaps,stages}};
  if(await parse(base+"_PUBLICATION.json")||await parse(base+"_RUN_CLOSURE.json"))throw Error("Resume existing terminal");
  const b=await save(base+"_PUBLICATION_REQUEST.json",json(request));
  return {state:"VERIFY",request:b,request_commit:b.commit,source,companion,review:evidence};
}
