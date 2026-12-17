from fit import *
import pickle,trimesh as tm
from trimesh.collision import CollisionManager
v,f=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))['beam'];v=v[:,:3]
print(v[v[:,0]<-379].max(0))
for k in ['L1','L2','F1','R1']:
 m=tm.load(out/(k+' shoe.stl'));print(k,m.bounds)
 sc=CollisionManager();sc.add_object(k,m)
 t=tm.Trimesh(v,f,process=False)
 print('beam',min(sc.min_distance_single(t,transform=tm.transformations.translation_matrix([0,y,0]))for y in np.arange(-122.45,128,3)))
wire=np.load('wire2.npy')
for k,cc in configs.items():
 p=(wire[(wire[:,2]>-140)]-cc[0])@cc[1].T;print(k,np.linalg.norm(np.maximum(abs(p)-[135,7,4],0),axis=1).min())
