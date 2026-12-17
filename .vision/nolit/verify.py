from pathlib import Path
import re, shutil
prev=Path('../outputs/R2 250/IMX415 CEF/72 IMX415 CEF.step')
src=Path('imxcheck/Generated/Cameras and brackets.step')
names=lambda path:re.findall(r"= PRODUCT\('([^']+)'",path.read_text())
a,b=names(prev),names(src)
assert len(a)==157 and len(b)==109 and a[:109]==b
assert len(set(a[109:]))==48 and all(re.fullmatch(r'L[1-6](?:[ab] (?:M3x8|slot nut)| (?:rail wedge|aluminium|COB 4000K|diffuser))',n) for n in a[109:])
assert all(len([n for n in b if n.startswith(k+' ')])==36 for k in 'CEF')
print('STEP products checked',len(a)-1,'->',len(b)-1,flush=True)
import cadquery as cq
import numpy as np
def read(p):
 g=cq.importers.importStep(str(p)).solids().vals()
 res=[]
 for part in g:
  bounds=part.BoundingBox()
  res.append([*part.Center().toTuple(),bounds.xmin,bounds.xmax,bounds.ymin,bounds.ymax,bounds.zmin,bounds.zmax,part.Volume(),part.Area()])
 return g,np.array(res)
old,ov=read(prev);new,nv=read(src)
print('Imported',len(old),len(new),'max deviations',np.max(np.abs(ov[:108]-nv),axis=0),flush=True)
assert len(old)==156 and len(new)==108 and np.allclose(ov[:108],nv,atol=0.00001,rtol=0.00000001)
assert all(g.isValid() for g in new)
shutil.copyfile(src,Path('nolit')/prev.name)
print('Verified all 108 solids and placements, created upload',flush=True)
