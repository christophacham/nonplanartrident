"""Run with Python 3.12 and dependencies in requirements.txt. Requires DejaVu Sans Bold."""
from get import make
from kit import export_stations
from fixtures import *
def build():
 folder=Path(__file__).resolve().parent/'Generated'
 folder.mkdir(exist_ok=True)
 for k in 'CEFG':
  make(k,7,folder)
  assemble(folder,k)
 export_stations(folder)
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis('E')
 g=cq.Shape.importBrep(str(folder/'E.brep')).intersect(B(o+16*d,[74,42,70],0,x=d,n=Z))
 assert g.isValid() and len(g.Solids())==1
 g.exportStep(str(folder/'Seat test.step'))
 m=tm.Trimesh(*tess(g));m.vertices=(m.vertices-a)@np.stack([d,Z,s],1)
 m.apply_translation(-m.bounds[0]);m.export(str(folder/'Seat test.stl'))
 print('Generated arms and camera assemblies in',folder)
if __name__=='__main__': build()
