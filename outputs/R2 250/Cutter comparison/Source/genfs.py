import json
from pathlib import Path
import csv,math
parts=json.load(open('parts.json'))
roles={(0,'crank'):0,(0,'slide'):1,(0,'spring'):2,(1,'crank'):3,(2,'rocker'):4,(2,'driver'):5,(3,'twin'):6,(3,'linear'):7,(3,'spring'):8}
table=[]
for i,t,n,pos,v in parts:
 if t=='fixed':continue
 role=roles.get((i,t),9 if t=='context' else 10+i)
 pos[0]+=94*(i-1.5)
 table.append([role]+[round(float(x),3) for x in pos])
s=open('base.fs').read().replace('@@markers@@',',\n    '.join(map(str,table)))
Path('38A Crossbow comparison motion.fs').write_text(s)
print(len(s),len(table),[sum(1 for r in table if r[0]==k)for k in range(14)])
