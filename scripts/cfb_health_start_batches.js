async function prepareHealth(stage, tools, state, start) {
  const repo = "munchie50/cfb-acquisition-bridge";
  const roles = {HEALTH:"6ae76df2ece4819197f91fb10076dea7", MARKET_MONITOR:"6ae766e788d881919726d0eeb44450dd", EVENING_AVAILABILITY:"6ae76df60e0c819182e2cfab1b83846a", WEEKLY_QA:"6ae76c7a6d38819190b5cae3bdd6cc53"};
  function value(r) {
    if(r.isError) throw Error(JSON.stringify(r.content));
    return r.structuredContent.structuredContent ?? r.structuredContent;
  }
  const ok = data => ({structuredContent:data});
  if(stage === "observe") {
    const head=value(await tools.mcp__codex_apps__github_fetch_commit({repo_full_name:repo,commit_sha:"main"})).commit.sha;
    const tree=JSON.parse(value(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/git/trees/"+head+"?recursive=1"})).content);
    if(tree.truncated) throw Error("Incomplete Health receipt tree");
    const snapshots={}, paths=new Set(["evidence/scheduler_qa/health_followup.json"]);
    for(const [role,id] of Object.entries(roles)) {
      const response=await tools.mcp__codex_apps__automations_peek({jawbone_id:id,include_recent_runs:true});
      snapshots[id]=response.isError ? {isError:true,content:response.content} : ok(value(response));
      if(response.isError || role==="HEALTH") continue;
      const d=value(response).automations.find(a=>a.id===id)?.run_details;
      for(const row of (d?.run_history?.runs ?? []).slice(0,6)) {
        const slug=row.started_at.replace(/[-:]/g,"").replace(/\.\d+Z$/,"Z");
        const base="evidence/run_receipts/CFB_"+role+"_"+slug+"_"+row.id.replace(/-/g,"");
        paths.add(base+"_RUN_STARTED.json");
        if(role==="MARKET_MONITOR") paths.add(base+"_RUN_CLOSURE.json");
      }
    }
    const wanted=Object.fromEntries(tree.tree.filter(x=>paths.has(x.path)&&x.type==="blob").map(x=>[x.path,x.sha]));
    return {head,observed:new Date().toISOString(),snapshots,wanted,paths:[...paths],files:{},pending:Object.keys(wanted)};
  }
  if(stage==="read") {
    for(const path of state.pending.slice(0,4)) {
      const file=value(await tools.mcp__codex_apps__github_fetch_file({repository_full_name:repo,path,ref:state.head}));
      if(file.sha!==state.wanted[path]) throw Error("Health snapshot changed at "+path);
      state.files[path]=file;
      state.pending.shift();
    }
    return state;
  }
  if(stage!=="start" || state.pending.length || typeof start!=="function") throw Error("Incomplete Health snapshot");
  const cached = {
    mcp__codex_apps__github_fetch_commit:async()=>ok({commit:{sha:state.head}}),
    mcp__codex_apps__automations_peek:async args=>state.snapshots[args.jawbone_id],
    mcp__codex_apps__github_fetch_file:async args=>{
      if(args.ref!==state.head || !state.paths.includes(args.path)) return tools.mcp__codex_apps__github_fetch_file(args);
      if(state.files[args.path]) return ok(state.files[args.path]);
      return {isError:true,content:[{type:"text",text:"404: no such path in verified tree at "+state.head}]};
    },
    mcp__codex_apps__github_fetch:args=>tools.mcp__codex_apps__github_fetch(args),
    mcp__codex_apps__github_create_file:args=>tools.mcp__codex_apps__github_create_file(args)
  };
  return start("HEALTH",cached,new Date(state.observed));
}
