import os,sys,pickle,trimesh as tm, numpy as np,cadquery as cq,json,base64
from pathlib import Path
here=Path.cwd();sys.path.insert(0,str(Path('../../tipstudy').resolve()));os.chdir('../../tipstudy')
from head import fixed,fan,air
os.chdir(here)
def shape(g):
 v,f=g.tessellate(.05,.19);return tm.Trimesh([a.toTuple() for a in v],f,process=False)
def step(n):return shape(cq.importers.importStep('../../../outputs/R2 250/'+n).val())
def combine(parts):
 parts=list(parts);m=tm.util.concatenate(parts)
 return np.array(m.vertices,dtype='f4'),np.array(m.faces,dtype='i4')
fixed.pop('32_0',None)
for i in ('31_0','31_1'):fixed[i].apply_translation([0,-.65,0])
s=step('81 Screwless DownDraft/81 Installed with camera.step')
print('cover',s.bounds)
if s.centroid[0]<-100:s.apply_translation([195.004,-153.251,204.809])
fixed['Cover']=s
sh=[-195.004,153.251,-204.809]
for a,b in [('dual',fan),('air',air)]:
 v,f=combine((fixed|b).values());v+=sh
 print(a,len(f),v.min(0),v.max(0),v[v[:,2].argmin()]);pickle.dump((v,f),open(a+'.pkl','wb'))
for a,fn in [('harness','42B Braided umbilical/42B Dual 4010 - braid and guides.step'),('lights','Daylight B/80F Wired assembly.step'),('duct','../xx')]:
 if a=='duct':continue
 m=step(fn)
 print(a,len(m.faces),m.bounds)
 pickle.dump(combine([m]),open(a+'.pkl','wb'))
fg=pickle.load(open('../../../.working-dd15/hw/10.pkl','rb'))
items=[m for i,n,c,b,m in fg if not(157<=i<=271 or 287<=i<=292 or 334<=i<=346)and b[5]>-300]
for k in 'CEFG':
 for n,v,f,c in pickle.load(open('../r7/'+k+'.pkl','rb')):items.append(tm.Trimesh(v,f,process=False))
items.append(shape(cq.importers.importStep('../../../.work-bed-select/revised/40B R2 clearance ducts.step').val()))
for x,d,rad in [(60,57,86),(31,6,99),(91,6,99),(61,67,26)]:items.append(tm.creation.cylinder(radius=rad,height=d,sections=72).apply_transform(tm.transformations.rotation_matrix(np.pi/2,[0,1,0])).apply_translation([x,137,-27]))
v,f=combine(items);print('frame',len(f));pickle.dump((v,f),open('frame.pkl','wb'))
