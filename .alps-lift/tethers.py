"""Indicative variable-draw wiring for the R2, millimetres from the active nozzle.
path(i,x,y,z,active) gives PTFE center points. Add OFFSET for the paired loom.
Comb holes are pass-through guides. Each line needs an external slack reservoir.
Run directly for the nominal sampled screen. No files are changed by this module.
"""
from pathlib import Path
import numpy as np
from functools import lru_cache

REF = Path('/home/redbull/code/nonplanartrident/.npchanger-review')
LANES = np.arange(-120.,121.,60.)
OFFSET = np.array([9.,1.,0.])
RADII = (2.05,2.45)

def _shift(h, span, distance, R):
    """Symmetric circular lead-ins joined by a tangent. h is axial rise from start."""
    if abs(distance)<1e-7: return np.zeros_like(h)
    d=abs(distance)
    # d*cos(a) = span*sin(a) - 2*R*(1-cos(a))
    phi=np.arctan2(d-2*R,span)
    a=np.arcsin(np.clip(2*R/np.hypot(span,d-2*R),0.,1.))+phi
    edge=R*np.sin(a)
    q=np.maximum(0.,np.minimum(h,span-h))
    rise=R-np.sqrt(np.maximum(R**2-np.minimum(q,edge)**2,0))
    rise+=np.maximum(0.,q-edge)*np.tan(a)
    return np.sign(distance)*np.where(h>span*.5,d-rise,rise)

def _points(i,x,y,z,active,step):
    if not 0<=i<len(LANES): raise ValueError("Use a lane from 0 to 4.")
    start=z+107.
    if start>=420: raise ValueError("Guide must be higher than the cassette.")
    # Uniform height samples from the tether outlet to the guide.
    zz=np.linspace(start,420.,int(np.ceil((420.-start)/step))+1)
    dx=LANES[i]-x
    dy=125.-y
    if active or (abs(x-LANES[i])<1.e-6 and abs(y-64.)<1.e-6):
        # Clear the clamp at z=130 before rolling aft. Keep a rear crossing
        # corridor clear of the raised tools, then fan out across the back.
        xx=x+_shift(zz-214.,201.,dx,43.)
        if dy>1e-7:
            first=min(77.,dy)
            R=40.
            a=min(np.deg2rad(74),np.arccos(np.clip(1.-first/(2*R),-1.,1.)))
            span=2*R*np.sin(a) + max(0,first-2*R*(1.-np.cos(a)))/np.tan(a)
            yy=y+_shift(zz-130.-z,span,first,R)+_shift(zz-236.,144.,dy-first,135.)
        else:
            yy=y+_shift(zz-155.,260.,dy,120.)
    else:
        # Keep each unselected pair in its own lane, with an overhead S bend.
        # Shorter spans occur when the tool rack rises.
        xx=x+_shift(zz-start,420.-start,dx,42.)
        yy=y+_shift(zz-start,420.-start,dy,46.)
    return np.column_stack((xx,yy,zz))

def path(i,x,y,z,active):
    """Return an N by 3 centerline from the PTFE outlet up to the comb."""
    return _points(i,float(x),float(y),float(z),active,2.)

def _curves(p):
    return (p,p+OFFSET)

def _bend(p):
    a=np.diff(p,axis=0)
    b=np.linalg.norm(a,axis=1)
    c=np.linalg.norm(a[1:]+a[:-1],axis=1)
    area2=np.linalg.norm(np.cross(a[:-1],a[1:]),axis=1)
    return np.min(.5*b[1:]*b[:-1]*c/np.maximum(area2,1.e-14))

def _gap_box(p,a,b):
    d=np.maximum(0,np.maximum(a-p,p-b))
    return np.sqrt((d*d).sum(axis=1).min())

def _screen():
    import sys,pickle
    from scipy.spatial import cKDTree
    sys.path.insert(0,str(REF))
    import geom
    globals()["Group"]=geom.Group
    def load(k):
        with (REF/(k+'.pkl')).open('rb') as f: return pickle.load(f)
    # Enclose earlier lift and support details by groups of boxes. The long
    # shaft and the bar are separate from the cartridge bays.
    head=load('head')
    import fcl
    # Each exit is straight up to Z130, only a small group of samples
    # near this point can approach any receiver part.
    high=[]
    for name,c,m in head:
        a=fcl.BVHModel()
        a.beginModel(len(m.faces),len(m.vertices))
        a.addSubModel(np.ascontiguousarray(m.vertices,dtype=float),np.ascontiguousarray(m.faces,dtype=np.int32))
        a.endModel()
        high.append((name,fcl.CollisionObject(a)))
    @lru_cache(None)
    def head_distance(k,y):
        samples=_curves(_points(0,0,y,0,True,.5))[k]-[0,y,0]
        ball=fcl.CollisionObject(fcl.Sphere(RADII[k]))
        result=(1.e9,'')
        for pt in samples[samples[:,2]<155]:
            ball.setTranslation(pt)
            for name,a in high:
                d=fcl.distance(a,ball,fcl.DistanceRequest(),fcl.DistanceResult())
                result=min(result,(d,name))
        return result
    rail=load('lift')
    rackbounds=np.array([m.bounds for n,c,m in rail])
    railbox=np.array([rackbounds[:,0].min(0),rackbounds[:,1].max(0)])
    fixed=[(n,m.bounds) for n,c,m in geom.frame('Lift')]
    shaft=next(bb for n,bb in fixed if n=='Sync shaft')
    # All risers and the drive are farther outboard than x=±165.
    sides=min(abs(bb[:,0]).min() for n,bb in fixed if n!='Sync shaft')
    print('lift supports start at |x|',sides,'mm')
    print('Prior bar and dock bounds relative to dock tip',railbox,flush=True)
    tests={}
    def check(name,val,pose):
        if name not in tests or tests[name][0]>val:tests[name]=(val,pose)
    def check_lines(p,pose,active,level):
        i,x,y,z=pose
        lens=np.linalg.norm(np.diff(p,axis=0),axis=1)
        label='active' if active else 'park'
        check(label+' minimum length',lens.sum(),pose)
        check(label+' negative maximum length',-lens.sum(),pose)
        check(label+' minimum bend radius',_bend(p),pose)
        check('negative longest segment',-lens.max(),pose)
        check('within pair surface gap',cKDTree(p).query(p+OFFSET)[0].min()-sum(RADII),pose)
        for k,line in enumerate(_curves(p)):
            r=RADII[k]
            if active:
                d,name=head_distance(k,y)
                check('receiver mesh',d,(pose,name))
            check('fixed shaft',_gap_box(line,*shaft)-r,pose)
            check('fixed supports',sides-abs(line[:,0]).max()-r,pose)
            for name,(a,b) in blocks(level):
                check('bar and docks',_gap_box(line,a,b)-r,(pose,name))
            for j,s in enumerate(LANES):
                if j==i: continue
                a,b=np.array([[-21,-32,-1],[21,22,110]])+[s,64,level]
                check('parked tool boxes',_gap_box(line,a,b)-r,(pose,j))
                for kk,tr in enumerate(parked(j,level)):
                    d=tr.query(line)[0].min()-r-RADII[kk]
                    check('different tether surfaces',d,(pose,j))
    @lru_cache(None)
    def parked(i,lift):
        return [cKDTree(c) for c in _curves(_points(i,LANES[i],64.,lift,False,.5))]
    @lru_cache(None)
    def blocks(lift):
        # One envelope for the transverse beam with supports. Dock fingers and
        # the pad are separate so the filament guides remain outside the beam.
        return [('beam',np.array([[-174,-55,82],[174,-15,116]])+[0,64,lift]),
                ('arms',np.array([[-140,-41,-5],[140,-32,98]])+[0,64,lift]),
                ('shoes',np.array([[-140,-52,-6],[140,16,1]])+[0,64,lift])]
    for i,slot in enumerate(LANES):
        for x in np.linspace(-125,125,11):
            for y in np.linspace(30.8,280.8,11):
                check_lines(_points(i,x,y,0,True,.5),(i,x,y,0),True,198)
        for h in np.linspace(0,198,12):
            check_lines(_points(i,slot,64,h,False,.5),(i,slot,64,h),False,h)
            check_lines(_points(i,slot,169,0,True,.5),(i,slot,169,0),True,h)
        for y in np.linspace(64,169,22):
            check_lines(_points(i,slot,y,0,True,.5),(i,slot,y,0),True,0)
    print('605 print poses, 60 rack poses, 60 transfer heights, 110 insertion poses.')
    for name,(v,pose) in tests.items():
        print(name.replace('negative ',''), round(float(abs(v) if 'negative ' in name else v),4), pose)
    print('External travel from raised rack to longest draw',
          round(float(-tests['active negative maximum length'][0]-tests['park minimum length'][0]),3))
    # A fixed X offset bounds the minimum line distance from below even
    # between samples. Worst slope occurs at 245 mm across the lift.
    span=201.;R=43.;d=245.
    a=np.arcsin(2*R/np.hypot(span,d-2*R))+np.arctan2(d-2*R,span)
    print('Lower bound for paired surfaces on the analytical path',
          round(float(OFFSET[0]*np.cos(a)-sum(RADII)),4))
    print('Radial guide clearances', 2.65-RADII[0],3.18-RADII[1])
if __name__=='__main__': _screen()
