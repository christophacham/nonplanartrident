"""Tip-relative split cooling outlets. Local units mm. +Y is rear."""
import cadquery as cq
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
from OCP.Geom import Geom_BSplineSurface
from OCP.TColgp import TColgp_Array2OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.gp import gp_Pnt
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from scipy.interpolate import CubicSpline
import numpy as np, sys
from pathlib import Path
import trimesh as tm
OUT=Path(__file__).resolve().parent
# throat radius, elevation, opening, arc-length, sideways angle, fore/aft bias, diffuser
CASES={
 'A':(20.70,16.94,3.35,15.4,49,-1.5,1.7),
 'B':(20.70,16.94,3.15,14.8,52,-1.9,3.4),
 'C':(20.70,16.94,3.05,15.4,46,-1.0,5.4),
 'E':(20.90,16.85,3.05,14.6,45,-6.4,1.4),
 'F':(21.25,16.80,3.0,14.2,49,-6.8,1.4),
 'H':(21.2,16.60,3.55,16.6,46,-2.2,3.5),
 'J':(20.50,16.45,3.42,15.5,49,-7.4,1.50),
 'I':(21.3,16.90,3.56,16.1,47,-5.8,1.7),
 'G':(21.65,16.80,3.,13.5,43,-5.45,2.5),
 'D':(20.80,17.20,3.20,14.0,52,0,4.8),
}
def profile(x,y,z,w,b,c,tilt=0,curve=0):
    # Chordal arc segments meet the chamfers of the upper rectangular inlet.
    a=np.radians(tilt)
    corners=np.array([(-w/2+c,-b/2),(w/2-c,-b/2),(w/2,-b/2+c),(w/2,b/2-c),(w/2-c,b/2),(-w/2+c,b/2),(-w/2,b/2-c),(-w/2,-b/2+c)])
    path=np.vstack([np.linspace(p,q,8 if i in [2,6] else 1,endpoint=False) for i,(p,q) in enumerate(zip(corners,np.roll(corners,-1,axis=0)))])
    delta,v=path.T
    r=x+delta*np.cos(a)
    z=z-delta*np.sin(a)
    rad=(v+y)/x
    return np.stack([r*(1+curve*(np.cos(rad)-1)),(1-curve)*(v+y)+curve*r*np.sin(rad),z],axis=1)
def profiles(key):
    x,z,w,b,t,bias,f=CASES[key]
    p=[(x,bias,z,w,b,.56,t,1.),
       (x+3.13,bias, z+3.13/np.tan(np.radians(t)),w+.65,b+f,.68,t-6,.85),
       (26,-1.4,23,6.8,19.6,1.45,23,.42),
       (26.95,-1.8,28,8.6,20.4,1.7,7,0),
       (27.35,-1.6,35,9,20.3,2.1,2,0),
       (28.25,-.1,46,10,18.9,2.5,0,0),
       (29.92,2.33,58.64,10.35,16.2,2.5,0,0),
       (31.92,5.14,71.64,9.45,13.65,2.45,0,0),
       (32.58,7.32,81.64,9.7,10.68,2.15,0,0),
       (32.32,7.30,90.64,9.9,10.8,2.12,0,0),
       (32.1,7.25,97.589799,9.80,9.95,2.,0,0)]
    if key in 'EFGIJ':
        factor={'E':.43,'F':.40,'G':.80,'I':.48,'J':.29}[key]
        p[0]=(x,bias,z,w,b,.5,t,factor)
        p[1]=(x+3.0,bias+.3,z+3./np.tan(np.deg2rad(t)),w+.95,b+f,.69,t-8,factor*.84)
        p[2]=(26.75,-4.85,23.65,6.6,19.8,1.42,19,.18)
        p[3]=(27.18,-3.55,28.25,8.6,21.,1.6,6,0)
    # Clipped corners make the two cheeks clear the forward removal path.
    d=[1.35,1.43,1.65,1.79]
    wall=[(x,y,z,w+2*l,b+2*l,c+.55*l,t,k) for (x,y,z,w,b,c,t,k),l in zip(p,d)]
    wall.extend([(26.7,-1.65,35,15.8,25.,3.6,2,0),
                 (26.75,-.2,46,17.35,23.6,3.5,0,0),
                 (27.33,2.28,58.64,18.16,20.44,3.7,0,0),
                 (29.98,4.84,71.64,16.8,17.35,3.5,0,0),
                 (32.4,7.29,81.64,13.95,14.60,3.15,0,0),
                 (32.33,7.25,90.64,14.52,14.67,3.,0,0),
                 (32.1,7.25,97.589799,15.06,14.67,3.1,0,0),
                 (32.1,7.25,101.639799,15.06,14.67,3.1,0,0)])
    return list(map(lambda row: profile(*row),p)),list(map(lambda row: profile(*row),wall))
def arr(L,tp):
    r=tp(1,len(L))
    for i,v in enumerate(L,1):r.SetValue(i,v)
    return r
def surface(rows,sew,linear=False):
    p=np.array(rows)
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p.mean(axis=1),axis=0),axis=1))]
    if linear:t=np.arange(len(p),dtype=float)
    D=CubicSpline(t,p,bc_type='natural')(t,1)
    a=[p[0]]
    for j,l in enumerate(np.diff(t)):
        a.extend([p[j]+D[j]*l/3,p[j+1]-D[j+1]*l/3,p[j+1]])
    n=len(p[0])
    uk=arr([0.,1.],TColStd_Array1OfReal);um=arr([2,2],TColStd_Array1OfInteger)
    vk=arr(t.tolist(),TColStd_Array1OfReal);vm=arr([4]+[3]*(len(t)-2)+[4],TColStd_Array1OfInteger)
    for i in range(n):
        pts=TColgp_Array2OfPnt(1,2,1,len(a))
        for j,row in enumerate(a):
            for k in (0,1):pts.SetValue(k+1,j+1,gp_Pnt(*row[(i+k)%n]))
        surf=Geom_BSplineSurface(pts,uk,vk,um,vm,1,3)
        sew.Add(BRepBuilderAPI_MakeFace(surf,1e-7).Face())
def cap(p,sew):
    # Cap the fluid domain alone with a triangulated ruled strip.
    for p0,p1,q0,q1 in zip(p[:11],p[1:12],p[::-1][:11],p[::-1][1:12]):
        if np.linalg.norm(q0-p1)<1e-7:continue
        for pts in [[p0,p1,q0],[q0,p1,q1]]:
            sew.Add(cq.Face.makeFromWires(cq.Wire.makePolygon(list(map(tuple,pts)),close=True)).wrapped)
def solid(s):
    s.Perform()
    sh=cq.Shape.cast(s.SewedShape()).Shells()
    assert len(sh)==1
    g=cq.Solid.makeSolid(sh[0])
    if g.Volume()<0:g=cq.Solid(g.wrapped.Reversed())
    assert g.isValid(),(g.Volume(),s.NbFreeEdges())
    return g
def make(key):
    p,wall=profiles(key)
    w=BRepBuilderAPI_Sewing(.000001)
    water=BRepBuilderAPI_Sewing(.000001)
    # The guide physically seats on the upper shoulder.
    lo=profile(32.1,7.25,97.589799,12.30,12.35,2.66)
    hi=profile(32.1,7.25,101.639799,12.30,12.35,2.66)
    surface(p,w);surface(wall,w)
    for u,v in [(p[0],wall[0]),(wall[-1],hi),(lo,hi),(lo,p[-1])]:surface([u,v],w,True)
    surface(p,water)
    cap(p[0],water)
    water.Add(cq.Face.makeFromWires(cq.Wire.makePolygon(list(map(tuple,p[-1])),close=True)).wrapped)
    return solid(w),solid(water)
def save(key,parts):
    for kind,g in zip(['wall','air'],parts):
        n=str(OUT/(key+'-'+kind))
        g.exportBrep(n+'.brep')
        g.exportStl(n+'.stl',tolerance=.01,angularTolerance=.10,relative=False)
        m=tm.load(n+'.stl')
        v=m.vertices;z=v[:,2];r=np.hypot(v[:,0],v[:,1]);idx=np.argmin(np.degrees(np.arctan2(z+.2,r)))
        print(key,kind,'valid',g.isValid(),'watertight',m.is_volume,'volume',g.Volume(),'bounds',m.bounds,'slope',np.degrees(np.arctan2(z,r-.75)).min(),np.degrees(np.arctan2(z+.2,r)).min(),'limiter',v[idx],flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]:save(k,make(k))
