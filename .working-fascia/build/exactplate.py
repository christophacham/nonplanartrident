from flushside import *
from pathlib import Path
out=Path('upgrade');out.mkdir(exist_ok=True)
def mesh(n):return tr.load(n+'.stl')
def save(t,n):
 t=cleanmesh(t)
 t.apply_translation([-t.bounds[:,0].mean(),-t.bounds[:,1].mean(),-t.bounds[0,2]])
 file=out/(n+'.stl')
 t.export(file)
 r=tr.load(file)
 print(n,r.is_volume,r.extents,r.volume,flush=True)
 assert r.is_volume
 return r
def exportprints():
 for x,name in [(2,'Left'),(3,'Right')]:
  save(orient(mesh('tidySide%d'%x),x),name+' grille')
  for k,part in [(0,' end clamp x2'),(1,' center clamp')]:
   t=mesh(f'clamp{x}{k}')
   t.apply_transform(tr.transformations.euler_matrix(0,(1 if x==2 else -1)*math.pi/2,math.pi/2))
   save(t,name+part)
 a=mesh('endsRev')
 a.apply_transform(tr.transformations.euler_matrix(math.pi/2,0,np.deg2rad(42.5)))
 save(a,'Rear grille')
 for i,name in enumerate(['Rear mesh x2','Side mesh x2']):save(mesh('hexsheet'+str(i)),name)
if __name__=='__main__':exportprints()
