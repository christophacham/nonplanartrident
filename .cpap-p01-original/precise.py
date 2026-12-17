from setup import *
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
def vol(s):
 p=GProp_GProps();err=BRepGProp.VolumeProperties_s(s.wrapped,p,1.e-8)
 return p.Mass(),err
for file in out.glob('35*.step'):
 a=cq.Assembly.load(str(file))
 for g,n,l,c in a:
  if 'riser' not in n:continue
  print(n,g.isValid(),g.Volume(),vol(g),flush=True)
for side in ['Right','Left']:
 g=read('P'+side+' - swept riser')
 print(side,g.isValid(),g.Volume(),vol(g),flush=True)
