"""Retry only unrelated competing commits, preserving every canonical read dependency."""
import subprocess


def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()


def push_review(branch, watched):
    for attempt in range(4):
        sent=subprocess.run(["git","push","origin","HEAD:refs/heads/"+branch],capture_output=True,text=True)
        if sent.returncode==0:
            return
        if "non-fast-forward" not in sent.stderr and "fetch first" not in sent.stderr and "cannot lock ref" not in sent.stderr:
            raise RuntimeError(sent.stderr)
        if attempt==3:
            raise RuntimeError("Concurrent changes exhausted bounded push retries: "+sent.stderr)
        base=git("rev-parse","HEAD^")
        git("fetch","origin",branch)
        latest=git("rev-parse","FETCH_HEAD")
        if subprocess.run(["git","merge-base","--is-ancestor",base,latest]).returncode:
            raise ValueError("Branch ancestry changed")
        changed=set(git("diff","--name-only",base,latest).splitlines())
        own=set(git("diff","--name-only",base,"HEAD").splitlines())
        if own.intersection(changed) or set(watched).intersection(changed) or any(
                p.startswith("evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_") for p in changed):
            raise ValueError("Reviewed authority or transaction changed; fresh review required")
        git("rebase","--onto",latest,base,"HEAD")
