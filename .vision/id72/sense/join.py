import json,base64,gzip
from pathlib import Path
a=json.load(open('context.json'))
r=[t for t in a if t[0]!='spool']
print(sum(len(a[3])for a in r))
Path('printer.b64').write_text(base64.b64encode(gzip.compress(json.dumps(r).encode(),5)).decode())
