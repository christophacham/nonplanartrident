from common import *
z=19.445
Y=-15.688
seat=Y-5.
axis=16.135
def cyl(x,r,y1,y2,h=z):
 return cq.Solid.makeCylinder(r,y2-y1,(x,y1,h),(0,1,0))
def cub(x0,x1,y0,y1,z0,z1):
 return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,(x0,y0,z0))
def relief(s):
 # keep the original tangent mouth, make room toward the center
 return cyl(axis*s,2.985,-31.,seat+.20)
def collar(s):
 x=axis*s
 offset=0.10*s
 # seat face, inboard web, and stepped pilot
 boss=cyl(x,2.78,seat,Y-1.48)
 foot=cyl(x+offset,2.725,Y-1.53,Y)
 shoulder=cyl(x,3.34,seat,-17.125).intersect(cub(min(10*s,(axis-.55)*s),max(10*s,(axis-.55)*s),seat-.2,-17,16.09,22.73))
 whole=boss.fuse(foot,shoulder).clean().Solids()[0]
 pilot=cyl(x,1.73,seat-1,Y+1)
 return whole.cut(pilot).clean().Solids()[0]
def screw(s):
 g=current(2 if s>0 else 6)
 b=box(g).reshape(3,2)
 dx=axis*s-b[0].mean();dz=z-b[2].mean()
 ny=seat+(-0.00001)-(b[1,0]+3)
 a=g.translate((dx,ny,dz))
 # move the shaft with its chamfer back 5 mm
 q=cub(-23,23,seat-5,seat+2,14,25)
 head=a.intersect(q)
 shaft=a.cut(q).translate((0,5,0))
 stem=cyl(axis*s,1.5,seat+1.9,seat+7.1)
 return head.fuse(stem,shaft,tol=.000005).clean().Solids()[0]
def assem(a,path,title,colors):
 assembly=cq.Assembly(name=title)
 for ob,name,c in zip(a,colors[0],colors[1]):
  assembly.add(ob,name=name,color=cq.Color(*[int(c[i:i+2],16)/255 for i in [0,2,4]]))
 assembly.export(str(path),mode='fused' if len(a)==1 else 'default')
def make():
 g=cover();sol=g.cut(*[relief(s) for s in [-1,1]]).fuse(*[collar(s) for s in [-1,1]]).clean()
 print('solid',sol.isValid(),len(sol.Solids()),sol.Volume()-g.Volume(),len(sol.Faces()),flush=True)
 assert sol.isValid() and len(sol.Solids())==1
 assem([sol],out/'DD15 - captive front cover.step','DD15 cover',(['Nonplanar 4010 cover'],['dd6746']))
 for s in [-1,1]:
  m=mk(37 if s>0 else 36)
  a=screw(s);b=collar(s)
  print('screw',s,'vol',a.Volume(),a.isValid(),box(a),len(a.Faces()))
  assert a.isValid() and a.Volume()>340
  print('cover-screw',sol.intersect(a).Volume(),'dist',sol.distance(a),'carriage-screw',current(26).intersect(a).Volume(),'dist',current(26).distance(a),'reach',box(a)[3]-14.60)
  for k in [b,a]:
   m1=mesh(k);v=M(m1)^M(m)
   print('duct',v.volume(),v.bounding_box())
  cm=tm.collision.CollisionManager();cm.add_object('duct',m)
  for k in [a,b,b.intersect(cub(-25,25,-28,-15.95,10,30))]:
   D,dat=cm.min_distance_single(mesh(k),return_data=True)
   print('duct gap',D,dat.point('duct').round(4))
  print('fan gap',b.distance(current(3 if s>0 else 7)),b.distance(current(1)))
  a.exportBrep(f's{s}.brep');b.exportBrep(f'c{s}.brep')
  print('bearing',a.intersect(b).Volume(),a.distance(b))
 assem([screw(-1),screw(1)],out/'DD15 - lower screws.step','DD15 M3x40 pair',(['M3x40 left','M3x40 right'],['a9b6c2','a9b6c2']))
if __name__=='__main__':make()
