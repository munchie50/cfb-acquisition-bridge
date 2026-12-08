async function startResearchTask(role, tools, head, mode = "scheduled", now = new Date()) {
  const repository = "munchie50/cfb-acquisition-bridge";
  const tasks = {
    MARKET_MONITOR: "6ae766e788d881919726d0eeb44450dd",
    EVENING_AVAILABILITY: "6ae76df60e0c819182e2cfab1b83846a",
    WEEKLY_QA: "6ae76c7a6d38819190b5cae3bdd6cc53"
  };
  if (!tasks[role] || !["scheduled", "manual"].includes(mode) || !/^[0-9a-f]{40}$/.test(head))
    throw Error("Invalid research task startup");
  function value(response) {
    if (response.isError) throw Error(JSON.stringify(response.content).slice(0, 500));
    const data = response.structuredContent;
    return data.structuredContent ?? data;
  }
  let active = null;
  let attribution = "";
  if (mode === "scheduled") {
    try {
      const response = value(await tools.mcp__codex_apps__automations_peek({jawbone_id:tasks[role],include_recent_runs:true}));
      const history = response.automations.find(row => row.id === tasks[role]).run_details;
      const running = history.run_history.runs.filter(row => row.recorded_status === "in_progress");
      active = history.last_run?.recorded_status === "in_progress" ? history.last_run : running.length === 1 ? running[0] : null;
    } catch (error) { attribution = String(error); }
  }
  const clock = active?.started_at ?? now.toISOString();
  const stamp = new Date(clock).toISOString().replace(/[-:]/g,"").replace(/\.\d+Z$/, "Z");
  const run = "CFB_"+role+"_"+stamp+"_"+(mode === "manual" ? "MANUAL" : active?.id.replace(/-/g,"") ?? "NO_SCHED_ID");
  const path = "evidence/run_receipts/"+run+"_RUN_STARTED.json";
  const record = {schema:"CFB_ROLE_HANDOFF_V1",trigger:mode,run,role,task_id:tasks[role],id:active?.id ?? null,
                  scheduled_for:active?.scheduled_for ?? null,started_at:clock,pinned_main:head};
  const content = JSON.stringify(record,null,2)+"\n";
  let commit;
  try {
    commit = value(await tools.mcp__codex_apps__github_create_file({repository_full_name:repository,branch:"main",path,content,message:"Start "+mode+" "+run})).commit_sha;
  } catch (error) {
    if (!/conflict|already exists|409|422/i.test(String(error))) throw error;
    const history = value(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repository+"/commits?sha=main&path="+path+"&per_page=2"}));
    const changes = JSON.parse(history.content);
    if (changes.length !== 1) throw Error("Ambiguous startup history for "+path);
    commit = changes[0].sha;
  }
  const saved = value(await tools.mcp__codex_apps__github_fetch_file({repository_full_name:repository,path,ref:commit}));
  const prior = JSON.parse(saved.content);
  if (saved.content !== content && !(active && prior.id === active.id && prior.role === role && prior.run === run && prior.scheduled_for === active.scheduled_for && prior.trigger === mode))
    throw Error("Startup readback mismatch for "+path);
  return {run,role,commit,path,blob:saved.sha,authority:prior.pinned_main,attribution,
          next:"Open native research in a fresh tool call. Retrieve the collection by this startup commit in a separate call."};
}
