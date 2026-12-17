import json,csv
from pathlib import Path
d=Path(__file__).parent
kit=d/'kit'
lengths={a.split()[0]:float(a.split()[1])for a in (d/'lengths.txt').read_text().strip().split(',')}
read=lambda n:list(csv.DictReader((kit/(n+'.csv')).open()))
nets=read('67 R2 from-to')
keys=set(a['Wire ID']for a in nets)
register=read('Route register')
assert len(keys)==len(nets)==len(lengths)==86 and set(lengths)==keys
deltas={r['Wire ID']:round(abs(lengths[r['Wire ID']]-float(r['Guide length mm'])),3) for r in register}
print('Worst deltas',sorted(deltas.items(),key=lambda r:-r[1])[:8])
print('Metres',sum(lengths.values())*.001)
for r in register:r['Onshape length mm']=lengths[r['Wire ID']]
with (kit/'Wire lengths.csv').open('w',newline='',encoding='utf-8-sig')as f:
 dw=csv.DictWriter(f,fieldnames=['Wire ID','Circuit','From','From pin','To','To pin','Onshape length mm','Existing tie IDs','Smallest CAD radius mm','Function','Verification'],extrasaction='ignore');dw.writeheader();dw.writerows(register)
