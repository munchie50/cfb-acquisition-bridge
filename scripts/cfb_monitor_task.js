async function monitor(native,step="resume",receipt,review,branch="main",catalog=[]) {
  const repo="munchie50/cfb-acquisition-bridge",role="MARKET_MONITOR";
  const task="6ae766e788d881919726d0eeb44450dd";
  const pause=ms=>new Promise(resolve=>setTimeout(resolve,ms));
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
  const tools={};
  for(const label of ["automations_peek","github_fetch","github_fetch_commit","github_fetch_file","github_create_file","github_fetch_blob","github_fetch_workflow_job_logs"]){
    const key="mcp__codex_apps__"+label,alias="mcp__"+label.replace("_","__");
    const name=[key,alias,...catalog.map(x=>x.name)].find(n=>[key,alias].includes(n.toLowerCase())&&typeof native[n]==="function");
    tools[key]=async args=>{
      if(!name)throw Error("Missing callable "+label);
      let raw;
      try{raw=await native[name](args)}
      catch(err){
        const code=err?.status??err?.response?.status;
        if(label==="github_fetch_file" && /^evidence\/(run_receipts|operational)\/CFB_MARKET_MONITOR_\d{8}T\d{6}Z_SLOT_/.test(args.path) &&
           !/\b(401|403|429)\b|forbidden|unauthorized|rate limit/i.test(String(err)) &&
           (code!=null?Number(code)===404:/\b(?:HTTP(?: error)?|GitHub API error|status(?: code)?|Error)[: ]+404\b/i.test(String(err))))
          return {structuredContent:null};
        throw Error(label+" "+String(err).slice(0,300));
      }
      if(label==="automations_peek")return {structuredContent:schedulerRuns(raw,args.jawbone_id)};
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
  const creation=async path=>{
    const url="https://api.github.com/repos/"+repo+"/commits?sha="+branch+"&path="+path+"&per_page=2";
    const rows=JSON.parse((await api("fetch",{url})).content);
    if(rows.length!==1||!rows[0].sha)throw Error("Ambiguous creation "+path);
    return rows[0];
  };
  const history=async path=>(await creation(path)).sha;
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
  // Python saves sorted keys. Do not treat key order as a change in a decision.
  const canonical=v=>JSON.stringify(v,(_,x)=>x&&typeof x==="object"&&!Array.isArray(x)?
    Object.fromEntries(Object.keys(x).sort().map(k=>[k,x[k]])):x);
  const usable=stamp=>Number.isFinite(Date.parse(stamp))&&Date.parse(stamp)<=Date.now()&&Date.now()-Date.parse(stamp)<=900000;
  async function save(path,content){
    let ref;
    try{ref=(await api("create_file",{repository_full_name:repo,branch,path,content,message:"Record "+path.split("/").pop()})).commit_sha}
    catch(e){if(!/409|422|already exists|conflict/i.test(String(e)))throw e}
    const got=await get(path,ref||branch);
    if(!got||got.content!==content)throw Error("Readback conflict "+path);
    if(/_PUBLICATION_REQUEST(?:_\d+)?\.json$/.test(path))return {path,blob:got.sha,commit:ref||await history(path)};
    return {path,blob:got.sha};
  }
  if(!receipt){
    let stage="scheduler history";
    try{
      if(branch!=="main")throw Error("Scheduled startup on main only");
      const records=(await tools.mcp__codex_apps__automations_peek({jawbone_id:task,include_recent_runs:true})).structuredContent;
      const active=new Map(records.filter(x=>x.recorded_status==="in_progress").map(x=>[x.id,x]));
      if(active.size!==1)throw Error("No unique active Monitor invocation, count "+active.size);
      const current=[...active.values()][0];
      if(!current.id||!current.started_at||!current.scheduled_for)throw Error("Missing scheduler identity");
      if(records.some(x=>x.id===current.id&&(x.recorded_status!=="in_progress"||x.completed_at||
         x.scheduled_for!==current.scheduled_for||x.started_at!==current.started_at)))
        throw Error("Conflicting active invocation");
      const slot=new Date(current.scheduled_for).toISOString().slice(0,19).replace(/[-:]/g,"")+"Z";
      const run="CFB_MARKET_MONITOR_"+slot+"_SLOT",path="evidence/run_receipts/"+run+"_RUN_STARTED.json";
      stage="slot lookup";
      let saved=await get(path),commit,fresh=false;
      if(!saved){
        stage="main lookup";
        const body={schema:"CFB_ROLE_HANDOFF_V1",trigger:"scheduled",run,role,task_id:task,id:current.id,
          scheduled_for:current.scheduled_for,started_at:current.started_at,pinned_main:await head()};
        stage="startup write";
        try{commit=(await api("create_file",{repository_full_name:repo,branch,path,content:json(body),message:"Start scheduled "+run})).commit_sha;fresh=!!commit}
        catch(e){if(!/409|422|already exists|conflict/i.test(String(e)))throw e}
      }
      stage="startup readback";
      const first=commit?null:await creation(path);
      commit=commit||first.sha;
      const original=await get(path,commit),prior=JSON.parse(original.content);
      if((saved&&saved.sha!==original.sha)||prior.schema!=="CFB_ROLE_HANDOFF_V1"||prior.run!==run||prior.role!==role||prior.trigger!=="scheduled"||
         prior.id!==current.id||prior.task_id!==task||prior.scheduled_for!==current.scheduled_for)
        throw Error("Slot already owned or altered "+run);
      receipt={run,role,path,blob:original.sha,commit};
      if(prior.started_at!==current.started_at){
        // A later attempt can resume only the one unchanged original, never claim a new slot.
        const originalAt=Date.parse(prior.started_at),created=Date.parse(first?.commit?.committer?.date);
        const observed=Date.parse(current.started_at);
        if(!saved||!first||first.parents?.length!==1||first.parents[0].sha!==prior.pinned_main||
           !/^[0-9a-f]{40}$/.test(prior.pinned_main)||!/^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/.test(current.id)||
           !(originalAt<observed&&observed<=Date.now()&&Math.floor(originalAt/1000)*1000<=created&&created<=observed))
          throw Error("Unverified scheduler start change "+run);
        receipt.observation={run,role,task_id:task,id:current.id,scheduled_for:current.scheduled_for,
          startup:{path,blob:original.sha,commit},original_start:prior.started_at,observed_start:current.started_at};
      }
      if(step==="start")return receipt;
      if(step==="resume"&&fresh)step="prepare";
    }catch(err){throw Error(stage+" failed: "+String(err).slice(0,350))}
  }
  const {run,path,blob,commit}=receipt;
  if(!/^CFB_MARKET_MONITOR_[A-Za-z0-9_]+$/.test(run)||path!=="evidence/run_receipts/"+run+"_RUN_STARTED.json"||
      (branch!=="main"&&!run.endsWith("_ISOLATED"))||!commit)throw Error("Invalid receipt");
  const ops="evidence/operational/"+run,base="evidence/run_receipts/"+run;
  const parse=async path=>{const a=await get(path);return a?JSON.parse(a.content):null};
  if(receipt.observation){
    const location=ops+"_START_OBSERVATION.json",existing=await parse(location);
    if(!existing)await save(location,json(receipt.observation));
    else if(canonical(existing)!==canonical(receipt.observation))throw Error("Conflicting restart observation");
  }
  const wait=async(path,delays)=>{
    for(const delay of delays){
      if(delay)await pause(delay*1000);
      const x=await parse(path);if(x)return x;
    }
    return null;
  };
  async function status(sha,refresh=false) {
    const fetch=async p=>JSON.parse((await api("fetch",{url:"https://api.github.com/repos/"+repo+"/actions/"+p})).content);
    const runs=await fetch("runs?head_sha="+sha);
    const matches=runs.workflow_runs.filter(x=>x.head_sha===sha&&x.path===".github/workflows/cfb_monitor_collection.yml"&&x.event==="push");
    if(matches.length>1)throw Error("Ambiguous collection workflow");
    const wf=matches[0];
    if(!wf)return {pending:true,sha};
    const jobs=(await fetch("runs/"+wf.id+"/jobs")).jobs;
    const result={id:wf.id,sha,pending:wf.status!=="completed",jobs:jobs.map(j=>[j.name,j.conclusion||j.status])};
    if(refresh){
      if(!result.pending&&(wf.conclusion!=="success"||wf.head_branch!=="main"||
         !["collect","research-role"].every(name=>jobs.filter(j=>j.name===name&&j.run_id===wf.id&&j.head_sha===sha&&
           j.run_attempt===wf.run_attempt&&j.conclusion==="success").length===1)))
        throw Error("Unverified refresh workflow "+wf.id);
      return {...result,attempt:wf.run_attempt};
    }
    for(const j of jobs.filter(j=>j.conclusion==="failure")){
      const log=(await api("fetch_workflow_job_logs",{repo_full_name:repo,job_id:j.id})).content;
      if(wf.status==="completed"&&wf.conclusion==="failure"&&j.name==="publish-reviewed"&&
         j.head_sha===sha&&j.run_attempt===wf.run_attempt&&
         log.includes("ValueError: CBS offers changed after review; inspect the new artifact before resubmitting")){
        const collect=jobs.filter(v=>v.name==="collect"&&v.conclusion==="success"&&v.run_attempt===wf.run_attempt&&v.head_sha===sha);
        if(collect.length===1)result.reprice={job:collect[0].id,attempt:wf.run_attempt};
      }
      (result.errors??=[]).push(log.split("\n").filter(x=>/Error:|##\[error\]/.test(x)).slice(-3).map(x=>x.slice(0,300)));
    }
    return result;
  }
  let suffix="",retry=null,checkpoint=ops+"_ASSESSMENT.json",partial=null;
  if(["resume","submit","gap","progress"].includes(step)){
    const delivery=await parse(base+"_PUBLICATION.json");
    let target=delivery?.request?.path||base+"_PUBLICATION_REQUEST.json";
    if(delivery&&!target.startsWith(base+"_PUBLICATION_REQUEST"))throw Error("Other request");
    let number=1,pending=await get(target);
    if(delivery&&!pending)throw Error("Missing published request");
    if(pending){
      if(!delivery){
        for(let i=2;;i++){
          const next=base+"_PUBLICATION_REQUEST_"+i+".json",v=await get(next);
          if(!v)break;
          target=next;pending=v;number=i;
        }
      }
      const req=JSON.parse(pending.content);
      if(req.run!==run||req.startup.blob!==blob||req.startup.path!==path)throw Error("Other request");
      const previous={request:{path:target,blob:pending.sha},request_commit:await history(target)};
      const flow=(delivery||await parse(base+"_RUN_CLOSURE.json"))?null:await status(previous.request_commit);
      if(flow?.reprice){
        // Only an explicit price rejection on a finished attempt allows another review.
        const log=(await api("fetch_workflow_job_logs",{repo_full_name:repo,job_id:flow.reprice.job})).content;
        const lines=log.split("\n").filter(l=>/^\S+ CFB_REVIEW_INPUT=\{/.test(l));
        if(lines.length!==1)throw Error("Missing or ambiguous price preflight");
        const fresh=JSON.parse(lines[0].split(" CFB_REVIEW_INPUT=")[1]);
        if(fresh.head!==previous.request_commit||fresh.run!==flow.id||fresh.attempt!==flow.reprice.attempt||
           !fresh.capture||!fresh.capture_blob||fresh.capture_blob===req.capture_blob)throw Error("Unrelated price preflight");
        suffix="_"+(number+1);
        checkpoint=ops+"_ASSESSMENT"+suffix+".json";
        retry={fresh,req,previous};
        const saved=await parse(checkpoint);
        if(saved){
          if(saved.run!==run||saved.startup!==blob||saved.commit!==commit||
             (step==="submit"&&json(saved.review)!==json(review)))throw Error("Conflicting assessment");
          review=saved.review;step="submit";
        }else if(step!=="submit")step="reprice";
      }else{
        review=previous;step="verify";
      }
    }else{
      const closed=await parse(base+"_RUN_CLOSURE.json");
      if(closed){
        if(closed.run!==run||closed.classification!=="RUN_INCOMPLETE")throw Error("Unexpected closure");
        return {state:"RUN_INCOMPLETE",closure:closed};
      }
      const prior=await parse(checkpoint);
      if(prior){
        if(prior.run!==run||prior.startup!==blob||prior.commit!==commit)throw Error("Other assessment");
        partial=prior;
      }
      if(step==="resume")step="prepare";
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
  let x=packet.review_input;
  const rows=x.decision_rows;
  if(packet.run!==run||packet.startup.blob!==blob||packet.startup.path!==path||x.head!==commit||!x.capture_blob||!rows.length||new Set(rows.map(r=>r.game_id)).size!==rows.length)throw Error("Unrelated review packet");
  let worker=await wait(ops+"_WORKER_SOURCE.json",[0]);
  if(worker&&(worker.run!==run||worker.startup.blob!==blob||worker.collection?.capture!==x.capture_blob||worker.collection.head!==commit||worker.collection.run!==x.run||worker.collection.attempt!==x.attempt))throw Error("Worker mismatch");
  if(!worker && packet.weekly_markets) {
    worker={groups:[],gaps:[{error:"Optional personnel source pending or unavailable. Research directly."}],
      fixtures:Object.entries(packet.weekly_markets).map(([game_id,v])=>({game_id,teams:[v.away,v.home]})),
      weekly_markets:packet.weekly_markets,collection:{run:x.run,head:commit,attempt:x.attempt,capture:x.capture_blob,recovered_by:x.source}};
  }
  // A first request cannot use the publisher's reprice route. Request one new
  // collection for this slot only. Never move the original startup or evidence.
  let refreshInput,progressPath=ops+"_PROGRESS.json";
  if(!retry&&!usable(x.source)){
    if(!Number.isFinite(Date.parse(x.source))||Date.parse(x.source)>Date.now())throw Error("Invalid capture clock");
    if((step==="submit"||step==="progress")&&!review?.refreshInput)throw Error("Capture expired; resume for new quotes");
    if(branch!=="main"||!/^CFB_MARKET_MONITOR_\d{8}T\d{6}Z_SLOT$/.test(run))throw Error("Capture expired outside scheduled Monitor");
    const inputPath=ops+"_REVIEW_INPUT.json",markerPath=base+"_MARKET_REFRESH.json",freshPath=ops+"_REFRESH_INPUT.json";
    const original=await get(inputPath);
    if(!original?.sha||canonical(JSON.parse(original.content))!==canonical(packet))throw Error("Original review changed");
    const input={path:inputPath,blob:original.sha};
    const expected={schema:"CFB_MONITOR_REFRESH_V1",run,role,startup:packet.startup,input,expired_capture:x.capture_blob};
    const authority=["index","market","decision","evening","lineage","sheet","prior","screen"];
    const checkTree=async extra=>{
      const tree=JSON.parse((await api("fetch",{url:"https://api.github.com/repos/"+repo+"/git/trees/"+await head()+"?recursive=1"})).content);
      if(tree.truncated)throw Error("Incomplete refresh authority tree");
      const files=new Map(tree.tree.filter(f=>f.type==="blob").map(f=>[f.path,f.sha]));
      for(const ref of [packet.startup,input,...authority.map(k=>packet[k]),...extra])
        if(!ref?.blob||files.get(ref.path)!==ref.blob)throw Error("Changed refresh authority "+ref?.path);
      if([...files.keys()].some(p=>p.startsWith(base+"_")&&/_(PUBLICATION.*|READY|TERMINAL_CANDIDATE|RUN_CLOSURE)\.(json|md)$/.test(p)))
        throw Error("Refresh conflicts with submission or terminal");
    };
    let marker=await get(markerPath);
    if(!marker){
      await checkTree([]);
      await save(markerPath,json(expected));
      marker=await get(markerPath);
    }
    if(!marker?.sha||canonical(JSON.parse(marker.content))!==canonical(expected))throw Error("Conflicting refresh marker");
    const ref={path:markerPath,blob:marker.sha},event=await creation(markerPath);
    let freshFile;
    for(const delay of [0,35,17,15]){
      if(delay)await pause(delay*1000);
      freshFile=await get(freshPath);
      if(freshFile)break;
    }
    const flow=await status(event.sha,true);
    if(flow.pending)return {state:"CHECK_ACTIONS",run,workflow:flow,refresh:ref};
    if(!freshFile)freshFile=await get(freshPath);
    if(!freshFile?.sha)throw Error("Verified refresh input missing");
    const next=JSON.parse(freshFile.content),fresh=next.review_input;
    if(next.run!==run||next.role!==role||canonical(next.refresh)!==canonical(ref)||
       ["startup",...authority].some(k=>canonical(next[k])!==canonical(packet[k]))||
       fresh.head!==event.sha||fresh.run!==flow.id||fresh.attempt!==flow.attempt||
       !fresh.capture_blob||!fresh.capture||fresh.profile!==x.profile||canonical(fresh.decision_rows)!==canonical(rows)||
       !usable(fresh.source)||!(Date.parse(fresh.source)>Date.parse(x.source)+900000)||
       !(Date.parse(fresh.source)>=Date.parse(event.commit.committer.date))||
       rows.some(r=>!next.weekly_markets?.[r.game_id]))throw Error("Unrelated or expired refresh input");
    refreshInput=freshFile.sha;
    const renewed={path:freshPath,blob:refreshInput};
    await checkTree([ref,renewed]);
    if((await get(freshPath,await history(freshPath)))?.sha!==refreshInput)throw Error("Altered refresh input");
    if(partial&&!partial.review.refreshInput){
      // Interrupted writes stay immutable. Never promote an expired assessment.
      suffix="_REFRESH";checkpoint=ops+"_ASSESSMENT_REFRESH.json";
      partial=await parse(checkpoint);
      if(partial&&(partial.run!==run||partial.startup!==blob||partial.commit!==commit))throw Error("Other refreshed assessment");
    }
    progressPath=ops+"_REFRESH_PROGRESS.json";
    x=fresh;
    worker={...worker,weekly_markets:next.weekly_markets,collection:{run:x.run,head:x.head,attempt:x.attempt,
      capture:x.capture_blob,recovered_by:x.source,refresh:ref,input:renewed}};
  }
  if(partial){
    if(step==="submit"&&json(partial.review)!==json(review))throw Error("Conflicting assessment");
    review=partial.review;step="submit";
  }
  if(!retry&&["submit","progress"].includes(step)&&review?.refreshInput!==refreshInput)throw Error("Wrong refreshed observation");
  if(retry){
    const {fresh,req,previous}=retry;
    if(fresh.profile!==x.profile||canonical(fresh.decision_rows)!==canonical(rows)||
       !Number.isFinite(Date.parse(fresh.source))||Date.parse(fresh.source)<Date.parse(x.source)||
       Date.now()<Date.parse(fresh.source)||Date.now()-Date.parse(fresh.source)>900000)
      throw Error("Changed slate or expired price preflight");
    for(const k of ["index","market","decision","evening"]){
      const b=packet[k];
      if(req[k].path!==b.path||req[k].blob!==b.blob||
         (await api("fetch_file",{repository_full_name:repo,path:b.path,ref:branch,start_line:1,end_line:1}))?.sha!==b.blob)
        throw Error("Changed authority "+k);
    }
    if(step==="reprice")return {state:"REPRICE",run,previousRequest:previous.request.blob,
      capture:fresh.capture_blob,observed:fresh.source,quotes:fresh.capture,
      priorCard:await read(req.companion),priorReview:await read(req.review)};
    if(!worker||review?.previousRequest!==previous.request.blob||!review?.reconciliation?.trim()||
       review.capture!==fresh.capture_blob||!review.card?.trim()||!review.reasoning?.trim())
      throw Error("Fresh price reconciliation required");
    if((await read(req.companion)).trim().endsWith(review.card.trim())||
       (await read(req.review)).includes(review.reasoning.trim()))
      throw Error("Reassess prices in both card and reasoning");
    x=fresh;
    // The old calculated screen belongs only to the old capture.
    worker={...worker,weekly_markets:{capture:x.capture,previous_request:previous.request},
      collection:{run:x.run,head:x.head,attempt:x.attempt,capture:x.capture_blob,recovered_by:x.source}};
  }
  if(step==="prepare"){
    if(!worker)return {state:"CHECK_ACTIONS",workflow:await status(commit),input:ops+"_REVIEW_INPUT.json"};
    const [old,evening,model,progress]=await Promise.all([read(packet.prior),read(packet.evening),read(packet.lineage),parse(progressPath)]);
    if(progress&&(progress.run!==run||progress.capture!==x.capture_blob||progress.refreshInput!==refreshInput))throw Error("Stale review notes");
    const models=JSON.parse(model).rows;
    return {state:"REVIEW",receipt,run,progress,refreshInput,capture:x.capture_blob,observed:x.source,profile:x.profile,
      prior:old,evening:evening.slice(0,2200),previousReview:await read(packet.screen),sources:worker.groups.map(g=>[g.url,g.retrieved_utc,g.observations?.slice(0,2)]),gaps:worker.gaps.map(g=>[g.url,g.error]),
      games:rows.map(r=>{const m=models.find(t=>t.game_id===r.game_id),w=worker.weekly_markets[r.game_id];
        return [r.game_id,m.batch,m.away_team,m.home_team,m.kickoff_utc,r.state,r.reconciliation_utc,w.exclusion||w.markets.map(q=>[q.line,q.price,q.point_cushion??q.breakeven,q.model_probability])]}),
      order:"away spread/ML, home spread/ML, over, under. Third number raw cushion or ML break-even. Fourth is model win probability for ML."};
  }
  if(step==="progress"){
    if(!review?.notes?.trim()||review.capture!==x.capture_blob)throw Error("Expected bound review notes");
    return save(progressPath,json({run,capture:x.capture_blob,refreshInput,notes:review.notes}));
  }
  if(!worker)throw Error("Resume prepare before submission");
  if(step!=="submit"||!review||review.capture!==x.capture_blob||!review.summary?.trim()||
     !review.card?.trim()||!review.reasoning?.trim()||!review.sources?.length||
     !review.sources.every(s=>/^https:\/\//.test(s.url)&&s.findings&&Number.isFinite(Date.parse(s.at)))||
     !Array.isArray(review.gaps)||!Array.isArray(review.checked))throw Error("Explicit current review, sources, checked IDs, summary, card and gaps required");
  const models=JSON.parse(await read(packet.lineage)).rows,now=Date.now();
  if(!usable(x.source))throw Error("Capture expired; resume for new quotes");
  if(refreshInput&&(!review.reconciliation?.trim()||!review.sources.some(s=>Date.parse(s.at)>=Date.parse(x.source)&&Date.parse(s.at)<=now)))
    throw Error("Reassess refreshed markets with current evidence");
  const ids=new Set(review.checked);
  for(const r of rows){
    const m=models.find(m=>m.game_id===r.game_id);
    if(!m)throw Error("Unknown fixture");
    const kickoff=Date.parse(m.operational_kickoff_utc);
    if(kickoff>now && (kickoff-now<=72*3600000||Date.parse(m.latest_decision_deadline_utc)<=now+24*3600000)&&!ids.has(r.game_id))throw Error("Missing due review "+r.game_id);
  }
  for(const id of ids)if(!rows.some(r=>r.game_id===id))throw Error("Unknown checked game "+id);
  // Expand numeric comparisons only in new, unbound PASS text. Keep the
  // submitted assessment verbatim for recovery, including on a reprice.
  const comparisons={">":"more than","<":"less than",">=":"at least","<=":"at most"};
  for(const change of review.changes||[]){
    const i=rows.findIndex(r=>r.game_id===change.game_id);
    if(i<0||!ids.has(change.game_id))throw Error("Unreviewed change");
    if(change.state==="PASS"&&rows[i].state==="PASS")throw Error("Preserve prior PASS reason in ledger");
    if(change.state==="PASS"&&rows[i].state==="INCONCLUSIVE"){
      let reason=change.reason;
      if(typeof reason==="string"&&!change.review_ref&&!rows[i].review_ref)
        reason=reason.replace(/(^| )([<>]=?) *(?=[+-]?(?:\d|\.\d))/g,(_,space,op)=>space+comparisons[op]+" ");
      rows[i]={...rows[i],state:"PASS",reason,reconciliation_utc:null};
    }else rows[i]=change;
  }
  // Match cfb_neutral_publication_gate.text before the immutable checkpoint.
  // Never rewrite retained decisions or evidence-linked rationales.
  for(const {game_id,reason} of rows){
    if(typeof reason!=="string"||/^\p{White_Space}*$/u.test(reason)||/[\x00-\x1f|\x60<>]/.test(reason))
      throw Error("Invalid decision reason for "+game_id+": use one nonblank line without controls, pipes, backticks or angle brackets");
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
  const source=await save(ops+"_SOURCE_REVIEW"+suffix+".json",json({run,role,startup:{path,blob,commit},index:packet.index,sheet:packet.sheet,fixtures:worker.fixtures,groups:[...worker.groups,...review.sources],gaps:review.gaps,worker_errors:worker.gaps,collection:worker.collection,screen:worker.weekly_markets}));
  const heading=run+" • "+x.source+" • CBS mixed-book observation "+x.capture_blob+"\n\n";
  const companion=await save(ops+"_BOWL_CARD"+suffix+".md","# Market Monitor • current card\n\n"+heading+review.card+"\n");
  const evidence=await save(ops+"_REVIEW"+suffix+".md","# Market Monitor review\n\n"+heading+(retry||refreshInput?review.reconciliation+"\n\n":"")+review.reasoning+"\n\n"+review.summary+"\n\nChecked "+review.checked.join(", ")+"\n\n"+names.map(k=>review.stages[k]).join("\n\n")+"\n\nSources "+source.path+" "+source.blob+"\nEvening "+packet.evening.path+" "+packet.evening.blob+"\n");
  const {startup,index,market,decision,evening}=packet;
  const request={run,startup,index,market,decision,evening,review:evidence,companion,capture_blob:x.capture_blob,decision_rows:rows,summary:review.summary,
    research_completion:{run,review:evidence,companion,classification:review.gaps.length?"RUN_INCOMPLETE":"RUN_PASS",gaps:review.gaps,stages}};
  if(await parse(base+"_PUBLICATION.json")||await parse(base+"_RUN_CLOSURE.json"))throw Error("Resume existing terminal");
  if(retry){
    const latest=await status(retry.previous.request_commit);
    if(latest.id!==x.run||latest.reprice?.attempt!==x.attempt||Date.now()-Date.parse(x.source)>900000)
      throw Error("Recheck rejected attempt and freshness before submitting");
  }
  if(!usable(x.source))throw Error("Capture expired; resume for new quotes");
  const b=await save(base+"_PUBLICATION_REQUEST"+(retry?suffix:"")+".json",json(request));
  return {state:"VERIFY",request:b,request_commit:b.commit,source,companion,review:evidence};
}
