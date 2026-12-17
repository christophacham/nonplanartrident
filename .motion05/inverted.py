"""Bed-borne guides. Horizontal eye positions locked to vertical carriages. mm/degrees."""
import numpy as np
import math
from scipy.spatial.transform import Rotation
zero=np.zeros(3)
axis=np.eye(3)
X,Y,Z=axis
origin=np.array([-195.,155.8,0.])
def geometry(p=120,b=85,c=100,h=43):
    cen=origin-[0,0,315+h]
    points=cen+np.array([[-p,-b,0],[p,-b,0],[0,c,0]])
    dirs=cen-points
    dirs=dirs/np.linalg.norm(dirs,axis=1)[:,None]
    return cen,points,dirs
def calc(tilt,heading,lift=0,p=120,b=85,c=100,h=43):
    cen,points,dirs=geometry(p,b,c,h)
    a,d=np.radians([tilt,heading])
    co,si=math.cos(a),math.sin(a)
    u,v=math.cos(d),math.sin(d)
    d=1/co-1
    x,y,t=1+d*u*u,1+d*v*v,d*u*v
    k=(b+c)*b/p
    psi=math.atan2((k-p)*t,p*x+k*y)
    C,S=math.cos(psi),math.sin(psi)
    M=np.array([[C,-S],[S,C]])@np.array([[x,t],[t,y]])
    w=np.array([-c*M[0,1], b*(M[1,1]-M[0,0]),0.])
    R=np.array([[1-(1-co)*u*u,-(1-co)*u*v,si*u],[-(1-co)*u*v,1-(1-co)*v*v,si*v],[-si*u,-si*v,co]])@np.array([[C,S,0],[-S,C,0],[0,0,1]])
    rel=points-cen
    delta=rel[:,:2]@(M-np.eye(2)).T+w[:2]
    travel=np.sum(delta*dirs[:,:2],axis=1)
    O=cen+Z*lift-R@(cen+w)
    disp=(points+travel[:,None]*dirs)@R.T+O-points
    assert np.max(abs(disp[:,:2])) < 1e-6
    # Pin fixed to printed fork on Y. Housing can rotate about the moving X line.
    N=np.cross(Z,dirs)
    f=dirs@R.T
    ph=np.sum(f*N,axis=1)
    y=N-f*ph[:,None];y/=np.linalg.norm(y,axis=1)[:,None]
    q=N@R.T
    roll=np.arctan2((f*np.cross(q,y)).sum(1),(y*q).sum(1))
    return R,O,disp[:,2],travel,np.degrees(roll),np.degrees(np.arcsin(ph))
