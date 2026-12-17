from pathlib import Path
s=Path('../Compact/runfe.py').read_text().replace('from geometry import *','from pivot import *').replace('1800.,.35','69000.,.33')
s=s[:s.index('if k==2:')]+'''rail=on(y,BLOC[k,1])&(abs(x-BLOC[k,0])<=10.001)&(abs(z-ZB)<15)
nut=on(z,ZB-(19.95 if k==2 else 15.95))&(np.hypot(x-NUT[k,0],y-NUT[k,1])<=11.01)
'''+s[s.index("print('clamped'"):]
s=s[:s.index('results=[]')]+'''# Equivalent distributed socket load. Fit a moment-free load at the pivot centre using nodal forces.
sel=(np.abs(np.sqrt((x-P[k,0])**2+(y-P[k,1])**2+z*z)-8.04)<.003)&(z<=.00001)
u=m.p[:,sel]-np.r_[P[k],0][:,None]
J=np.eye(3)
B=np.vstack([np.tile(J,(1,u.shape[1])),np.hstack([np.cross(l,J).T for l in u.T])])
tr=B.T@np.linalg.solve(B@B.T,np.eye(6)[:,:3])
print('socket nodes',len(u.T))
F=np.zeros((basis.N,3));F[basis.nodal_dofs[:,sel].T.ravel()]=tr
U=F*0
U[I]=solver.solve(F[I])
U[I]+=solver.solve((F-A@U)[I])
assert np.max(abs((A@U-F)[I]))<1.e-6
H=F.T@U
print('compliance',H)
for kg in (18,36):
 data=np.loadtxt('load%d.csv'%kg,delimiter=',',skiprows=1)
 Q=-data[:,14+k*3:17+k*3]
 R=Q@H.T
 j=np.argmax(np.linalg.norm(R,axis=1))
 disp=U@Q[j];defl=disp[basis.nodal_dofs]
 stress=linear_stress(*lame_parameters(69000.,.33))(sym_grad(basis.interpolate(disp))).mean(axis=-1)
 vm=np.sqrt(1.5*np.sum(stress**2,axis=(0,1))-.5*np.trace(stress,axis1=0,axis2=1)**2)
 C=m.p[:,m.t].mean(axis=1);Vm=basis.dx.sum(axis=1)
 idx=np.argsort(vm);p99=vm[idx[np.searchsorted(np.cumsum(Vm[idx]),Vm.sum()*.999)]]
 print('arm',k,kg,'pose',data[j,:2],Q[j],'vector deflection',R[j],'magnitude',np.linalg.norm(R[j]),'worst vertical',abs(R[:,2]).max(),'p999',p99,'local',vm.max(),'pos',C[:,np.argmax(vm)],flush=True)
 if kg==36: np.savez_compressed(prefix+'.npz',p=m.p,t=m.t,disp=defl,vm=vm,C=C,H=H)
'''
Path('armFE.py').write_text(s)
