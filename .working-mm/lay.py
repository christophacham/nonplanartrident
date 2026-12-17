import csv,json, numpy as np, sys, os
from pathlib import Path
from collections import defaultdict
from scipy.sparse import coo_matrix,vstack,eye
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
import math
base=Path.cwd()
sys.path[:0]=[str(Path('../.working-full').resolve()),str(Path('../.working-seated').resolve())]
os.chdir('../.working-seated')
from nearestfix import nearest
from harness import rounded,unit,vec
from deck import U,V,P,C
os.chdir(base)
kit=Path('../.working-bay-review/branch')
net='67 R2 from-to.csv';geo='68 R2 channels.csv'
def table(n):return list(csv.reader(open(kit/n)))
def export(n,rows):
 with open(Path('output')/n,'w',newline='')as o:csv.writer(o).writerows(rows)
R={};wires=defaultdict(list);D={}
for r in table(geo)[1:]:
 if r[0]in ('Strap','Mock','Plug'):continue
 wires[r[1]].append([float(x)for x in r[6:10]]);D[r[1]]=float(r[3])
def sample(pt,ds=.33):
 a=np.array(pt);d=np.r_[0.,np.linalg.norm(np.diff(a,axis=0),axis=1).cumsum()]
 q=np.linspace(0,d[-1],int(d[-1]/ds)+2)
 return np.stack([np.interp(q,d,t) for t in a.T],axis=1)
def detailed(o,ds):return sample(o['points'],ds)
for k,arr in wires.items():
 a=np.array(arr);p=rounded(a[:,:3],a[:,3].tolist())[1];p=p[(p[:,2]<-492)&(p[:,0]<-105)&(p[:,1]>197)]
 if len(p)<2:continue
 R[k]=dict(path=p,diameter=D[k],points=p,bend=1)
active=['MZ1','MZ2'];boxes={};ports={}
import cadquery as cq
# Model existing tails inside the electronics bay
from importlib import util
sys.path.insert(0,str(Path('../outputs/R2 250/T-frame/Source').resolve()))
import build
old=build.tube;build.tube=lambda p,r:(p,r)
for n,t,c in build.staticparts():
 if not n.startswith('Bay tail'):continue
 v,r=t
 R[n]=dict(path=np.array(v),diameter=r*2,points=rounded(v,18)[1],bend=1)
build.tube=old
for j,k in enumerate(active):
 x=-272.05+4.2*j;y=375.5+.1*j;X=-169.3427+2.54*j
 a=vec([[x,y,-531],[x,y,-542+j*4],[-264,377-j*.5,-546+6*j],[-255+j*4,376,-545+6*j],[-255+j*4,355,-545+6*j],[-255+j*4,330,-545+6*j],[-255+j*4,315+j*7,-545+6*j],[-225,314+j*5,-544+6*j],[-202,302+j*6,-531+7*j],[-181,290+j*5,-516+6*j],[-145,287+j*7.5,-512+2*j],[-136+j*1.5,283,-509.6],[-136+j*1.5,275.63,-509.6],[-136+j*1.5,253,-511],[-153,249-j*2,-519],[-176,255-j*2,-516],[-179.4+j*2,249,-540],[X,247.455,-544],[X,247.455,-536.3]])
 R[k]=dict(path=a,diameter=1.,points=rounded(a,6)[1],bend=6.)
d=base
for j,k in enumerate(active):
 a=np.array(json.load(open('fourthbay.json'))[k])
 a=np.vstack([a[:13],[a[12,0],268,-513.7],[-134-j*1.6,260,-513.8],[-139,251+j*2,-522.4],[-152,249+j*2,-522.7],a[15:]])
 R[k].update(path=a,points=rounded(a,6.)[1])
for j,k in enumerate(active):
 a=np.array(json.load(open('fifthbay.json'))[k])
 if j:a=np.vstack([a[:17],[-165,253,-521.8],[-177,257,-523.3],a[18:]])
 R[k].update(path=a,points=rounded(a,6.)[1])
