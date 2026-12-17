from geom import *
import manifold3d as mf
def smooth(u):
 a=np.clip(u,0.,1.)
 return a*a*(3-2*a)
def refine(m):
 # Split stretched facets before reshaping the last portion of the duct
 while True:
  e=m.edges_unique
  p=m.vertices
  x,y,z=p.T
  a=np.where((m.edges_unique_length>.70)&(np.minimum(z[e[:,0]],z[e[:,1]])<25.5)&(np.maximum(abs(x[e[:,0]]),abs(x[e[:,1]]))>14))[0]
  if not len(a):break
  ids=np.full(len(e),-1)
  ids[a]=np.arange(len(a))+len(p)
  mids=ids[m.edges_unique_inverse].reshape(-1,3)
  new=[]
  tri=m.faces.copy()
  for k in range(4):
   sub=(mids>=0).sum(1)==k
   f=tri[sub];d=mids[sub]
   if k in (1,2):
    sel=(d>=0 if k==1 else d<0).argmax(axis=1)
    ind=np.arange(len(f))[:,None],(sel[:,None]+np.arange(3)[None,:])%3
    f=f[ind];d=d[ind]
   u,v,w=f.T;b,c,a=d.T
   for h in ([[(u,v,w)],[(u,b,w),(b,v,w)],[(w,a,c),(a,u,v),(a,v,c)],[(u,b,a),(v,c,b),(w,a,c),(a,b,c)]][k]):new.append(np.stack(h,1))
  m=tm.Trimesh(np.vstack([p,p[e[ids>=0]].mean(1)]),np.vstack(new),process=False)
 return m
def old(k):
 file=Path(f'source{k}.stl')
 if not file.is_file():
  m=refine(get(k))
  assert m.is_volume;m.export(file)
 return tm.load(file)
def geom(k,aim,lean,roll,trim,waist=0):
 m=old(k);s=-1 if k==36 else 1
 x,y,z=m.vertices.copy().T
 x=s*(x+.03)
 u=.8*(x-20)+.60*(z-14)
 v=-.6*(x-20)+.80*(z-14)
 guard=smooth((2.6-v)/2.2)*smooth((z-9)/2.5)*smooth((24.35-z)/4)*smooth((y+21)/4)*smooth((6-y)/2.6)
 a=guard*smooth((9.3-u)/9.6)
 b=guard*np.clip((7.75-u)/8,0.,1.)**1.38
 cross=np.clip((y+6)/9,-1,1)
 # Move progressively along the normal at the lower lip and ease the vanes towards the new discharge direction.
 dy=(aim+lean*cross)*b + waist*cross*a
 dx=trim*(.9+.18*cross**2)*a
 dz=.82*dx+roll*(b-.61*guard*smooth((10-u)/7.5))
 x1=x+dx;y1=y+dy;z1=z+dz
 # Maintain the original radial keep-out, including the front corners of the lip
 bound=(np.hypot(s*x1-.03,y1)-.75)*np.tan(np.radians(28.1))-.64
 z1+=guard*.5*(np.sqrt((z1-bound)**2+.22**2)-(z1-bound))
 m.vertices=np.column_stack([s*x1-.03,y1,z1])
 assert m.is_volume
 return m
options={
 'A':[(1.15,0,-1.1,.8),(-.78,0,-1.1,.8)],
 'B':[(1.25,-1.3,-1.2,.8),(-.6,-1.2,-1.2,.8)],
 'C':[(.65,.7,.8,1.05),(-1.15,.65,.8,1.05)],
 'D':[(1.50,-.4,.1,1),(.12,-.3,.1,1)],
}
def save(name,params):
 for k,p in zip([36,37],params):
  m=geom(k,*p)
  f=name+str(k)+'.stl';m.export(f);tt=tm.load(f)
  x,y,z=tt.vertices.T
  rad=np.hypot(x,y)-.75
  print(name,k,tt.is_volume,len(tt.faces),round(tt.volume),round(z.min(),3),round(np.min(np.degrees(np.arctan2(z+.64,rad))),3),flush=True)
if __name__=='__main__':
 for n in sys.argv[1:]:save(n,options[n])
