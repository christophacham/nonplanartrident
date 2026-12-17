"""Assemble both versions using the existing R2 STEP snapshots."""
from hybrid import *
import os
cache=Path(os.environ.get('WORK',src/'cache'))
cache.mkdir(exist_ok=True)
def read(name,path,N):
    d=cache/name
    if not d.exists() or not (d/'ok').exists() or (d/'ok').stat().st_mtime<path.stat().st_mtime:
        d.mkdir(exist_ok=True)
        pieces=cq.importers.importStep(str(path)).val().Solids()
        assert len(pieces)==N
        for i,g in enumerate(pieces):g.exportBrep(str(d/f'{i}.brep'))
        (d/'ok').touch()
        return pieces
    return [cq.Shape.importBrep(str(d/f'{i}.brep')) for i in range(N)]
def geometry():
    A=read('a',root/'T-frame/T frame - level.step',71)
    B=read('b',root/'WAGO 413/28 WAGO 3 port holder.step',17)
    C=read('c',root/'Inside bed cable cover/Source/22 Inside bed cable cover.step',25)
    D=read('d',root/'Four-wall truss arms/R2 truss lift - level.step',109)
    return A,B,C,D
if __name__=='__main__':
    for name,pieces in zip('abcd',geometry()):
        for i,g in enumerate(pieces):print(name,i,bounds(g).ravel().round(2),flush=True)

sys.path.insert(0,str(root/'T-frame/Source'))
from saved import flexref
from dataclasses import dataclass
@dataclass
class Item:
    name:str
    geo:object
    color:str
    movement:str
    station:int
    group:str
def moving(geo,R,O):
    vec=Rotation.from_matrix(R).as_rotvec(degrees=True)
    if np.linalg.norm(vec)>1.e-6:geo=geo.rotate(zero,tuple(vec),np.linalg.norm(vec))
    return geo.translate(tuple(O))
def placed(g,k):
    return g.rotate(zero,Z,angles[k]).translate(tuple(points[k]))
def long_screw(z):
    return one(ax(-237.,-212.,382.5,z,1.48).fuse(ax(-238.65,-237.,382.5,z,2.80)).cut(
        cq.Workplane('YZ',origin=(-239.,382.5,z)).polygon(6,2.31).extrude(1.42).val()))
def models():
    A,B,C,D=geometry()
    assert np.allclose(bounds(A[10]).mean(0),points[0]+[0,0,-.5],atol=.01)
    assert np.allclose(bounds(D[17]).mean(0)[2],-344.069,atol=.02)
    common=[]; orig=[]; hyb=[]
    nms=['Spring sheet','FL plate bolt','Bed magnet','Earth','Fuse','MIC6','FR plate bolt','Fuse screw','Rear plate bolt','Silicone heater']
    for i,g in enumerate(A):
        j={10:0,11:1,12:2,19:0,23:1,27:2}.get(i,-1)
        if j>=0:
            orig.append(Item('Ball 12' if i<13 else 'M5 shoulder',g,metal if i<13 else copper,'stud',j,'joint'))
            continue
        m='bed' if i<60 else ('rear' if i in (68,69) else ('flex' if i==70 else 'fixed'))
        gp='top' if i<10 else 'frame' if i<28 else 'terminals' if i<47 else 'leads' if i<60 else 'loop'
        col=('919fae' if i==0 else 'bcc8d2' if i==5 else '795c45' if i==9 else dark if i in [2,4,13,14,28,42,57,58,59,60,66,67,68,69] else 'ed872b' if 33<=i<42 and (i-33)%3 else '95a3ac' if 33<=i<42 else '179590' if i>=47 else metal)
        nm=nms[i] if i<10 else {13:'F 270',14:'G 210',28:'WAGO 412 holder',42:'Cable stay',70:'Rolling sleeve'}.get(i,gp)
        common.append(Item(nm,g,col,m,-1,gp))
    for i,g in enumerate(B):
        common.append(Item('WAGO 413 option',g,dark if i==0 else 'ea8825' if i<=12 and i%4!=1 else '93a3ac','bed',-1,'terminals'))
    for i,g in enumerate(C):
        common.append(Item('Cable cover',g,dark if i<4 else red if i==4 else metal,'rear' if i in (4,23,24) else 'fixed',-1,'loop'))
    components=list(cartridge())
    for k in range(3):
        for i,g in enumerate(D[16+31*k:47+31*k]):
            if i<9:
                name=['R2 truss','Guide 3 x 70 A','Guide 3 x 70 B','Bar magnet','End cap','Cap screw','Insert','Cap screw','Insert'][i]
                col=[dark,metal,metal,'657383',red,metal,copper,metal,copper][i]
                orig.append(Item(name,g,col,'guide',k,'arm' if i==0 else 'joint'))
            else:
                if k==2 and i in [17,18]:g=long_screw(-357 if i==17 else -341)
                common.append(Item('T8 nut' if i==30 else 'MGN9H' if i>=21 else 'Mount',g,copper if i==30 or (i<17 and not i%2) else metal if i<=21 else dark,'guide',k,'hardware'))
        side=stock_arm(k)
        assert np.max(abs(bounds(placed(side,k))-bounds(D[16+31*k])))<.02
        hyb.append(Item('Revised truss',placed(updated(side),k),dark,'guide',k,'arm'))
        for n,g,c,m in components:hyb.append(Item(n,placed(g,k),c,m,k,'joint'))
    return common,orig,hyb
def poseitem(item,R,O,z,tr):
    m=item.movement;k=item.station
    if m in ('stud','bed'):return moving(item.geo,R,O)
    if m=='fixed':return item.geo
    if m=='flex':return flexref(R,O,z[2])
    if m=='rear':k=2
    shift=tr[k]*dirs[k] if m=='slide' else [0,0]
    return item.geo.translate((*shift,z[k]))
def variant(items,dof):
    return [(item,poseitem(item,*dof)) for item in items]
def putassembly(group,title):
    by={}
    for i,(obj,part) in enumerate(group):
        label='Platform' if obj.station<0 else labels[obj.station]
        if label not in by:by[label]=cq.Assembly(name=title+' '+label)
        by[label].add(part,name=f'{title} {i+1:03d} {obj.name}',color=cq.Color(*(v/255 for v in bytes.fromhex(obj.color))))
    a=cq.Assembly(name=title)
    for b in by.values():a.add(b)
    return a
