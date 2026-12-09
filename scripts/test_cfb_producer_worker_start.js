const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const start = eval("("+fs.readFileSync(path.join(__dirname,"cfb_producer_worker_start.js"),"utf8")+")");
(async()=>{
  const files=new Map();
  let writes=0;
  const io={
    mcp__codex_apps__automations_peek:async()=>{throw Error("scheduler metadata unavailable")},
    mcp__codex_apps__github_create_file:async({path,content})=>{
      if(files.has(path)) throw Error("already exists");
      files.set(path,content);
      writes++;
      return {structuredContent:{commit_sha:"a".repeat(40)}};
    },
    mcp__codex_apps__github_fetch:async()=>({structuredContent:{content:JSON.stringify([{sha:"a".repeat(40)}])}}),
    mcp__codex_apps__github_fetch_file:async({path})=>({structuredContent:{content:files.get(path),sha:"b".repeat(40)}})
  };
  const first=await start("MARKET_MONITOR",io,"c".repeat(40),new Date("2026-12-09T13:00:33Z"));
  const retry=await start("MARKET_MONITOR",io,"d".repeat(40),new Date("2026-12-09T13:01:58Z"));
  assert.deepEqual(first,retry);
  assert.equal(writes,1);
  assert.equal(JSON.parse(files.get(first.path)).id,null);
  assert.equal(JSON.parse(files.get(first.path)).scheduled_for,null);
  console.log("Missing scheduler ID and delayed retry reused one exact startup");
})().catch(e=>{console.error(e);process.exitCode=1});
