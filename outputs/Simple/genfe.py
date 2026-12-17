s=open('../Compact/runfe.py').read()
p,q=s.index('if k==2:'),s.index("print('clamped'")
s=s[:p]+'''stock='ref/' in prefix
if stock:
 if k==2:
  rail=on(x,-20)&(abs(y)<10.1)&(z>=-279.9)&(z<=-245)
  nut=on(z,-276.9)&(np.hypot(x,y+32)<11.61)
 else:
  rail=on(y,20)&(abs(x-390)<10.1)&(z>=160.9)&(z<=195)
  nut=on(z,191.885)&(np.hypot(x-358,y-36)<11.61)
else:
 from simple import ZSHIFT
 z=z-ZSHIFT[k]
 if k==2:
  rail=on(x,-94.2)&(abs(y)<10.01)&(z>=16.4)&(z<=54)
  nut=on(z,16.4)&(np.hypot(x+74.302,y-.1)<=11.02)
 else:
  d=x*np.sin(radians(TH[k]))+y*np.cos(radians(TH[k]))
  rail=on(d,-50.8)&(z>21.39)&(z<51.31)
  nut=on(z,20.4)&(np.hypot(x+57.515,y-[-6.81,6.81][k])<=11.02)
'''+s[q:]
s=s.replace("permc_spec='COLAMD'","permc_spec='MMD_AT_PLUS_A'").replace('for pos in (','for pos in [0.] if stock else (')
p,q=s.index(' for sign'),s.index(' U=np.zeros_like')
s=s[:p]+''' if stock:
  use=(np.abs(zz+269.5)<.001)&(np.hypot(xx,yy+57)<5.1) if k==2 else (np.abs(zz-184.485)<.001)&(np.hypot(xx-386.5,yy-42)<5.1)
  groups=[use]
 else:groups=[(abs(xx-pos)<5)&(abs(yy-sign*5)<1.29)&(zz<-6.29)&(zz>-7.12) for sign in [-1,1]]
 for use in groups:
  print("load area",v[use].sum())
  assert use.sum()>2
  for j in np.flatnonzero(use):
   for node in fac[:,j]:F[basis.nodal_dofs[2,node]]+=(-10. if not stock or k==2 else 10.)*v[j]/v[use].sum()/len(groups)
 assert abs(abs(F.sum())-30)<1.e-8
'''+s[q:]
open('fe.py','w').write(s)
