from library import *
from compare import object_for,mesh,hit,place
from clearance import ductref
from inverted import calc,geometry as geo
def sv(i):return cq.Shape.importBrep('cache/'+str(i)+'.brep')
plate=object_for(*[sv(i)for i in [53,61,72,157,158,33,30,66,164,93,29,76]])
d=ductref()
back=object_for(*[sv(i)for i in [228,232]])
for p,b,c,h in [(120,85,120,42),(115,85,105,42),(110,85,104,42),(110,85,104,38),(108,85,97,35),(110,85,110,39),(112,85,100,40),(110,85,90,40)]:
 for t in [20,25,30]:
    pts=[calc(t,direc,-12,p,b,c,h) for direc in range(0,360,3)]
    hits=np.array([[hit(place(plate,R,O),w)for w in (d,back)]for R,O,*l in pts])
    z=np.array([R@[-195,155.8,-278.4]+O for R,O,*l in pts])
    print(p,b,c,h,t,hits.sum(0),z[:,:2].min(0).round(1),z[:,:2].max(0).round(1),flush=True)
