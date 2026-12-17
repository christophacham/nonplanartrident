from pathlib import Path
import csv,os,re
p=Path(os.environ['FF'])
old=Path(os.environ['REV'])
s=next((old/'CAD').glob('5D*')).read_text()
for l,n in enumerate([40,77,120]):
 r=list(csv.reader((p/'CAD/Body groups.csv').open()))[n]
 assert r[1].endswith('Z fork')
 make=lambda a:'vector('+','.join(a)+')'
 entry='['+str(l+1)+','+make(r[4:7])+','+make(r[7:])+'],'
 orig=next(v for v in s.splitlines()if v.strip().startswith('['+str(l+1)+',vector(') and ('98.53441' in v or '55.54882' in v))
 print(orig.strip(),entry);s=s.replace(orig.strip(),entry)
next((p/'CAD').glob('5D*')).write_text(s)
