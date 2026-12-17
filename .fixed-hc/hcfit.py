from chfit import *
if __name__=='__main__':
 a=hc(13,0,0)
 print('type',set(f.geomType()for f in a.Faces()),len(a.Faces()))
 print('hc -2.2')
 pairs({i:hc(i)for i in range(20)},{j:cand(j)for j in [0,1,4,90,100,101]})
 for k in [4,26,56]:
  for z in {4:[47,53,59,64,68.6,71.1,75],56:[68,70,74,77],26:[56.5,71]}[k]:
   m=mesh(q(k));v=tm.intersections.mesh_plane(m,[0,0,1],[0,0,z]).reshape(-1,3);print(k,z,np.round([v.min(0),v.max(0)],2).ravel())
