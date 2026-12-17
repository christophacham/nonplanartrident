import sys,re
sys.path.append('..')
from twin import *
b=bend()
for i in range(1,13):
 t=tunnel(i-1).intersect(b).intersect(box(-10,34,-120,120,191.8,300))
 v=t.Volume()
 s=Path('base/%02d/meshcheck'%i).read_text() if Path('base/%02d/meshcheck'%i).exists() else ''
 if s:u=float(re.search('Total volume = ([^ ]+)',s)[1].rstrip('.'))*1e9;print(i,v,u,(u/v-1)*100,flush=True)
 else:print(i,v,flush=True)
