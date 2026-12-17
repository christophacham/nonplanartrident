"""Compare radial and fixed-pivot bed geometry on the R2 250. No machine commands.
Run in place with CadQuery, NumPy and python-fcl. See Read me.md for scope.
"""
import base64, csv, gzip, json, math
from pathlib import Path
import cadquery as cq
import fcl
import numpy as np

here = Path(__file__).resolve().parent
arm_dir = here.parent / 'Four-wall truss arms'
frame_dir = here.parent / 'T-frame'
I = np.eye(3)
front = np.array([-195., 70.8, -340.])
center = front + [0.,85.,0.]
p, D = 120., 205.
points = front + np.array([[-p,0,0],[p,0,0],[0,D,0]])
dirs = (center-points)[:,:2]
dirs /= np.linalg.norm(dirs,axis=1)[:,None]

def radial(tilt, direction):
    # Reconstruct the installed radial-slot geometry. Check against the existing pose CSV.
    t,h = map(math.radians,(tilt,direction))
    u,v,s,c = math.cos(h), math.sin(h), math.sin(t), math.cos(t)
    xx,yy,xy = 1-(1-c)*u*u, 1-(1-c)*v*v, -(1-c)*u*v
    k=D*85/p
    yaw=math.atan2((k-p)*xy,p*xx+k*yy)
    a,b=math.cos(yaw),math.sin(yaw)
    R=np.array([[a,-b,0],[b,a,0],[0,0,1]]) @ np.array([[xx,xy,s*u],[xy,yy,s*v],[-s*u,-s*v,c]])
    drift=[-p*R[0,1],85*(R[1,1]-R[0,0]),0.]
    O=center + drift - R@center
    delta=points@R.T+O-points
    travel=(delta[:,:2]*dirs).sum(1)
    assert np.max(abs(delta[:,:2]-travel[:,None]*dirs)) < 1e-7
    return R,O,delta[:,2],travel

def shafts(tilt, direction):
    # A plane with slopes a,b. X is parallel to the front pivot line.
    # Y runs through the back pivot, orthogonal to X in the tilted plane.
    t,h=map(math.radians,(tilt,direction))
    a,b=-math.tan(t)*np.array([math.cos(h),math.sin(h)])
    c=math.hypot(1,a)
    s=math.hypot(c,b)
    X=np.array([1,0,a])/c
    N=np.array([-a,-b,1])/s
    Y=np.cross(N,X)
    R=np.column_stack([X,Y,N])
    # On a compound tilt the T intersection moves off the front midpoint.
    x0=D*a*b/(1+a*a)
    O=front + [x0,0,-85*Y[2]] - R@front
    dz=np.array([-p*a,p*a,D*b])-a*x0-85*Y[2]
    ext=np.array([(p+x0)*c-p,(p-x0)*c-p,D*(s/c-1)])
    check=points+ext[:,None]*np.array([[-1,0,0],[1,0,0],[0,1,0]])
    assert np.max(abs(check@R.T+O-points-dz[:,None]*[0,0,1])) < 1e-7
    return R,O,dz,ext

def mesh(parts):
    model=fcl.BVHModel()
    model.beginModel(sum(len(f) for _,f in parts),sum(len(v) for v,_ in parts))
    for v,f in parts:
        model.addSubModel(np.ascontiguousarray(v,dtype=float), np.ascontiguousarray(f,dtype=np.int32))
    model.endModel()
    return fcl.CollisionObject(model)

def object_for(*solids):
    parts=[]
    for shape in solids:
        v,f=shape.tessellate(.02,.16)
        parts.append(([a.toTuple() for a in v],f))
    return mesh(parts)

def references():
    page=(arm_dir/'Bed travel.html').read_text()
    encoded=page.split('id=payload>')[1].split('</script>')[0]
    groups={n:[] for n in ('rear','duct')}
    for n,_,v,f in json.loads(gzip.decompress(base64.b64decode(encoded))):
        if n in groups:
            groups[n].append((np.frombuffer(base64.b64decode(v),dtype='<i2').reshape(-1,3)/40.,
                              np.frombuffer(base64.b64decode(f),dtype='<u4').reshape(-1,3)))
    rear,duct=(mesh(groups[n]) for n in ('rear','duct'))
    # Saved STEP contains the raised plate, magnetic sheet and spring steel.
    g=cq.importers.importStep(str(frame_dir/'T frame - level.step')).val().Solids()
    assert len(g)==71 and abs(g[0].BoundingBox().zmax+278.4)<.01
    plate=object_for(g[0],g[2],g[5])
    stock=[cq.Shape.importBrep(str(frame_dir/'Source'/f'r{i}.brep')).translate((.0003,0,-61.65)) for i in (6471,6472)]
    return rear,duct,plate,object_for(stock[0]),object_for(stock[1].translate((0,.1,0))),object_for(g[13]),object_for(g[14])

def place(obj,R,O):
    obj.setTransform(fcl.Transform(np.ascontiguousarray(R), np.asarray(O,dtype=float)))
    return obj

def hit(obj,other):
    return int(fcl.collide(obj,other,fcl.CollisionRequest(),fcl.CollisionResult())>0)

def run():
    rear,duct,plate,F,G,f,g=references()
    with (arm_dir/'Bed travel.csv').open() as stream:
        prior={(int(float(r[0])),int(float(r[1]))):np.array(r[4:10],float) for r in list(csv.reader(stream))[1:]}
    values=[]
    header=['tilt_deg','heading_deg','radial_Zspan','fixed_Zspan','radial_left','radial_right','radial_rear',
            'fixed_left','fixed_right','fixed_rear','radial_370_duct','radial_270_duct','radial_232_rear','radial_210_rear',
            'radial_plate_duct','fixed_61.6_plate_duct','fixed_49.6_plate_duct','fixed_49.6_270_duct',
            'fixed_49.6_plate_duct_mm','fixed_Zmin','fixed_Zmax']
    for (t,h),expected in prior.items():
        r,o,z,tr=radial(t,h)
        q,d,w,ex=shafts(t,h)
        assert np.allclose(np.r_[z,tr],expected,atol=.00001,rtol=0)
        place(rear,I,[0,0,z[2]])
        shifted=d-12*q[:,2]
        flags=[hit(place(F,r,o),duct),hit(place(f,r,o),duct),hit(place(G,r,o),rear),hit(place(g,r,o),rear),
               hit(place(plate,r,o),duct),hit(place(plate,q,d),duct),hit(place(plate,q,shifted),duct),hit(place(f,q,shifted),duct)]
        gap=fcl.distance(plate,duct,fcl.DistanceRequest(),fcl.DistanceResult()) if not flags[6] else 0.
        values.append([t,h,np.ptp(z),np.ptp(w),*tr,*ex,*flags,gap,min(w),max(w)])
        if h==0: print('tilt',t,flush=True)
    assert len(values)==10801
    A=np.array(values)
    for i in range(10,18):
        hits=A[A[:,i]>0,:2]
        print(header[i],len(hits),'first samples',hits[:1])
    ix=A[:,18].argmin()
    print('shallowest plate to duct clearance',A[ix,[0,1,18]])
    with (here/'Travel and contact.csv').open('w', newline='') as fobj:
        output=csv.writer(fobj)
        output.writerow(header)
        for row in values:
            output.writerow([round(float(x),4) if isinstance(x,(float,np.floating)) else int(x) for x in row])
if __name__=='__main__':
    run()
