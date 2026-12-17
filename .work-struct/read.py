from pathlib import Path
import json,os
for q in sorted((Path(os.environ['REV'])/'Analysis').glob('*.json')):
 d=json.loads(q.read_text())
 print(q.stem,*[round(d[x],5) for x in ['max_mm','vm99_MPa','vm999_MPa','peak_MPa','work_Nmm']],d['hotspot_mm'])
