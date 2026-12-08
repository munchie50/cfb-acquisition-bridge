async function closeResearchGap(tools, receipt, review, gaps, outputs = {}) {
  const repo = "munchie50/cfb-acquisition-bridge";
  const {role,run,path,blob} = receipt;
  const base = "evidence/run_receipts/"+run;
  if (!["MARKET_MONITOR","EVENING_AVAILABILITY","WEEKLY_QA"].includes(role) ||
      !run.startsWith("CFB_"+role+"_") || !/^[A-Za-z0-9_]+$/.test(run) ||
      path !== base+"_RUN_STARTED.json" || !gaps.length || !gaps.every(s=>typeof s === "string" && s.trim()) ||
      !review.path.startsWith("evidence/operational/"+run+"_"))
    throw Error("Expected the producing run, its verified review and concrete research errors");
  function value(response) {
    if (response.isError) throw Error(JSON.stringify(response.content).slice(0,500));
    return response.structuredContent;
  }
  const head = value(await tools.mcp__codex_apps__github_fetch_commit({repo_full_name:repo,commit_sha:"main"})).commit.sha;
  const data = value(await tools.mcp__codex_apps__github_fetch({url:"https://api.github.com/repos/"+repo+"/git/trees/"+head+"?recursive=1"}));
  const tree = JSON.parse(data.content);
  if (tree.truncated) throw Error("Incomplete authority tree");
  const bindings = {...outputs,review};
  for (const item of [{path,blob},...Object.values(bindings)]) {
    if (!tree.tree.some(row=>row.type==="blob" && row.path===item.path && row.sha===item.blob))
      throw Error("Stale evidence: "+item.path);
  }
  if (tree.tree.some(row=>row.path.startsWith(base+"_PUBLICATION_REQUEST") || row.path===base+"_PUBLICATION.json"))
    throw Error("Resume existing publication request and verifier");
  async function save(suffix,record) {
    const target = base+suffix, content = JSON.stringify(record,null,2)+"\n";
    let ref = head;
    if (!tree.tree.some(row=>row.path===target)) {
      const result = await tools.mcp__codex_apps__github_create_file({repository_full_name:repo,branch:"main",path:target,content,message:"Record exhausted research for "+run});
      if (!result.isError) ref = value(result).commit_sha;
      else if (/409|422|already exists|conflict/i.test(JSON.stringify(result.content))) ref = "main";
      else value(result);
    }
    const readback = value(await tools.mcp__codex_apps__github_fetch_file({repository_full_name:repo,path:target,ref}));
    if (readback.content !== content) throw Error("Conflicting terminal record: "+target);
    return {path:target,blob:readback.sha};
  }
  const candidate = {run,role,startup:{path,blob},classification:"RUN_INCOMPLETE",outputs:bindings,gaps};
  const terminal_candidate = await save("_TERMINAL_CANDIDATE.json",candidate);
  return save("_READY.json",{...candidate,terminal_candidate});
}
