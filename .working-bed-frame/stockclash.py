from travel import *
arms={k:[] for k in ['fl','fr','rear']};dut=[]
for n,c,v,t in scene():
 if n in arms:arms[n].append(tm.Trimesh(v,t,process=False))
 if n=='duct':dut.append(tm.Trimesh(v,t,process=False))
arm=[wrap(tm.util.concatenate(val))for val in arms.values()]
duct=wrap(tm.util.concatenate(dut))
for i,rail in enumerate([p(6471),p(6472),p(6471).intersect(cblock(-330,-60,57,86,-320,-290)),p(6472).intersect(cblock(-210,-180,79,290.8,-320,-290))]):
 g=wrap(mesh(rail))
 for a,d in [(0,0),(15,330),(30,220),(30,320),(30,106),(30,90)]:
  idx=0 if a==0 else 1+(a-1)*360+d
  pose1(g,R[idx],O[idx])
  vals=[]
  for k,t in enumerate(arm+[duct]):
   pose1(t,np.eye(3),[0,0,hh] if (hh:=HH[idx,k] if k<3 else 0) else [0,0,0])
   vals.append(int(fcl.collide(g,t,fcl.CollisionRequest(),fcl.CollisionResult())))
  print(i,a,d,vals)
