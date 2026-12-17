from hardwarecheck import *
new=front+rear
def cyl(r,hi,lo,x,y):
 return cq.Solid.makeCylinder(r,hi-lo,(x,y,lo))
def lip(x,y,r=6):
 return cq.Solid.makeCone(r-1,r,1,(x,y,-509))
def meshfit():
 for file in Path('.').glob('near_*stl'):
  m=tr.load(file)
  print(file, m.bounds, m.is_volume)
  cm=tr.collision.CollisionManager();cm.add_object('part',m)
  for x,y in rear:
   c1=tr.creation.cylinder(radius=6,segment=np.array([[x,y,-509.03],[x,y,-507.98]]),sections=72)
   print('pad',x,y,'collides',cm.in_collision_single(c1),'gap',cm.min_distance_single(c1))
 for tag,zname in [('elec','R2 direct 6020 hardware.zip'),('body','R2 direct integral skirts.zip')]:
  z=zipfile.ZipFile(Path.home()/'Downloads'/zname)
  mins=[999]*6;names=['']*6
  for name in z.namelist():
   p=tr.load(io.BytesIO(z.read(name)),file_type='stl')
   L,H=p.bounds
   if H[2]<-554 or L[2]>-498:continue
   locs=[j for j,(x,y) in enumerate(new) if all(H>[x-20,y-20,-554]) and all(L<[x+20,y+20,-497])]
   if locs:
    print(tag,name,p.bounds.round(1).flatten(),locs,flush=True)
    if tag=='elec':
     cm=tr.collision.CollisionManager();cm.add_object('a',p)
     for j in locs:
      x,y=new[j]
      d=cm.min_distance_single(tr.creation.cylinder(radius=6,segment=[[x,y,-509],[x,y,-508]],sections=72))
      if d<mins[j]:mins[j]=d;names[j]=name
  print('closest',tag,list(zip(mins,names)),flush=True)
if __name__=='__main__':meshfit()
