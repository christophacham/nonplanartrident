from create import root,listing,bbox
import numpy as np,cadquery as cq
from pathlib import Path
for fn,name in [('10 R2 chassis.step','frame'),('50 BLDC tie deck.step','deck'),('Nonplanar ducts/12032 pair - installed.step','air'),('41 Eco blower and PTFE.step','eco'),('Integrated CPAP/35 DownDraft - integrated CPAP.step','cpap')]:
 items=listing(root/fn)
 cq.Compound.makeCompound(items).exportBrep(name+'.brep')
 aa=np.array([bbox(g) for g in items])
 np.save(name,aa)
 print(name,len(aa),aa[:,:3].min(axis=0),aa[:,3:].max(axis=0),flush=True)
