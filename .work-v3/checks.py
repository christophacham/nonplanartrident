from pathlib import Path
import csv,os
p=Path(os.environ['OUT'])/'CAD'
data=list(csv.reader((p/'Sweep.csv').open()))[1:]
assert len(data)==32403
for t in [10,15,20,25,30]:
 v=[r for r in data if float(r[0])==t]
 print(t,max((float(r[6]),r[1],r[2])for r in v),min(float(r[4]) for r in v))
print('checked',len(data)*11,'intersections',sum(sum(map(int,r[7:]))for r in data))
print('NOK incremental',sum([9.26*3,37.15,30.17,37.61,28.25,25.57,13.79,19.29]))
