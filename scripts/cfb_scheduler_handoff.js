// Called in the scheduled task's authenticated connector runtime. Does not require a shell.
async function startCFB(role, tools, now = new Date()) {
  const repo = "munchie50/cfb-acquisition-bridge";
  const ids = {
    HEALTH: "6ae76df2ece4819197f91fb10076dea7",
    MARKET_MONITOR: "6ae766e788d881919726d0eeb44450dd",
    EVENING_AVAILABILITY: "6ae76df60e0c819182e2cfab1b83846a",
    WEEKLY_QA: "6ae76c7a6d38819190b5cae3bdd6cc53"
  };
  const value = r => {
    if (r.isError) throw Error(JSON.stringify(r.content).slice(0, 450));
    const d = r.structuredContent ?? r.content;
    return d.structuredContent ?? d;
  };
  const main = value(await tools.mcp__codex_apps__github_fetch_commit({repo_full_name:repo,commit_sha:"main"})).commit.sha;
  const file = async (path, ref = main) => value(await tools.mcp__codex_apps__github_fetch_file({repository_full_name:repo,path,ref}));
  async function create(args) {
    for(let attempt=0;attempt<3;attempt++) {
      try { return value(await tools.mcp__codex_apps__github_create_file(args)); }
      catch(error) {
        if(attempt===2 || !/409|conflict|does not match|422|already exists/i.test(String(error))) throw error;
        try {
          const present=await file(args.path,"main");
          if(present.content===args.content) {
            const history=value(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/commits?sha=main&path="+args.path+"&per_page=2"}));
            const commits=JSON.parse(history.content);
            if(commits.length===1) return {commit_sha:commits[0].sha};
          }
          throw Error("immutable path already exists: "+args.path);
        } catch(check) { if(!/404|not found/i.test(String(check))) throw check; }
      }
    }
  }
  async function monitorCollection(commit) {
    const root = "https://api.github.com/repos/"+repo+"/";
    const get = async route => JSON.parse(value(await tools.mcp__codex_apps__github_fetch({url:root+route})).content);
    for (let attempt=0; attempt<18; attempt++) {
      const listing = await get("actions/runs?head_sha="+commit+"&per_page=40");
      const matches = listing.workflow_runs.filter(job=>job.head_sha===commit && job.event==="push" &&
        job.head_branch==="main" && job.path===".github/workflows/cfb_monitor_collection.yml");
      if(matches.length>1) throw Error("Ambiguous receipt-triggered collection");
      const job = matches[0];
      if(job) {
        const jobs = await get("actions/runs/"+job.id+"/jobs");
        const collect = jobs.jobs.find(row=>row.name==="collect" && row.status==="completed");
        if(collect) {
          if(collect.conclusion!=="success") throw Error("Collection "+job.id+" ended "+collect.conclusion);
          const log = value(await tools.mcp__codex_apps__github_fetch_workflow_job_logs({repo_full_name:repo,job_id:collect.id})).content;
          const marker = log.split("\n").find(line=>/^\S+ CFB_REVIEW_INPUT=\{/.test(line));
          if(!marker) throw Error("No verified input in collector "+job.id);
          const input = JSON.parse(marker.slice(marker.indexOf("CFB_REVIEW_INPUT=")+17));
          if(input.head!==commit || input.run!==job.id || input.attempt!==job.run_attempt)
            throw Error("Collection input provenance mismatch");
          return input;
        }
      }
      if(attempt<17) await new Promise(resolve=>setTimeout(resolve,4000));
    }
    return {pending:true,commit,operation:"Resume receipt-triggered collection by exact head; defer READY until dependency resolves."};
  }
  const roles = role === "HEALTH" ? Object.keys(ids) : [role];
  const gaps = [], observations = {};
  await Promise.all(roles.map(async k => {
    try {
      const response = value(await tools.mcp__codex_apps__automations_peek({jawbone_id:ids[k],include_recent_runs:true}));
      observations[k] = response.automations.find(a => a.id === ids[k]).run_details;
    } catch (e) { gaps.push(k + " scheduler lookup: " + String(e)); }
  }));
  const own = observations[role]?.last_run;
  const running = (observations[role]?.run_history?.runs ?? []).filter(row=>row.recorded_status==="in_progress");
  const active = own?.recorded_status === "in_progress" ? own : running.length===1 ? running[0] : null;
  if (!active) gaps.push("Current scheduler invocation ID unverified");
  const clock = active?.started_at ?? now.toISOString();
  const slug = clock.replace(/[-:]/g,"").replace(/\.\d+Z$/,"Z");
  if (!/^[0-9]{8}T[0-9]{6}Z$/.test(slug)) throw Error("unexpected invocation clock: " + clock);
  const run = "CFB_" + role + "_" + slug + "_" + (active?.id ?? "NO_SCHED_ID").replace(/-/g,"");
  const path = "evidence/run_receipts/" + run + "_RUN_STARTED.json";
  const packet = {schema:role === "HEALTH" ? "CFB_HEALTH_HANDOFF_V1" : "CFB_ROLE_HANDOFF_V1",
                  trigger:"scheduled",run,role,task_id:ids[role],id:active?.id ?? null,
                  scheduled_for:active?.scheduled_for ?? null,started_at:clock,pinned_main:main};
  if (role === "HEALTH") {
    packet.health_scheduler = {id:packet.id,scheduled_for:packet.scheduled_for,task_id:ids.HEALTH};
    packet.monitor_slots = [];
    packet.completed_producers = [];
    for (const k of roles.filter(k => k !== "HEALTH")) {
      const d = observations[k], latest = d?.latest_result;
      for (const row of (d?.run_history?.runs ?? []).slice(0,6)) {
        const result = latest?.run_id === row.id ? latest.content_text : "";
        const paths = [...new Set(result.match(/evidence\/run_receipts\/CFB_[A-Za-z0-9_]+\.(?:md|json)/g) ?? [])];
        const stamp = row.started_at.replace(/[-:]/g,"").replace(/\.\d+Z$/,"Z");
        const rid = "CFB_"+k+"_"+stamp+"_"+row.id.replace(/-/g,"");
        const start = "evidence/run_receipts/"+rid+"_RUN_STARTED.json";
        if (k === "MARKET_MONITOR") {
          const slot = {task_id:ids[k],id:row.id,scheduled_for:row.scheduled_for,recorded_status:row.recorded_status,
                        receipt_paths:[...new Set([...paths.filter(p=>!p.includes("MANUAL")),start])],
                        result_text:result.slice(0,3500)};
          try {
            const closure = await file("evidence/run_receipts/"+rid+"_RUN_CLOSURE.json");
            const end = JSON.parse(closure.content);
            if (end.run === rid && end.classification === "RUN_PASS" && end.outputs?.sheet) {
              const st = await file(start);
              slot.verified_delivery = {startup:{path:start,blob:st.sha},sheet:end.outputs.sheet,
                candidate:end.terminal_candidate,closure:{path:"evidence/run_receipts/"+rid+"_RUN_CLOSURE.json",blob:closure.sha}};
            }
          } catch (e) { slot.delivery_lookup = String(e).slice(0,350); }
          packet.monitor_slots.push(slot);
        }
        if (row.completed_at && ["completed","failed","no_update"].includes(row.recorded_status)) {
          try {
            const original = JSON.parse((await file(start)).content);
            if (original.id === row.id && original.schema === "CFB_ROLE_HANDOFF_V1")
              packet.completed_producers.push({...row,run:rid,role:k,task_id:ids[k],latest_result_run_id:result?latest.run_id:null});
          } catch (e) { /* Earlier receipts use the original reconciliation route. */ }
        }
      }
    }
    try {
      const control = JSON.parse((await file("evidence/scheduler_qa/health_followup.json")).content);
      packet.seasonal_handoffs = control.seasonal_handoffs;
      packet.scheduled_reviews = control.scheduled_reviews;
      gaps.push(...control.open_items);
    } catch (e) { gaps.push("Health follow-up control unreadable: "+String(e)); }
    packet.open_items = gaps;
  }
  const content = JSON.stringify(packet,null,2)+"\n";
  const args = {repository_full_name:repo,path,content,branch:"main",message:"Start scheduled "+role+" "+run};
  let ref;
  try { ref = (await create(args)).commit_sha; }
  catch (e) {
    const prior = await file(path,"main");
    const old = JSON.parse(prior.content);
    if (!active || old.id !== active.id || old.role !== role || old.scheduled_for !== active.scheduled_for) throw e;
    ref = "main";

    if(role==="HEALTH") return {run,path,blob:prior.sha,already_started:true};
    try {
      const priorReview = await file("evidence/operational/"+run+"_SOURCE_REVIEW.json","main");
      if(JSON.parse(priorReview.content).startup.blob===prior.sha)
        return {run,path,blob:prior.sha,already_started:true,review:priorReview.sha};
    } catch(e) { /* resume after startup if research was interrupted */ }
    const history=value(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/commits?sha=main&path="+path+"&per_page=2"}));
    const commits=JSON.parse(history.content);
    if(commits.length!==1) throw Error("Cannot bind unique startup write commit");
    ref=commits[0].sha;

  }
  const saved = await file(path,ref);
  const original=JSON.parse(saved.content);
  if(saved.content!==content && (!active || original.id!==active.id || original.run!==run || original.role!==role))
    throw Error("startup readback mismatch: "+path);
  if (role !== "HEALTH") {
    const review = {run,role,startup:{path,blob:saved.sha,commit:ref},authority_commit:main,
                    fetched_at:now.toISOString(),groups:[],gaps:[]};
    try {
      const root = value(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/git/trees/"+main+"?recursive=1"}));
      const tree = JSON.parse(root.content);
      if (tree.truncated) throw Error("Incomplete authority tree");
      const indices = tree.tree.map(e=>({...e,version:e.path.match(/^evidence\/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v(\d+)_(\d+)\.md$/)}))
        .filter(e=>e.version).sort((a,b)=>Number(b.version[1])-Number(a.version[1])||Number(b.version[2])-Number(a.version[2]));
      const idx = await file(indices[0].path);
      if (idx.sha !== indices[0].sha || !idx.content.includes("Status: CURRENT RECOVERY DOORWAY")) throw Error("Unverified Recovery Index");
      const blocks = [...idx.content.matchAll(/^```cfb-frontier-json\s*\n(.*?)^```/gms)];
      const frontier = JSON.parse(blocks.at(-1)[1]);
      const selected = frontier.pointers.find(p=>p.purpose.startsWith("CURRENT_HOT_SHEET:"));
      if (!selected) throw Error("No selected Hot Sheet");
      const sheet = await file(selected.path);
      if (sheet.sha !== selected.blob) throw Error("Selected Hot Sheet changed");
      const profile = selected.path.match(/CFB_(WEEK\d+)_HOT_SHEET/)[1];
      const pointer = frontier.pointers.find(p=>p.purpose.split(":")[0]==="ACTIVE_"+profile+"_LINEAGE");
      const lineage = await file(pointer.path);
      if (lineage.sha !== pointer.blob) throw Error("Lineage identity changed");
      review.index = {path:indices[0].path,blob:idx.sha};
      review.sheet = selected;
      review.lineage = pointer;
      review.fixtures = JSON.parse(lineage.content).rows.map(g=>({id:g.game_id,away:g.away_team,home:g.home_team,
        status:g.status,deadline:g.latest_decision_deadline_utc,kickoff:g.operational_kickoff_utc}));
      const cohorts = role==="WEEKLY_QA" ? review.fixtures.filter(g=>g.kickoff && new Date(g.kickoff)<=now) : review.fixtures;
      const groups = cohorts.map(g=>({id:g.id,query:[g.away,g.home,g.kickoff?.slice(0,10),"college football",
        role==="WEEKLY_QA"?"official final score scoreboard CBS NCAA":role==="EVENING_AVAILABILITY"?
        "quarterback availability injuries opt outs weather team reports":"spread moneyline total price sportsbook quarterback injuries"].join(" ")}));
      if(role==="WEEKLY_QA") {
        const currentReview=frontier.pointers.find(p=>p.purpose.startsWith("CURRENT_WEEKLY_REVIEW:"));
        if(!currentReview || (await file(currentReview.path)).sha!==currentReview.blob)
          throw Error("Accepted weekly outcome review unverified");
        review.accepted_weekly_review=currentReview;
        review.eligible_on_selected_slate=cohorts.map(g=>g.id);
      }
      const control = JSON.parse((await file("evidence/scheduler_qa/health_followup.json")).content);
      for (const item of control.scheduled_reviews) {
        if (role!=="WEEKLY_QA" && item.search_query && item.research_until_utc && new Date(item.research_until_utc)>=now) {
          groups.push({id:item.scope,query:item.search_query});
        }
      }
      // Keep exact fixture identities in every batch and retain failed lookups separately.
      for (let offset=0;offset<groups.length;offset+=6) {
        const batch=groups.slice(offset,offset+6);
        try {
          const errors = [];
          let links = [], provider;
          for (const route of ["web", "firecrawl"]) {
            try {
              if (route === "web") {
                const webName = (typeof ALL_TOOLS === "undefined" ? [] : ALL_TOOLS).find(t=>t.name.endsWith("search_service_web_run"))?.name ?? "mcp__codex_apps__search_service_web_run";
                const response = await tools[webName]({
                  system2_search_query: batch.map(g => ({q:g.query})), n_tokens:4000
                });
                if (response.isError) throw Error(JSON.stringify(response.content).slice(0,400));
                const sources = (response.content ?? []).filter(x => x.type === "text").map(x => x.text).join("\n");
                links = [...new Set(sources.match(/https?:\/\/[^\s)<>"]+/g) ?? [])];
              } else {
                for (const group of batch) {
                  const searchName = (typeof ALL_TOOLS === "undefined" ? [] : ALL_TOOLS).find(t=>t.name.endsWith("firecrawl_firecrawl_search"))?.name ?? "mcp__codex_apps__firecrawl_firecrawl_search";
                  const response = await tools[searchName]({
                    query:group.query, objective:"Find dated public football evidence for this scheduled review", limit:4
                  });
                  const data = value(response);
                  const urls = (data.data?.web ?? []).map(hit=>hit.url).filter(url=>/^https?:\/\//.test(url));
                  if (!urls.length) throw Error("No source URLs for "+group.id);
                  links.push(...urls);
                }
              }
              if (!links.length) throw Error("No attributable sources");
              provider = route;
              break;
            } catch (error) {
              errors.push(route+": "+String(error));
              links = [];
            }
          }
          if (!provider) throw Error(errors.join(" | "));
          review.groups.push({queries:batch,observed_at:new Date().toISOString(),provider,
                              source_urls:[...new Set(links)],prior_errors:errors});
        } catch(e) { review.gaps.push({queries:batch,error:String(e)}); }
      }
    } catch(e) { review.gaps.push({operation:"authority and first research",error:String(e)}); }
    review.scope="Source discovery. Verify original source clocks, matched prices or official results before making a decision.";
    const reviewPath="evidence/operational/"+run+"_SOURCE_REVIEW.json";
    const body=JSON.stringify(review,null,2)+"\n";
    const w=await create({repository_full_name:repo,path:reviewPath,content:body,branch:"main",message:"Retain "+role+" first research for "+run});
    const checked=await file(reviewPath,w.commit_sha);
    if(checked.content!==body) throw Error("First research readback mismatch");
    const result = {run,path,commit:ref,blob:saved.sha,review:{path:reviewPath,blob:checked.sha},gaps:review.gaps};
    if(role==="MARKET_MONITOR") {
      result.publication_contract="evidence/scheduler_qa/CFB_SCHEDULED_HANDOFF.md";
      try { result.collection = await monitorCollection(ref); }
      catch(error) { result.collection = {commit:ref,error:String(error)}; }
    }
    return result;
  }
  return {run,path,commit:ref,blob:saved.sha,gaps};
}
