from rack import *
from check import cm,combine,bvh,dist
def actual():
 with (work.parent/'.alps-mech/alps.pkl').open('rb') as f: return pickle.load(f)
def hardware():
 scene=pickle.load(open(work.parent/'.working-dock/scene.pkl','rb'))
 return [(tag+str(j),c,m.copy().apply_translation([195,0,-Z])) for j,((tag,c),m) in enumerate(scene.items()) if tag in ['Frame','Idler','Post']]
def stored(n):return pickle.load(open(work/(n+'.pkl'),'rb'))
def report(g,o):
 a=cm(g);b=cm(o)
 hits=a.in_collision_other(b,return_names=True)[1]
 print(sorted(hits)[:25] if hits else a.min_distance_other(b,return_names=True))
def shift(g,p):
 a=Group();a.attach(g,p);return a
def exact(a,b=None):
 if b is None:b=a
 s=np.array([m.bounds for n,c,m in b])
 for i,(n,c,m) in enumerate(a):
  if n.startswith('Left ') or (len(n)>2 and n[0]=='T' and n[1] in '1234'):continue
  cand=np.where((np.minimum(m.bounds[1],s[:,1,:])-np.maximum(m.bounds[0],s[:,0,:])>.0001).all(axis=1))[0]
  for k in cand:
   if a is b and i>=k: continue
   vol=a.cad[i][2].intersect(b.cad[k][2]).Volume()
   if vol>1.e-5:print('CLASH',n,b[k][0],round(vol,4),flush=True)
if __name__=='__main__':
 import sys
 if 'exact' in sys.argv:
  f=frame();r=shift(moving(),[0,Y,0]);exact(f);exact(r);exact(f,r);exact(f,shift(moving(),[0,Y,198]))
  sys.exit()
 frameg=stored('frame')
 print('Mount to fixed frame');report(frameg,hardware())
 r=shift(stored('moving'),[0,64,0])
 print('Bar to fixed frame');report(r,hardware())
 for z in (0,14,102,191,198):
  print('Moving to supports',z);report(shift(r,[0,0,z]),frameg)
 a=actual()
 print('Dock to cartridge at seat');report(dock(),a)
 for p in ('working','handoff'):
  l=stored(p)
  print(p,'to frame');report(l,frameg)
  print(p,'to bar');report(l,shift(r,[0,0,198 if p=='working' else 0]))
 print('CAUTION',[(n,s.is_watertight)for n,c,s in r if not s.is_watertight])
