from design import *
pieces=[]
for i in [13,18,5,6,19,8,*[a for a in range(20) if a not in (13,18,5,6,19,8)]]:
 p=Path(f'heatcore/H{i}.stl')
 if not p.exists():
  g=tr(rd(f'heatcore/H{i}'),-95.98594,-8,25.4)
  g.exportStl(str(p),tolerance=.006,angularTolerance=.1,relative=False)
 m=tm.load(p)
 pieces.append((i,m))
 s=m.vertices; r=np.hypot(s[:,0],s[:,1]);t=np.where((r>.7501)&(s[:,2]>.001),np.degrees(np.arctan2(s[:,2],r-.75)),90);print(i,'cone',t.min(),s[t.argmin()],flush=True)
 for h in {13:[64.5,62.4],5:[60.4,56.5],18:[56.65,55.9,54.6,52,50,46],19:[3,8],6:[.02]}.get(i,[]):
  print(i,h,'; '.join(str(np.round(a,3)) for a in sections(m,h))[:345],flush=True)
a=tm.collision.CollisionManager()
for i,m in pieces:a.add_object(str(i),m)
for k in ['stock10','../flush','stock32','stock33','duct33','duct34','../s-1','../s1']:
 b=view(k);print(k,a.min_distance_single(b,return_name=True),a.in_collision_single(b,return_names=True),flush=True)
