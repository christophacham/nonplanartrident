s=open('../Simple/fe.py').read()
s=s.replace("stock='ref/' in prefix","stock=False")
s=s.replace('# attachment face at guide carriage and nut flange','''from simple import HALF,ZROD,RSEAT,SCALE,ZMAG
old='prior' in prefix
if old:HALF=5.;ZROD=-sqrt(7.5**2-HALF**2)
# attachment face at guide carriage and nut flange''')
p=s.index(' if stock:\n  use=')
q=s.index(' U=np.zeros_like(F)',p)
s=s[:p]+''' # The two rod forces act along the ball-to-rod centre lines.
 # Force each bearing patch into the outer arc of its printed seat.
 for sign in (-1,1):
  points=w[:,:,1:]-np.array([sign*HALF*SCALE,ZROD*SCALE] if not old else [sign*HALF,ZROD+.05])
  axis=np.array([sign*HALF,ZROD])/7.5
  arc=(np.max(abs(np.linalg.norm(points,axis=2)-RSEAT),axis=1)<.002)
  use=arc & (abs(xx-pos)<5)&(points.mean(axis=1)@axis>1.14)
  print("seat",sign,"area",v[use].sum(),flush=True)
  assert use.sum()>3
  for j in np.flatnonzero(use):
   for node in fac[:,j]:
    F[basis.nodal_dofs[1:,node]]+=axis*(5./-axis[1])*v[j]/v[use].sum()
 assert abs(F[basis.nodal_dofs[2]].sum()+30)<1e-7
 assert abs(F[basis.nodal_dofs[1]].sum())<1e-7
''' + s[q:]
s=s.replace("defl=U[basis.nodal_dofs];tip=F@U/30","""defl=U[basis.nodal_dofs];tip=F@U/30
 vert=F[basis.nodal_dofs[2]]@defl[2]/30
 lip=(abs(x-pos)<=6)&(abs(y)<5.3)&(abs(z-ZMAG)<.003)
 print('Seat vertical only',vert,'equivalent drop incl. spread',tip,'max loss of gap',tip+(defl[2,lip].max() if not old else 0),flush=True)""").replace('vertical_compliance_mm_at_30N','equivalent_ball_drop_mm_at_30N')
open('fe.py','w').write(s)
s=open('../Simple/export.py').read()
s=s.replace("NP250 - Simple slides","NP250 - Open magnet").replace("Simple slides","Open magnet").replace("test=one(leaf().intersect(box(51,89,-19,19,-24,11)))","""# Gauge long enough for both rods and a real magnet, with a flat floor.
 test=one(leaf().intersect(box(-25,TIP+1,-19,19,-14.,11)))
 step(test,'Parts/Bench gauge')""").replace("Optional cap gauge","Bench gauge")
open('export.py','w').write(s)
