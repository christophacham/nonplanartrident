from check import *
import pickle
pool={n:tr.Trimesh(v,f,process=False) for n,(v,f) in pickle.load(open('../.working-loom/obs.pkl','rb')).items()}
print('obstacles',len(pool),flush=True)
for scene in ('split','shared'):
 wires,ties=collect(scene)
 print(scene)
 for k,v in wires.items():
  print(k,flush=True);filtered(v,pool,1.2)
 for k,p,axis,r in ties:
  v=tr.creation.cylinder(radius=r,segment=np.array([p,p])+np.array([-1.8,1.8])[:,None]*axis)
  print(k,flush=True);filtered(v,pool,1.2)
