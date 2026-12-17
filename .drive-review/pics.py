from inspection import *
from geom import Group,black,dark,gray,steel,silver,gold,teal,red,white
from render import group,shift,render
from PIL import Image
C=solidset('cart')
R=solidset('receiver')
def get(scene,idx,move=(0,0,0),color=None):
 g=Group()
 for j in idx:
  n,b,c=scene[j]
  g.put(n,(color if color else c),b.translate(move))
 return g
def draw(n,obj,eye,pt,h,w=1410,v=940):
 d={'model':group(obj)}
 pickle.dump(({k:{c:(m.vertices.view(np.ndarray).astype('f'),m.faces.view(np.ndarray).astype('i'),m.vertex_normals.view(np.ndarray).astype('f'))for c,m in o.items()}for k,o in d.items()},eye,pt,h,(w,v)),open(n+'.gp','wb'),protocol=4)
 im=render(d,eye,pt,h,(round(w/2),round(v/2)),1,ao=False);im.save(n+'-test.png')
def front():
 g=get(C,[35,36,37,38,39,40,45])+get(R,[33,34,35,36])
 a=Group();a.Z('Filament',teal,0,0,70,.875,35)
 a.attach(g)
 draw('feed',a,[.52,.98,.52],[0,6,87],36)
 draw('explore',a,[1,-.26,.53],[0,9,87],37,1650,960)
def rear():
 a=get(C,[35,36,37,38,39,40,45])+get(R,[33,34,35,36],[0,12,0])
 g=Group();g.attach(a)
 g.Z('Filament',teal,0,0,72,.875,30)
 draw('dc',g,[1,.37,.32],[0,16,87],36,1780,994)
def see():
 a=Group();a.attach(get(C,[33,*range(35,41),46,47,48,49]))
 a.Z('Filament',teal,0,0,64,.875,49)
 draw('grip',a,[0,1,0],[0,0,88],30,1240,1200)
def mechanism():
 a=Group()
 a.attach(get(C,[33,*range(35,41),46,47,48,49]))
 a.Z('Filament',teal,0,0,64,.875,51)
 a.attach(get(C,[45]));a.attach(get(R,[33,34,35,36],[0,9,0]));a.attach(get(R,[19,20,21,22,23,24,25,26],[0,20,0]))
 draw('system',a,[1,.49,.41],[0,28,87],62,1790,1040)
def section():
 for k,dy in [('engaged',0),('paused',2.1)]:
  a=Group()
  for source,j in [(C,45),(R,33),(R,34),(R,35),(R,36)]:
   n,g,c=source[j]
   if j==34:g=g.translate((0,dy,0))
   if j==36 and dy:
    from clutch import drive_slide
    g=drive_slide(dy).cad[-1][2]
   if j in (45,33):g=g.cut(cq.Solid.makeBox(18,24,17,(-5,11,79)))
   a.put(n,c,g)
  a.Y('shaft',steel,-5,9.4,87,1.96,5.1)
  draw(k,a,[1,.06,.12],[-5,21.8,87],16.3,1560,920)
if __name__=='__main__':front();rear();see();mechanism();section()
