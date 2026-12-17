exec(open('check.py').read().split('def testfixed')[0])
os.chdir('../Close')
L=group()
for k in (1,2):
 a=merge([asmesh(g) for n,g,c in L[k]])
 m=wrap(a)
 zlist=[]
 for z in range(-135,166):
  setat(m,np.eye(3),[0.,0.,z])
  if hit(m,obj):
   if not zlist:
    result=fcl.CollisionResult()
    fcl.collide(m,obj,fcl.CollisionRequest(num_max_contacts=6,enable_contact=True),result)
    print(k,z,'first',np.round([q.pos+np.array([195,155.8,137.55]) for q in result.contacts],2),flush=True)
   zlist.append(z)
 print(k,zlist[:1],zlist[-1:])
 v=a.vertices.copy()[:,:2]
 v[:,0]=195-np.abs(v[:,0]);v[:,1]+=155.8
 # Bounding max including all triangles crossing right edge
 for x in (10,15,20,25,27,28,29,30,31,32,33,34,35,36,37,38,40,42,44,45):
  pts=v[a.edges];r=pts[((pts[:,0,0]>x)!=(pts[:,1,0]>x))]
  y=max(v[v[:,0]<=x,1].max(),np.max(r[:,0,1]+(x-r[:,0,0])*(r[:,1,1]-r[:,0,1])/(r[:,1,0]-r[:,0,0])))
  print(x,y)
