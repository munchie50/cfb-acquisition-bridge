"""Run with Python 3.9+ from any directory. Default checks this evidence package.
Optional --source PATH checks every pinned main body in a separate clean checkout.
No network, repository writes or project imports.
"""
import argparse, csv, hashlib, re, zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
def check(v,context):
    if not v: raise SystemExit('Verification failed for '+str(context))
def rows(name):
    with (root/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def blob(b):
    return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def unique(records,key,n):
    check(len(records)==n==len({r[key] for r in records}),key)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path)
    args=parser.parse_args()
    manifest=rows('audit_manifest.tsv')
    check(len(manifest)>0,'empty audit manifest')
    names={r['name'] for r in manifest}|{'README.md','audit_manifest.tsv'}
    check(len(names)==len(manifest)+2,'manifest uniqueness')
    refs=0
    for row in manifest:
        p=root/row['name']
        check(p.parent==root and p.is_file() and not p.is_symlink(),p)
        b=p.read_bytes()
        check(len(b)==int(row['bytes']) and blob(b)==row['git_blob'] and hashlib.sha256(b).hexdigest()==row['sha256'],p)
        if p.suffix=='.zip':
            with zipfile.ZipFile(p) as z:check(z.testzip() is None,p)
    for name in names:
        if name.endswith('.md'):
            for target in re.findall(r'\]\(([^)]+)\)',(root/name).read_text(encoding='utf8')):
                if '://' not in target:
                    check(target.split('#')[0] in names,(name,target))
                    refs+=1
    current=rows('current_tree.tsv')
    review=rows('review.tsv')
    unique(current,'path',5194)
    unique(review,'id',5194)
    check(sum(r['v1_400']=='Y' for r in current)==618,'selection')
    for i,(x,y) in enumerate(zip(current,review),1):
        check(x['id']==y['id']==str(i) and x['path']==y['path'] and x['v1_400']==y['v1_400'],i)
    q=rows('reference_queue.tsv')
    contexts=rows('context.tsv')
    check(len(q)==len(contexts)==6656,'reference populations')
    for i,(x,y) in enumerate(zip(q,contexts),1):
        check(int(y['queue_row'])==i and x['source']==y['source'] and int(y['first_matching_line'])>0,i)
    ar=rows('artifacts.tsv')+rows('afternoon_archives.tsv')
    members=rows('artifact_members.tsv')+rows('afternoon_members.tsv')
    unique(ar,'id',167)
    check(len(members)==838 and len(set(r['artifact'] for r in members))==163,'members')
    check({x['id'] for x in ar}-{x['artifact'] for x in members}=={'17470885219','17468809097','17469008838','17469712679'},'archive gaps')
    print('Verified',len(manifest),'manifest entries,',refs,'local document links, 5194 file rows, 618 pointers, 6656 reference groups and the historical archive counts.')
    if args.source:
        for x in current:
            p=args.source / x['path']
            check(p.is_file() and not p.is_symlink(),p)
            b=p.read_bytes()
            check(len(b)==int(x['bytes']) and blob(b)==x['git_blob'],p)
        print('Verified all 5194 original bodies against the supplied source directory. Check the Git tree separately for mode and extra-path changes.')
if __name__=='__main__':main()
