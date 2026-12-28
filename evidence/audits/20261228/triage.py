from pathlib import Path as P
import json,csv,zipfile,io,collections,re,fnmatch
def rows(k):return list(csv.DictReader(open('out/'+k+'.tsv'),delimiter='\t'))
t=rows('current_tree')
paths=set(x['path'] for x in t)
names=collections.Counter(P(x).name for x in paths)
a={x['member'] for x in rows('artifact_members')}|{x['member'] for x in rows('members')}
c=collections.Counter();w=csv.writer(open('out/reference_queue.tsv','w'),delimiter='\t',lineterminator='\n')
w.writerow(['source','literal','instances','class','matches','next'])
for fp in ['path_graph','delta_graph']:
 with zipfile.ZipFile('out/'+fp+'.zip') as z:
  for x in csv.DictReader(io.StringIO(z.read('unbound.tsv').decode()),delimiter='\t'):
   i=int(x['source'])
   if fp=='path_graph' and i in (1039,1583):continue
   p=x['literal'];s=t[i-1]['path'];k=p.split('/')[0];cnt=''
   if '/' in p and re.search(r'\.(?:com|net|org|io|gov|edu|co|us|gg|ca|cloud|uk|tv)$',k,re.I):kind='remote-looking';n='check capture manifest for reuse'
   elif '*' in p:
    cnt=sum(fnmatch.fnmatchcase(y if '/' in p else P(y).name,p) for y in paths)
    kind='wildcard';n='trace trigger or loader'
   elif x['class']=='ambiguous':kind='ambiguous basename';n='resolve with producer cwd'
   elif p in a:kind='archive member candidate';n='verify parent archive identity'
   elif p in ('write.csv','read.csv','write.csv2','read.csv2','convert.R'):kind='language token';n='exclude from file failures'
   elif k in ['workspace','tmp','mnt','RUNNER_TEMP','scratch','raw','home','dev','private','work']:kind='runtime path';n='bind to run workspace'
   elif p.startswith(('evidence/','scripts/','qa/','.github/')) and s.endswith('.yml'):kind='workflow path';n='trace producer step or branch'
   elif p.startswith(('evidence/','scripts/','qa/','.github/')):kind='repository-like';n='check generating run or branch'
   elif p.startswith(('_','.','-')):kind='possible fragment';n='inspect expression'
   else:kind='unresolved literal';n='review producer context'
   c[kind]+=1;w.writerow([i,p,x['instances'],kind,cnt,n])
print(c,sum(c.values()))
