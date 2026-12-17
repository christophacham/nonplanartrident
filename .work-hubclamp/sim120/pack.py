import json,base64,csv,gzip
from pathlib import Path
p=Path('sim120')
incl=set(int(r[0])for r in csv.reader(open(p/'list.csv'))if r[4]=='1')
a=json.load(open('star120.json'))+[r for r in json.load(open(p/'static.json')) if r[-1] in incl]
for r in a:
 if r[-2]=='drives' and r[-1] in (926,957,991):r[3]='abc1d0'
print(len(a))
(p/'archive').write_bytes(base64.b64encode(gzip.compress(json.dumps(a,separators=(',',':')).encode(),compresslevel=3)))
