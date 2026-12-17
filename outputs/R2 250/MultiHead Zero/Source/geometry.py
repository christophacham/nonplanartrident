"""Trident 250, direct bed tilt study. Millimetres, X right, Y rear, Z up.
Run with Python, CadQuery 2.8, scipy and numpy. Coordinates follow the Onshape R2 build after the world-space translation in r2.py.
"""
from pathlib import Path
from math import radians, sin, cos, atan2, degrees, sqrt
import cadquery as cq
import numpy as np
from scipy.spatial.transform import Rotation
HERE=Path(__file__).resolve().parent
LABELS=['Front left','Front right','Rear']
BASE=np.array([[-120.,0.,0.],[120.,0.,0.],[0.,205.,0.]])
DIR=np.array([[120.,85.],[-120.,85.],[0.,-120.]])
DIR/=np.linalg.norm(DIR,axis=1)[:,None]
TH=[degrees(atan2(y,x)) for x,y in DIR]
def pose(angle,direction):
    """In-plane motion constrained by the three radial slides. Fixed reference height."""
    t,d=radians(angle),radians(direction)
    u,v,s,c,k=cos(d),sin(d),sin(t),cos(t),85./120
    xx,yy,xy=1-(1-c)*u*u,1-(1-c)*v*v,-(1-c)*u*v
    yaw=atan2((205*k-120)*xy,120*xx+205*k*yy)
    a,b=cos(yaw),sin(yaw)
    m=np.array([[a,-b,0],[b,a,0],[0,0,1]]) @ np.array([[xx,xy,u*s],[xy,yy,v*s],[-u*s,-v*s,c]])
    origin=np.array([195.-205*(a*xy-b*yy),70.8+85*(1-a*xx+b*xy),-261.285+s*85*v])
    return m,origin,BASE@m.T+origin
bflat=pose(0,0)[2]
def rotate3(shape,rot,delta):
    vec=Rotation.from_matrix(rot).as_rotvec(degrees=True)
    deg=np.linalg.norm(vec)
    if deg>1e-7: shape=shape.rotate((0,0,0),tuple(vec/deg),float(deg))
    return shape.translate(tuple(delta))
def box(a,b,c,d,e,f):
    return cq.Solid.makeBox(b-a,d-c,f-e,(a,c,e))
def tube(x,y,z0,z1,r):
    return cq.Solid.makeCylinder(r,z1-z0,(x,y,z0))
def along(x0,x1,y,z,r):
    return cq.Solid.makeCylinder(r,x1-x0,(x0,y,z),(1,0,0))
def one(sh):
    sh=sh.clean()
    assert len(sh.Solids())==1 and sh.isValid() and sh.Volume()>0, (len(sh.Solids()),sh.Volume(),sh.isValid())
    return sh.Solids()[0]
def rounded(x0,x1,y0,y1,z0,z1,r):
    return cq.Workplane(obj=box(x0,x1,y0,y1,z0,z1)).edges('|Z').fillet(r).val()
