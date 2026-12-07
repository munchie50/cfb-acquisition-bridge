"""Branch-only decision delivery rehearsal. Reads the real opening and immutable QA review."""
import json, subprocess, sys, tempfile
from datetime import timedelta
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import cfb_neutral_publication_gate as gate
import cfb_week15_publication as compiler
from cfb_hot_sheet_current_decision_binding_gate import publication
from cfb_recovery_navigation_reader import read
from cfb_saved_publication_audit import audit

BASE='d85e6ceab39f6e4fc3b7bc4eac7a5f05c75a8b98'
REVIEW='31de9cd545f130718c0474d774c19e3f43970fb2'
ROOT=Path('evidence/operational')
def base(path):
    return subprocess.check_output(['git','show',f'{BASE}:{path}']).decode()
def run():
    proof=Path('evidence/scheduler_qa/week15_delivery_rehearsal')
    refpath=ROOT/'recommendation_reviews/TEST_ONLY_WEEK15_DELIVERY_R2.json'
    review=json.loads(refpath.read_text())
    line=base('evidence/audits/CFB_WEEK15_APPROVED_PROSPECTIVE_BINDINGS_20261207.json')
    paths=[ROOT/n for n in ('CFB_MARKET_MONITOR_STATE.md','CFB_DECISION_WAIT_LEDGER.md','CFB_EXECUTION_LEDGER.md','CFB_POSTGAME_FIRST_FROZEN_SCORECARD.md')]
    m,d,e,s=map(base,paths)
    ix=base('evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_317.md')
    cap=ROOT/'CFB_WEEK15_CBS_FBS_TABLES_20261207T205101Z_MANUAL.md'
    src={'path':str(cap),'blob':gate.blob(cap.read_text()),'recovered_by':'2026-12-07T20:51:01.572690+00:00'}
    when=gate.clock(subprocess.check_output(['git','show','-s','--format=%cI',REVIEW],text=True).strip())+timedelta(seconds=1)
    at=when.isoformat();cycle=when.strftime('CFB_MARKET_MONITOR_%Y%m%dT%H%M%SZ')
    proof.mkdir(exist_ok=True,parents=True)
    for state in ('PASS','CONDITIONAL'):
        row=compiler.opening_rows(line)[0]
        row.update(state=state,reason='TEST ONLY: pace downside erases the offered edge.',reconciliation_utc=None)
        if state=='CONDITIONAL':
            row.update({k:review[k] for k in ('acceptable_number','reconciliation_utc','planning_cutoff_utc','execution_window')})
            row.update(reason=review['rationale'],cutoff_authority='REVIEW_EVIDENCED',review_ref={'path':str(refpath),'blob':gate.blob(refpath.read_text()),'commit':REVIEW})
        mm,dd=compiler.compile(m,d,src,line,cycle,at,[row])
        args=(mm,dd,e,s,line)
        sheet=gate.render(*args,at,'WEEK15');audit(sheet,*args,at,'WEEK15')
        if state=='CONDITIONAL':
            assert 'DISPLAY WITHIN LIMITS' in sheet
            # Replay independent hypothetical offers against the same immutable review.
            for label, altered in [('line','o37.5 -116'),('price','o36.5 -117')]:
                original=cap.read_text()
                test_capture=original.replace('o36.5 -116',altered)
                assert original != test_capture
                with tempfile.NamedTemporaryFile(dir=ROOT, prefix='TEST_ONLY_',suffix='.md',mode='w') as test_file:
                    test_file.write(test_capture);test_file.flush()
                    test_src=dict(src,path=str(Path(test_file.name).relative_to(Path.cwd())),blob=gate.blob(test_capture))
                    alt_m,alt_d=compiler.compile(m,d,test_src,line,cycle,at,[row])
                    adverse=gate.render(alt_m,alt_d,e,s,line,at,'WEEK15')
                    assert 'NO PLAY AT DISPLAYED OFFER' in adverse and 'DISPLAY WITHIN LIMITS' not in adverse
                    (proof/('outside_'+label+'.md')).write_text(adverse)
            expired=gate.render(*args,review['planning_cutoff_utc'],'WEEK15')
            assert 'HISTORICAL CONDITIONAL — WINDOW CLOSED' in expired and 'DISPLAY WITHIN LIMITS' not in expired
            (proof/'expired.md').write_text(expired)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);sheetpath='evidence/operational/CFB_WEEK15_HOT_SHEET_2026-12-07_1500CT.md'
            hand='evidence/operational/CFB_WEEK15_TEST_HANDOFF.md'
            files={sheetpath:sheet,str(paths[1]):dd,hand:f'TEST ONLY {state}\n{sheetpath}\n{gate.blob(sheet)}\n{row["reason"]}\n'}
            for name,value in files.items():
                p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value)
            frontier=read(ix,at)['frontier'];frontier['as_of_utc']=at
            for ptr in frontier['pointers']:
                if ptr['purpose'].startswith('CURRENT_HOT_SHEET:'):ptr['path']=sheetpath
                if ptr['purpose'].startswith('ACTIVE_WEEK15_MONITOR_HANDOFF:'):ptr['path']=hand
                if ptr['path'] in files:ptr['blob']=gate.blob(files[ptr['path']])
                if ptr['path']==str(paths[0]):ptr['blob']=gate.blob(mm)
            selector=ix+'\n```cfb-frontier-json\n'+json.dumps(frontier)+'\n```\n'
            (root/'index.md').write_text(selector)
            load=lambda name:(root/name).read_text()
            sel=publication(load('index.md'),load(str(paths[1])),load,at)
            ptr=next(p for p in read(load('index.md'),at)['frontier']['pointers'] if p['purpose'].startswith('ACTIVE_WEEK15_MONITOR_HANDOFF:'))
            assert gate.blob(load(ptr['path']))==ptr['blob'] and sel['sheet_blob'] in load(ptr['path']) and f'| {state} |' in load(sel['sheet_path'])
            (proof/(state+'.md')).write_text(load(sel['sheet_path']))
            (proof/(state+'_handoff.md')).write_text(load(ptr['path']))
            (proof/(state+'_selector.json')).write_text(json.dumps({'selected':sel,'handoff':ptr,'review':row.get('review_ref')},indent=2)+'\n')
            print(state,sel['sheet_blob'])
if __name__=='__main__':run()
