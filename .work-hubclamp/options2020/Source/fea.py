"""mm, N, MPa. Linear isotropic comparison of local components using Gmsh and SciPy."""
import sys,os,numpy as np, gmsh, time,json
import scipy.sparse as sp
import scipy.sparse.linalg as la
from pathlib import Path
here=Path(__file__).resolve().parent.parent
src=here/'Checks'
def mesh(name,h):
    gmsh.initialize(); opt=gmsh.option.setNumber;opt('General.Terminal',0);opt('General.NumThreads',1)
    o=gmsh.model.occ;o.importShapes(str(src/(name+'.step')));o.synchronize()
    assert len(gmsh.model.getEntities(3))==1
    opt('Mesh.MeshSizeMax',h);opt('Mesh.MeshSizeMin',.19*h)
    opt('Mesh.MeshSizeFromCurvature',14);opt('Mesh.MeshSizeExtendFromBoundary',0)
    opt('Mesh.Algorithm3D',1);opt('Mesh.OptimizeThreshold',0.45)
    gmsh.model.mesh.generate(3)
    tags,p,_=gmsh.model.mesh.getNodes()
    lookup=np.full(int(tags.max())+1,-1,int);lookup[tags]=np.arange(len(tags))
    t=lookup[gmsh.model.mesh.getElementsByType(4)[1].reshape(-1,4)]
    tris=lookup[gmsh.model.mesh.getElementsByType(2)[1].reshape(-1,3)]
    p=p.reshape(-1,3)
    assert len(np.unique(t))==len(p) and t.min()==0
    gmsh.finalize()
    return p,t,tris
def mat(p,t,E,nu):
    vol=[];gr=[];mats=[]
    mu=E/2/(1+nu);lm=E*nu/(1+nu)/(1-2*nu)
    K=None
    for q in np.array_split(t,1+len(t)//52000):
        v=p[q];A=v[:,1:]-v[:,0:1];d=np.linalg.inv(A).transpose(0,2,1);g=np.concatenate((-d.sum(1,keepdims=True),d),axis=1)
        w=abs(np.linalg.det(A))/6
        b=mu*np.einsum('bij,bkj,ac->biakc',g,g,np.eye(3))+lm*np.einsum('bia,bkc->biakc',g,g)+mu*np.einsum('bic,bka->biakc',g,g)
        ind=(q[:,:,None]*3+np.arange(3)).reshape(-1,12)
        val=sp.coo_matrix(((w[:,None]*b.reshape(len(q),144)).ravel(),(np.repeat(ind,12,axis=1).ravel(),np.tile(ind,12).ravel())),shape=(p.size,p.size)).tocsr()
        K=val if K is None else K+val;vol.append(w);gr.append(g)
    return K,np.concatenate(vol),np.concatenate(gr),mu,lm
def calc(name,h,case):
    start=time.time()
    p,t,b=mesh(name,h);front=name.startswith('front')
    x,y,z=p.T;F=np.zeros_like(p);fix=np.zeros(p.shape,dtype=bool)
    tris=p[b];mid=tris.mean(1);a,c,d=mid.T;area=np.linalg.norm(np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0]),axis=1)/2
    def apply(sel,load):
        w=area[sel];assert len(w)>0
        print('loaded mm2',w.sum().round(3),'centre',np.average(mid[sel],axis=0,weights=w).round(2),load,flush=True)
        np.add.at(F,b[sel].ravel(),(np.repeat(w/(3*w.sum()),3)[:,None]*np.array(load)))
    E,nu=68900.,.33
    if name not in ('Bar','Square85','Round90'):raise ValueError(name)
    nu=.33;E=68900.
    if name=="Round90":
        fix[(y<0)&(abs(z)<1e-4)&(np.minimum((abs(x)-20.40)**2+(y+14.45)**2,(abs(x)-31.82)**2+(y+22.54)**2)<5.5**2)]=True
    else:fix[(y<0)&(abs(z)<1e-4)&(np.minimum((abs(x)-21.22)**2+(y+15.03)**2,(abs(x)-43.25)**2+(y+30.64)**2)<5.5**2)]=True
    P,Q=[(abs(d-10)<1e-5)&(a**2+(c-sy)**2<5.5**2) for sy in (25,(41 if name=='Square85' else 39))]
    ya,yb=[np.average(c[mask],weights=area[mask])for mask in (P,Q)]
    f1=100*(100-yb)/(yb-ya)
    apply(P,[0,0,f1]); apply(Q,[0,0,-100-f1])
    print('F',F.sum(0),'M',np.cross(p,F).sum(0))
    print('mesh',name,h,len(p),len(t),flush=True)
    K,w,g,mu,lm=mat(p,t,E,nu)
    free=(~fix).ravel();f=F.ravel()[free];M=K[free,:][:,free].tocsr();u=np.zeros_like(p)
    if len(f)<11000:
        ans=la.spsolve(M,f,permc_spec='MMD_AT_PLUS_A')
    else:
        import pyamg
        q=(p-p.mean(axis=0))/np.ptp(p,axis=0).max()
        R=np.hstack((np.tile(np.eye(3),(len(p),1)),np.cross(np.eye(3)[None,:,:],q[:,None,:]).reshape(-1,3)))[free]
        ml=pyamg.smoothed_aggregation_solver(M,B=R,symmetry='symmetric',strength=('symmetric',{'theta':0.001}),smooth=('energy',{'degree':2}))
        ans,flag=la.cg(M,f,M=ml.aspreconditioner(),rtol=2e-8,maxiter=650);assert flag==0,flag
    u.ravel()[free]=ans
    grad=np.einsum('tki,tkj->tij',u[t],g)
    sig=mu*(grad+grad.transpose(0,2,1))+lm*np.trace(grad,axis1=1,axis2=2)[:,None,None]*np.eye(3)
    deviator=sig-np.trace(sig,axis1=1,axis2=2)[:,None,None]/3*np.eye(3)
    vm=np.sqrt(1.5*(deviator**2).sum((1,2)))
    mag=np.linalg.norm(u,axis=1);center=p[t].mean(1)
    order=np.argsort(vm);wc=np.cumsum(w[order]);pct=lambda v:vm[order[np.searchsorted(wc,v*wc[-1])]]
    res=(K@u.ravel()-F.ravel()).reshape(-1,3);rel=float(np.linalg.norm(res[~fix])/np.linalg.norm(f))
    assert rel<1e-5
    row=dict(part=name,case=case,mesh_mm=h,E_MPa=E,nu=nu,nodes=len(p),tets=len(t),volume_mm3=w.sum(),max_mm=mag.max(),work_Nmm=(u*F).sum(),vm99_MPa=pct(.99),vm999_MPa=pct(.999),peak_MPa=vm.max(),hotspot_mm=center[vm.argmax()].round(3).tolist(),residual=rel)
    print(row,'seconds',round(time.time()-start,2),flush=True)
    key=f'{name}-{case}-{h}'
    (src/(key+'.json')).write_text(json.dumps(row))
    np.savez_compressed(key+'.npz',p=p,t=t,b=b,vm=vm,u=u,fix=fix,F=F)
if __name__=='__main__':calc(sys.argv[1],float(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else 'base')
