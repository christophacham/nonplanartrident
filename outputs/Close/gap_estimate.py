import numpy as np
from numpy.polynomial.legendre import leggauss
mu=4*np.pi*1e-7
def estimate(gap,x0=19.25,dimensions=(80,10,3),Br=1.3,n=12,verify=False):
    r=6.
    l,w,h=dimensions
    xa,xb=-x0,l-x0; ya,yb=-w/2,w/2
    X,Y,W=[],[],[]
    # quadrature on the two pole faces, units mm.
    xx,wx=leggauss(n);yy,wy=leggauss(n)
    for a,b in zip(np.arange(xa,xb,5),np.minimum(np.arange(xa,xb,5)+5,xb)):
        x,y=np.meshgrid(a+(b-a)*(xx+1)/2,w*yy/2)
        X.extend(x.ravel()); Y.extend(y.ravel()); W.extend((np.outer(wy,wx)*(b-a)*w/4).ravel())
    x,y,q=np.array(X),np.array(Y),np.array(W)*Br*1e-6/mu
    x=np.r_[x,x];y=np.r_[y,y];q=np.r_[q,-q];z=np.r_[np.full(len(X),-r-gap),np.full(len(X),-r-gap-h)]
    def Bz(x,y,z):
        B=0
        for zz,sign in [(-r-gap,1),(-r-gap-h,-1)]:
            for X,i in [(xa,-1),(xb,1)]:
                for Y,j in [(ya,-1),(yb,1)]:
                    a,b,d=X-x,Y-y,z-zz
                    B+=sign*i*j*np.arctan2(a*b,d*np.sqrt(a*a+b*b+d*d))*Br/(4*np.pi)
        return B
    # Neutral high-permeability sphere. Each external charge creates a Kelvin image
    # plus a balancing charge at the centre. Compute the interaction with the free field.
    D=np.sqrt(x*x+y*y+z*z); K=(r/D)**2; Q=-q*r/D
    f=np.sum(Q*(Bz(x*K,y*K,z*K)-Bz(0,0,0)))
    if verify:
        # Independent surface stress (bn calculated by differentiation of the spherical Green function)
        t,v=leggauss(60)
        f2=flux=peak=0
        for phi in np.arange(48)*2*np.pi/48:
            a,b,c=np.sqrt(1-t*t)*np.cos(phi),np.sqrt(1-t*t)*np.sin(phi),t
            R2=(r*a[:,None]-x)**2+(r*b[:,None]-y)**2+(r*c[:,None]-z)**2
            Bn=(np.sum(q*(r*r-D**2)/r/R2**1.5,axis=1)-np.sum(Q)/r**2)*mu*1e6/(4*np.pi)
            area=(r*.001)**2*v*2*np.pi/48
            f2+=np.sum(c*area*Bn**2/(2*mu)); flux+=np.sum(Bn*area);peak=max(peak,np.max(np.abs(Bn)))
        print('image, stress, net flux, peak field, centre field', f, f2, flux, peak, Bz(0,0,0))
    return -f
