from parts import read,bb
from pathlib import Path
import os,sys,json,numpy as np
r=Path(os.environ['R']);top=Path(os.environ['TOP'])
paths={'bay':r/'53 Bay equipment.step','housing':top/'.work-m3/housing/20F Shared cable housing.step','deck':r/'50 BLDC tie deck.step','lift':Path(os.environ['FF'])/'CAD/5B Y-frame - adjustable lift.step'}
key=sys.argv[1]
out=[]
for i,(n,g,c) in enumerate(read(paths[key])):
 b=bb(g)
 name=n.split('/')[-1]
 col=''.join('%02x'%round(v*255) for v in c) or '434d5e'
 print(i,name[:58],col,b.ravel().round(2),flush=True)
 g.exportBrep('mesh/%s%d.brep'%(key,i))
 out.append([name,col,b.tolist()])
Path(key+'.json').write_text(json.dumps(out))
