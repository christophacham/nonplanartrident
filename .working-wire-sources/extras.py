"""Sample existing printer leads at the saved assembly pose. No CAD writes."""
from pathlib import Path
from zipfile import ZipFile
from scipy.spatial import cKDTree
import numpy as np,inspect,sys,math,trimesh as tr,io,json
here=Path(__file__).resolve().parent
root=here.parent;base=root/'outputs/R2 250'
sys.path.insert(0,str(base/'T-frame/Source'))
import leads,build
from base import reference,bends
dest=[]
def add(k,group,label,color,d,pts):
    p=np.asarray(pts,float).round(3)
    p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>.001]]
    L=float(np.linalg.norm(np.diff(p,axis=0),axis=1).sum())
    dest.append(dict(id='REFS'+k,group=group,label=label,color='#'+color,diameter=d,points=p.tolist(),length=round(L,2)))
    print(k,label,round(L,2),p[0],p[-1],flush=True)
    return p
def points(edges,mm=.9):
    p=[]
    for e in edges:
        a=[e.positionAt(t).toTuple() for t in np.linspace(0,1,max(3,math.ceil(e.Length()/mm)+1))]
        if p and np.linalg.norm(np.subtract(a[0],p[-1]))>.02:raise ValueError((a[0],p[-1]))
        p+=a if not p else a[1:]
    return np.array(p)
def stripe(k,p,r,group):
    s=np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))
    for j,d in enumerate(np.arange(10.,s[-1]-6,28)):
        i=np.searchsorted(s,d);a,b=p[i:i+2];axis=b-a;axis/=np.linalg.norm(axis)
        u=np.cross(axis,[1,0,0] if abs(axis[2])>.8 else [0,0,1]);u/=np.linalg.norm(u);v=np.cross(axis,u)
        q=[(a+b)*.5+(r+.10)*(np.cos(t)*u+np.sin(t)*v) for t in np.linspace(0,2*np.pi,25)]
        add(k+'Y'+str(j),group,'PE yellow identification','FFF200',.8,q)
m=np.array
red='ED292C';blue='1675CF';green='53CC50';earth='37B538';brown='B97850';dark='353C46'
# Circular-arc paths of the tilting bed in the assembly's 15 degree / 330 degree pose.
R,O,H=reference(2)
for i,(name,r,p) in enumerate(leads.routes()):
    col=[brown,brown,blue,earth,green,green,earth,blue,brown][i];key='B'+str(i+1).zfill(2)
    a=add(key,'Bed',name,col,r*2,points(bends(p,r),.6)@R.T+O)
    if col==earth:stripe(key,a,r,'Bed')
flex=build.lead(R,O,H)
add('B10','Bed','Moving bed return sleeve',dark,8.5,flex)
orig=build.tube
try:
    build.tube=lambda p,r:(p,r)
    for i,(name,t,_) in enumerate(build.staticparts()):
        if not name.startswith('Bay tail'):continue
        p,r=t;col=[earth,blue,brown,green,green][i-1]
        k='B'+str(10+i)
        a=add(k,'Bed',name,col,r*2,points(bends(p,r)))
        if col==earth:stripe(k,a,r,'Bed')
finally:build.tube=orig
# Servo centerline before sweeping the jacket, sampled directly from the active 37 builder.
sys.path.insert(0,str(base/'Crossbow C unified/Source'))
import prod
src=inspect.getsource(prod.tucked).split(' return cq.Solid.sweep')[0]+' return c\n'
scope=dict(prod.tucked.__globals__);exec(src,scope)
w=scope['tucked']()
servo=np.array([w.positionAt(t).toTuple() for t in np.linspace(0,1,1080)])
if servo[0,2]<servo[-1,2]:servo=servo[::-1]
s=add('37','Control','MG90S existing internal lead',dark,3.2,servo)
assert np.linalg.norm(s[-1]-[-373.4,390.1,-495])<.02
# Tab 52, first USB port. Other ports are spare.
text=(root/'.working-fascia/wires.py').read_text()
scope=dict(np=np,pi=math.pi);exec(text[text.index('p0='):text.index('def test'):],scope)
u=scope['lane'](0)+[-195,0,0]
add('52','Pi','Pi USB 1 through front rest','333744',5,np.vstack([u,[-304.4,41.,-571.9]]))
# Rebuild the four-wall lift revision of tab 42 and verify it against the STL export.
for key in ('route','parts','setup'):sys.modules.pop(key,None)
sys.path.insert(0,str(root/'.working-cpap'))
from route import paths,bez,line,b
c=paths()[1]
e=np.array(c[-2].startPoint().toTuple());t=b(-165.5,364,-402)
segs=c[:-2]+[bez([e,e-b(0,0,75),t+b(0,0,95),t]),line(t,(-165.5,364,-483))]
p=add('42','Toolhead','SHT36 V3 umbilical',dark,6.,points(segs,1.3))
with ZipFile(Path.home()/'Downloads/R2 harness 42.zip') as z:
    m=tr.load(io.BytesIO(z.read(next(x for x in z.namelist() if 'SHT36' in x))),file_type='stl')
x=np.array(m.vertices)
k=cKDTree(p).query(x)[1];dist=np.full(len(x),999.)
for idx in [np.maximum(k-1,0),np.minimum(k,len(p)-2)]:
    a=p[idx];v=p[idx+1]-a
    t=np.clip(((x-a)*v).sum(axis=1)/(v*v).sum(axis=1),0.,1.)
    dist=np.minimum(dist,np.linalg.norm(x-a-v*t[:,None],axis=1))
print('42 radius check',np.round(np.percentile(dist,[0,5,50,95,100]),4))
assert np.percentile(np.abs(dist-3),99.5)<.03
main=json.loads((root/'.working-loom/view.json').read_text())
for k in ('PU1','M03','M04','A32','A33','A34','B01','B02'):
    r=next(d for d in main if d['id']==k)
    gap,ident=min((min(np.linalg.norm(np.subtract(a,b)) for a in [r['points'][0],r['points'][-1]] for b in [d['points'][0],d['points'][-1]]),d['id'])for d in dest)
    print('join',k,ident,gap)
    assert gap<.02
assert len(set(d['id'] for d in dest))==len(dest)
(here/'extra.json').write_text(json.dumps(dest,separators=(',',':')))
print(len(dest),'reference paths')
