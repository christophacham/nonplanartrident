from stay import *
from forks import sg
import re
report=[];cases=[]
rows=table(ff/'CAD/Body groups.csv')
for i,(n,c,m,l,g) in enumerate([*groups('lift'),*ties()]):
 cases.append((n,g,c,m,0))
 b=bb(g)
 report.append([i+1,n,m,l,*b.mean(axis=0).round(5),*(b[1]-b[0]).round(5)])
with (out/'CAD/Part map.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow(['No','Name','Motion','Layer','X','Y','Z','dX','dY','dZ']);w.writerows(report)
s=next((ff/'CAD').glob('5D*.fs')).read_text()
def v(q):return 'vector('+','.join(map(str,q))+')'
def entry(r):return '    [3,'+v(r[4:7])+','+v(r[7:10])+'],'
snew=[]
for line in s.splitlines():
 if line.strip().startswith('[3,vector(') and ('-227.0003,382.5' in line):continue
 if '55.53622,143.25,49.6' in line:
  line=entry(next(r for r in report if 'Rear Z fork' in r[1]));snew.append(entry(report[-1]))
 if '-225.3253,382.5' in line:
  line=line.replace('-225.3253,382.5','-217.8253,382.5').replace('26.65,5.6,5.6','11.65,5.6,5.6')
 line=line.replace('size(solids)!=250','size(solids)!=247').replace('the 250 bodies','the 247 bodies')
 snew.append(line)
print('count',len(report))
assert len(report)==247
(out/'CAD/5D Y-frame - pose.fs').write_text('\n'.join(snew)+'\n')
sg('5B Y-frame - adjustable lift',cases,out/'CAD')
