from review import *
import zipfile,io
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
m=tm.collision.CollisionManager()
for n in z.namelist():
 if not n.endswith('.stl'):continue
 q=tm.load(io.BytesIO(z.read(n)),file_type='stl',process=False)
 if q.bounds[1,2]>-165:m.add_object(n,q)
print(len(m._objs),flush=True)
gan=tm.collision.CollisionManager()
for i,n,c,b,q in pickle.load(open('../.working-dd15/hw/10.pkl','rb')):
 if b[5]>-165 and (157<=i<=271 or 287<=i<=292 or 334<=i<=346):
  gan.add_object(n,q)
ps=np.load('snap/corr.npz')['p'];xy=np.load(C/'motion496.npz')['xy'];ds=[]
for k,p in enumerate(ps):
 x,y=xy[k-1]if k else [0,0];t=pipe(p[::4]);a,n=m.min_distance_single(t,return_name=True)
 b,idx=gan.min_distance_single(t,transform=tm.transformations.translation_matrix([0,-y,0]),return_name=True)
 if a<3 or b<3:print(k-1,n,a,idx,b,flush=True)
 ds.append([a,b])
print('grid',np.min(ds,axis=0),flush=True)
np.savetxt('snap/ext.csv',ds,delimiter=',',fmt='%.4f')
