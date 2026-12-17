from pathlib import Path
import numpy as np,trimesh as tr
s=tr.load('liveleft.stl')
t=s.triangles
x=t[:,:,0]
inset=(np.max(abs(x+359.6),axis=1)<.0002)&(np.min(t[:,:,2],axis=1)>-300.)
lips=(np.max(abs(x+359.4),axis=1)<.0002)&(np.min(t[:,:,2],axis=1)>-240.)
for name,mask in [('housing',~(inset|lips)),('occluded',inset|lips)]:
 tr.Trimesh(s.vertices,s.faces[mask],process=False).export(name+'.stl')
src=Path('render_wave.py').read_text().replace('UseSSAO(True)','UseSSAO(False)').replace("a=show('liveleft'","show('occluded',(.131,.144,.155),.015)\na=show('housing'").replace('1.25),1.27','1.25),1.22').replace("1,-.225,.31","1,-.258,.355").replace("181,-254),60,(1540,738)","181,-251),63,(1510,750)")
exec(src)
