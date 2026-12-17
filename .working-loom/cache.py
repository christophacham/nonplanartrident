exec(open('../.working-wire-motion/cache.py').read().split('obs={}')[0])
import trimesh as tr,cadquery as cq,zipfile,io,pickle
from pathlib import Path
obs={}
for i,bb in B.items():
 if i<850 or i>1419:continue
 a,b=bb
 if a[2]>-460:continue
 obs[str(i)+' '+N[i]]=mesh(i)
 if i in [928,955,993,1040,1068,1070] or max(b-a)>245:show(i,True)
for zfile in ['R2 50B four-panel comparison.zip','R2 direct 6020 hardware.zip','R2 direct integral skirts.zip','R2 52 Pi and four USB references.zip']:
 z=zipfile.ZipFile(Path.home()/'Downloads'/zfile)
 for k in z.namelist():
  if 'curved front' in k:continue
  v=tr.load(io.BytesIO(z.read(k)),file_type='stl',process=False)
  obs[k.split(' - ',1)[-1].split('.stl')[0]]=v
obs['front']=tr.load(Path.home()/'Downloads/R2 51C front with Pi ties.stl',process=False)
root=Path('../outputs/R2 250')
for k in [54,55]:
 obs[str(k)+' housing']=tr.load(next(root.glob(str(k)+' *stl')),process=False)
def tri(o):
 v,ff=o.tessellate(.055,.24);return tr.Trimesh(np.array([q.toTuple() for q in v]),ff,process=False)
for f in [next(root.glob('56 *.step')),root/'T-frame/T frame - saved tilt.step',root/'41 Eco blower and PTFE.step']:
 for i,s in enumerate(cq.importers.importStep(str(f)).val().Solids()):
  if f.name.startswith('T') and s.BoundingBox().zmin>-500:continue
  obs[f.name[:3]+str(i)]=tri(s)
with open('obs.pkl','wb') as file:pickle.dump({k:(np.array(v.vertices,dtype=np.float32),np.array(v.faces,dtype=np.int32)) for k,v in obs.items()},file)
print('done',len(obs))
