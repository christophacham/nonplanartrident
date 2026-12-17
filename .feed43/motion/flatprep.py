from pathlib import Path
source=Path('animprep.py').read_text()
start=source.index(" if name in ['Frame'")
end=source.index('for i,n,c,b,m',start)
part=""" if name in ['Frame','Post','Idler'] and m.bounds[1,2]>-490:add('fixed',m,c)
lift=[0,0,65.]
for i,(name,(v,f),c) in enumerate(pickle.load(open('corner/bed.pkl','rb'))):
 if i<60 or i in [68,69]:
  col='788C9B' if i==0 else 'AAB8C3' if i==5 else '242E38' if i in [2,13,14,42] else '79452C' if i==9 else '1CB6AB' if i in range(48,57)else '5A6874'
  add('fixed',(v+lift,f),col)
# The rear sleeve bends as the bed rises, preserving both ends.
import sys,os
sys.path.insert(0,str(Path(os.environ['R2'])/'T-frame'/'Source'))
from saved import flexref
lead=flexref(np.eye(3),np.asarray(lift,float),65.)
lead.exportBrep('corner/bedlead.brep')
add('fixed',mesh(lead),'15B5AE')
for i in range(16,109):
 o=cq.Shape.importBrep('../../.working-arms/truss/install/lift%d.brep'%i)
 v,f=mesh(o)
 add('fixed',(v+lift,f),'354352' if (i-16)%31 in [0,2,3] else 'CE1327' if (i-16)%31==1 else '929FA8')
"""
source=source[:start]+part+source[end:]
source=source.replace("open('render.pkl'", "open('corner/render.pkl'")
exec(source)
