from space import *
from scipy.interpolate import CubicSpline
import trimesh as tm
from trimesh.collision import CollisionManager
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
def bb(g):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(g.wrapped,b,False,False);return np.array(b.Get()).reshape(2,3)
a=list(groups('lift'));b=extras();c=list(groups('housing'))
def close(g,h):
 l,j=bb(g);r,k=bb(h);return np.logical_and(l<k-.0001,r<j-.0001).all()
def check():
 for n,_,m,_,g in b:
  for name,_,mo,_,s in a+c:
   if close(g,s):
    vol=sum(t.Volume()for t in g.intersect(s).Solids())
    if vol>.0001:print('overlap',n,name,vol,flush=True)
def tri(g):
 v,ii=g.tessellate(.04,.15)
 return tm.Trimesh(np.array([q.toTuple()for q in v]),ii,process=False)
def cm(f):
 z=CollisionManager()
 for n,k,m,l,g in f:
  z.add_object(n,tri(g))
 return z
def mat(m):
 w=np.eye(4);w[:3,:3]=m[0];w[:3,3]=m[1];return w
def sw(p):
 p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>.001]]
 q=CubicSpline(np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))],p)(np.linspace(0,ds(p),430))
 tang=np.gradient(q,axis=0);tang/=np.linalg.norm(tang,axis=1)[:,None]
 x=np.cross(tang,[1,0,0]);x/=np.linalg.norm(x,axis=1)[:,None];y=np.cross(tang,x)
 d=16;t=np.arange(d)*np.pi*2/d
 mesh=q[:,None,:]+4.25*(x[:,None,:]*np.cos(t)[None,:,None]+y[:,None,:]*np.sin(t)[None,:,None])
 i=np.arange((len(q)-1)*d);j=i//d*d+(i+1)%d
 return tm.Trimesh(mesh.reshape(-1,3),np.concatenate([np.stack([i,j,i+d],1),np.stack([j,j+d,i+d],1)]),process=False)
def sweep():
 track=[t for t in a+b+c if t[0] not in ('Plate sleeve boot','Saddle tie','Exit tie') and not 'R20 149' in t[0] and not 'Bay boot' in t[0] and 'Fixed tie' not in t[0]]
 group=cm(track);dyn=cm(a+b);fixed=cm(c)
 rows=[]
 for t,h,l in [(20,5,0),(0,0,0),(0,0,-110),(0,0,90)]+[(i,j,k)for i in (5,10,15,20,25,30) for j in range(0,360,5)for k in (0,)]:
  m=pos(t,h,l)
  for n,col,mode,layer,g in track:
   if mode!='fixed':group.set_transform(n,mat(m[mode]))
  for n,col,mode,layer,g in a+b:dyn.set_transform(n,mat(m[mode]))
  from routing import newpath; s=newpath(m);z=sw(s)
  hit,names=group.in_collision_single(z,return_names=True)
  conflict,over=dyn.in_collision_other(fixed,return_names=True)
  bad=sorted(names)
  rows.append([t,h,l,round(ds(s),2),' / '.join(bad),' / '.join(str(q)for q in sorted(over))])
  if len(rows)<5 or h%45==0 and (bad or over):print(rows[-1],flush=True)
 with (out/'Checks'/'Cable sweep.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['Tilt','Heading','Lift','Sleeve length mm','Sleeve versus solids','Lift versus housing']);w.writerows(rows)
if __name__=='__main__':sweep()
