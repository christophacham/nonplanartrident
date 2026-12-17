from fit import *
import cadquery as cq,pickle,trimesh as tm
from trimesh.collision import CollisionManager
from collections import defaultdict
import csv
exec(open('B/audit.py').read().split('def rnd')[1].split('if __name__')[0].join(['def rnd','']))
def mesh(g):
 v,f=g.tessellate(.025,.18)
 return tm.Trimesh([p.toTuple()for p in v],f,process=False)
frame=CollisionManager();cameras=CollisionManager();braid=CollisionManager()
for i,name,c,b,m in pickle.load(open('../.working-dd15/hw/10.pkl','rb')):
 if m.bounds[1,2]>-105 and i not in (485,486,488):frame.add_object(str(i),m)
for k in 'CEFG':
 for n,v,f,c in pickle.load(open('../.vision/id72/r7/'+k+'.pkl','rb')):cameras.add_object(k+n,tm.Trimesh(v,f,process=False))
for i in range(9):braid.add_object(str(i),mesh(cq.Shape.importBrep('../.work-braid/'+str(i)+'.brep')))
for g,k,t,c in cq.Assembly.load(str(out/'80F Wired assembly.step')):
 k=k.split('/')[-1];m=mesh(g.moved(t))
 print(k,*[(round(x,3),j)for sc in [frame,cameras,braid]for x,j in [sc.min_distance_single(m,return_name=True)]],flush=True)
with open(out/'80F From-to.csv','w')as ff,open(out/'80F Channels.csv','w')as fc:
 fw=csv.writer(ff);fw.writerow('Wire ID,From Ref,From Pin,To Ref,To Pin,Diameter,Color'.split(','))
 cw=csv.writer(fc);cw.writerow('Class,ID,Label,OD,Color,Index,X,Y,Z,Radius,Y2,Z2'.split(','))
 for k,p in routes().items():
  idx=int(k[2])-1;s=k[-1];col='#ED292C' if s=='P' else '#242227';fw.writerow([k,['DRB','DRA','DFL'][idx],s,['FAN3','DFR','DLF'][idx],s,1.2,col])
  for j,(pt,rad) in enumerate(zip(p,rnd(p))):cw.writerow(['Daylight',k,'D'+str(idx+1),1.2,col,j,*pt,rad,0,0])
  print(k,min(rnd(p)[1:-1]))
