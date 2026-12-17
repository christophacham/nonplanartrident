from pathlib import Path
s=Path('reach.py').read_text()
s=s.replace('M=mat(53)','M=mat(81)').replace('len(M),5','len(M),7')
i=s.index('  v=np.diff(u,axis=0)');j=s.index('  gp=np.zeros_like(p)',i)
s=s[:i]+'''  v=np.diff(np.vstack((unit,u,-Z)),axis=0)
  vn=np.sqrt((v*v).sum(1)+1.e-12)
  dd=np.r_[0,ell,0]
  bend=vn*R-(dd[1:]+dd[:-1])/2
  err=np.maximum(0,bend)
  energy+=1800*(vn@vn)+960*(err@err)
  gu=v*(3600+1920*R*err/vn)[:,None]
  bu=gu[:-1]-gu[1:]
  g+=(bu-u*(bu*u).sum(1)[:,None])/ell[:,None]
  g-=960*(err[:-1]+err[1:])[:,None]*u
''' +s[j:]
i=s.index('  lim=np.clip');j=s.index('  # keep the return',i)
s=s[:i]+'''  low=np.tile(np.array([-386.,22.,-107.]),(len(p),1))
  high=np.array([-23.,384.,-34.])
  low[-15:,2]=np.linspace(-110,-177,15)
  er=np.minimum(p-low,0)+np.maximum(p-high,0)
  energy+=200*(er*er).sum()
  gp+=400*er
  # top rails. rounded keepout where the tube can pass underneath the rail
  dz=np.maximum(-p[:,2]-40,0)
  for dim,sign,where in [(0,1,-380),(1,-1,380)]:
   d0=np.maximum((p[:,dim]-where)*sign,0)
   rr=np.sqrt(d0*d0+dz*dz+1.e-8)
   er=np.maximum(0,12.75-rr)
   energy+=190*(er@er)
   gp[:,dim]-=380*er/rr*d0*sign
   gp[:,2]+=380*er/rr*dz
''' +s[j:]
s=s.replace('dist[:5]=0','dist[:7]=0').replace('64-rr','66-rr').replace('maxit=380','maxit=600').replace('1,round(.76*maxit)','1,round(.7*maxit)').replace('(27,round(.24*maxit))','(95,round(.3*maxit))')
Path('reach2.py').write_text(s)
