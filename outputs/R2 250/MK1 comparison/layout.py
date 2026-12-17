"""Space study only. No sizes here have been qualified for service or fabrication."""
from compare import here, frame_dir, cq, np, shafts, front
from math import acos, degrees
from pathlib import Path

def local_parts():
    old=cq.importers.importStep(str(frame_dir/'T frame - level.step')).val().Solids()
    alt=cq.importers.importStep(str(here.parent/'WAGO 413'/'28 WAGO 3 port holder.step')).val().Solids()
    assert len(old)==71 and len(alt)==17
    names=['Spring steel','FL bolt','Magnet sheet','Earth bolt','Thermal fuse','MIC6','FR bolt','Fuse bolt','Rear bolt','Heater']
    rails={13:'F crossbar 270',14:'G stem 210',15:'T joint screw',28:'WAGO 412 holder',42:'Exit stay'}
    for i,g in enumerate(old[:60]):
        if i in [10,11,12,18,19,22,23,26,27]:
            continue
        name=names[i] if i<10 else rails.get(i,'Bed hardware' if i<33 or 42<=i<47 else 'Connector' if i<42 else 'Wiring')
        c='343c46' if i in (2,9,13,14,28,42) else '8b9dab' if i<33 or 42<=i<47 else 'd5893a' if i<42 else '239e9a'
        yield name,g,c
    for i,g in enumerate(alt):
        yield 'WAGO 413 option',g,('343c46' if i==0 else 'e6a14c' if i<=12 else '788896')

def joint(i,delta):
    direction=np.array([[-1.,0,0],[1.,0,0],[0.,1,0]])[i]
    origin=front+[0.,0.,12.]
    lower,upper,L,P=(62.,82.,110.,120.) if i<2 else (168.,188.,76.,205.)
    pivot=P+delta
    def pt(x):return tuple(origin+x*direction)
    def tube(a,b,r):return cq.Solid.makeCylinder(r,b-a,pt(a),tuple(direction))
    # The sphere marks a center. The shaft, stop and sleeve show the volume needed in this arrangement.
    sphere=cq.Solid.makeSphere(7.,pt(pivot),angleDegrees1=-90)
    rod=sphere.fuse(tube(pivot-L,pivot,4)).clean()
    stop=tube(pivot-L,pivot-L+4.,7).cut(tube(pivot-L-1,pivot-L+5,4.05))
    body=cq.Workplane('XY').box(*( (20,18,22) if i<2 else (18,20,22) )).edges('|X' if i<2 else '|Y').fillet(1.4).val()
    body=body.translate(pt((lower+upper)/2)).translate((0.,0.,2.)).cut(tube(lower-1,upper+1,6.05))
    bearing=tube(lower,upper,6).cut(tube(lower-1,upper+1,4.1))
    label=['FL','FR','Rear'][i]
    yield label+' shaft and pivot reference',rod,'a2b7c4'
    yield label+' stop envelope',stop,'e69a36'
    yield label+' sleeve block envelope',body,'1f93a1'
    yield label+' sleeve reference',bearing,'c9974d'

def box(g):
    b=g.BoundingBox()
    return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def interference(new,static):
    B=[box(g) for _,g,_ in static+new]
    for a,(na,g,_) in enumerate(new,len(static)):
        for j,(nb,h,_) in enumerate((static+new)[:a]):
            if (B[a][0]>=B[j][1]-.0001).any() or (B[j][0]>=B[a][1]-.0001).any(): continue
            overlap=sum(t.Volume() for t in g.intersect(h).Solids())
            assert overlap < .001,(na,nb,j,overlap)
def render(tilt,heading,base):
    R,O,z,ext=shafts(tilt,heading)
    assembly=cq.Assembly(name='R2 shaft envelope - concept only')
    axis=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])
    angle=degrees(acos(np.clip((np.trace(R)-1)/2,-1,1)))
    new=[part for j in range(3) for part in joint(j,ext[j])]
    interference(new,base)
    print('tilt',tilt,'heading',heading,'shifts',ext,'lift from level',z,flush=True)
    for i,(n,g,c) in enumerate(new+base):
        assert len(g.Solids())==1 and g.isValid(),(i,n)
        if angle:g=g.rotate((0,0,0),tuple(axis),angle)
        g=g.translate(tuple(O-12*R[:,2]))
        assembly.add(g,name=f'{i+1:02d} {n}',color=cq.Color(*(v/255 for v in bytes.fromhex(c))))
    fn=here/('Shaft concept - level.step' if tilt==0 else 'Shaft concept - 15 degrees at 330.step')
    assembly.export(str(fn),write_pcurves=False)
    model=cq.importers.importStep(str(fn)).val()
    assert model.isValid() and len(model.Solids())==len(new)+len(base)
    print(fn.name,len(model.Solids()),'valid',flush=True)
if __name__=='__main__':
    base=list(local_parts())
    for t,d in [(0,0),(15,330)]:render(t,d,base)
    for j in range(3):
        for e in ([-24.08,42.03] if j!=2 else [31.72]):
            interference(list(joint(j,e)),base)
    print('Checked individual shaft endpoints against retained bed hardware.')
