from flushside import *
import sys
from pathlib import Path
from shapely import Polygon
dout=Path('Direct')
dout.mkdir(exist_ok=True)
def outmesh(m,name):
 m=cleanmesh(m)
 m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
 filename=dout/(name+'.stl')
 m.export(filename)
 n=tr.load(filename)
 print(name,len(n.faces),n.is_volume,n.extents,n.volume)
 assert n.is_volume and n.unique_faces().all() and n.nondegenerate_faces().all()
def make(s):
 if s=='Left' or s=='Right':
  idx=2 if s=='Left' else 3
  m=orient(tr.load('inset2B.stl' if idx==2 else 'inset3.stl'),idx)
 else:
  m=tr.load('sunk4.stl')
  m.apply_transform(tr.transformations.euler_matrix(np.pi/2,0,np.deg2rad(42.5)))
 outmesh(m,s+' skirt')
if __name__=='__main__':make(sys.argv[1])
