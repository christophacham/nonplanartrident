from info import *
import trimesh.transformations as tf
sys.path.insert(0,str(home/'cfd'))
from geom import vox
os.chdir(home)
def supportmask(m):
 pitch=.18
 g=[np.arange(u-.45,v+.6,pitch) for u,v in m.bounds.T];vol=vox(m,*g)
 def contains(p):
  return vol[tuple(np.clip(np.rint((c-q[0])/pitch).astype(int),0,len(q)-1) for c,q in zip(p.T,g))]
 return contains
def marks(tag):
 a=np.load(tag+'actual.npy');a=a[a[:,5]==0]
 p=np.transpose([a[:,0],a[:,1],a[:,2]-.1]);q=np.transpose([a[:,3],a[:,4],a[:,2]-.1])
 b=np.maximum(1,np.ceil(np.linalg.norm(p-q,axis=1)/.24)).astype(int)
 z=np.arange(b.sum())-np.repeat(b.cumsum()-b,b)
 return np.repeat(p,b,axis=0)+np.repeat((q-p)/b[:,None],b,axis=0)*z[:,None]
def check(tag,n,unit,mat,air,meta):
 t=tm.load('slice'+tag+'/'+unit+'.stl')
 v=marks(tag)
 m=np.abs(v[:,0]-meta[0])<t.extents[0]/2+4;v=v[m]
 # Part centering in the actual toolpath, offsets from bed center are saved in each project.
 v-=[meta[0],meta[1],t.extents[2]/2]
 v+=mat[1]
 v=tf.transform_points(v,np.linalg.inv(mat[0]))
 v[:,0]=abs(v[:,0]);cap=air(v)
 if tag.startswith('Bri'):cap=cap*(-v[:,0]*.7193398+(v[:,1]-18)*.69465837<=34)
 if tag.startswith("Bri"):
  off=-v[:,0]*.7193398+(v[:,1]-18)*.69465837
  if cap.any():print("inlet station",off[cap>0].min(),off[cap>0].max(),flush=True)
  cap=cap*(off<34)
 print(tag,unit,len(v),np.count_nonzero(cap),flush=True)
 if cap.any():print('bounds',v[cap>0].min(0),v[cap>0].max(0),flush=True)
if __name__=='__main__':
 for tag in sys.argv[1:]:
  if tag.startswith(('Roof','Bri')):
   split='C1' if tag[-1]!='2' else 'C2';pitch={'C1':.233,'C2':.32}[split]
   air=supportmask(tm.load('cfd/upper9.stl'))
   for j in range(2):
    t=tm.geometry.align_vectors(np.array([0,1,-pitch])/np.sqrt(1+pitch*pitch),[0,0,1]) @tf.translation_matrix([0,-7.25,-101])
    if not j:t=tf.rotation_matrix(np.pi,[1,0,0])@t
    v=tf.rotation_matrix(np.pi,[1,0,0]);t=v@t;cen=tm.load(split+str(j)+'.stl').apply_transform(v).bounds.mean(0)
    check(tag,split,'Inlet - '+['front','back'][j],(t,cen),air,[104+130*j,160])
  elif tag.startswith('Full'):
   m=tm.load('crown.stl');mat=tf.rotation_matrix(-np.pi/2 if tag=='Full' else 0,[1,0,0])
   cen=m.apply_transform(mat).bounds.mean(0)
   check(tag,'crown','Bridge',(mat,cen),supportmask(tm.load('cfd/upper9.stl')),[170,160])
  else:
   k=tag[-1] if tag[-1] in 'NPRSHMWXY' else 'N'
   t=tf.rotation_matrix(-np.pi/2,[1,0,0]);m=tm.load('side'+k+'.stl').apply_scale([-1,1,1])
   check(tag,k,'Left - CPAP side',(t,m.apply_transform(t).bounds.mean(0)),supportmask(tm.load('cfd/'+k+'.stl')),[109,160])
