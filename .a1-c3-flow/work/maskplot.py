import numpy as np,matplotlib,sys;matplotlib.use('Agg');import matplotlib.pyplot as plt,trimesh as tm
case=sys.argv[1];d=np.load(f'run/{case}/mesh.npz');x,y,z,fl=d['x'],d['y'],d['z'],d['fluid']
G='geometry/cones/A1 mini - Clearance cones parts - ';TIP=np.array([30.624,99.799,263.2])
c3=tm.load(G+'C3 sock - Purple C3 v3.stl');c3.apply_translation(-TIP)
mid=lambda a:.5*(a[1:]+a[:-1])
fig,axs=plt.subplots(2,2,figsize=(16,12))
for ax,(nrm,val) in zip(axs.flat,[(0,0.),(1,0.),(0,-15.),(0,12.)]):
    e=[x,y,z][nrm];i=np.searchsorted(e,val)-1
    sl=fl.take(i,axis=nrm); o=[a for k,a in enumerate((x,y,z)) if k!=nrm]
    ax.pcolormesh(o[0],o[1],(~sl).T,cmap='Greys',vmin=0,vmax=2,shading='flat')
    n=[0,0,0];n[nrm]=1;org=[0,0,0];org[nrm]=val
    s=c3.section(n,org)
    if s is not None:
        for e2 in s.discrete:
            pts=np.delete(e2,nrm,axis=1);ax.plot(pts[:,0],pts[:,1],'m-',lw=.6)
    ax.set_aspect('equal');ax.set_ylim(-1,38);ax.set_title(f'{"XYZ"[nrm]}={val}')
    ax.set_xlim(-40,32)
plt.tight_layout();plt.savefig(f'work/mask_{case}.png',dpi=100)
