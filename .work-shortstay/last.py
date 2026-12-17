from check import *
from route import active
from stay import compact,fork,band
from routing import newpath
from parts import bb
from forks import overlap
groups1=list(groups('lift'))
leads=[(n,col,m,'lead',g)for n,g,col,m in active() if m=='bed']
for name,col,m,l,g in leads:
 if name.startswith('MZ'):
  print(name,g.isValid(),g.Volume(),flush=True)
  filt=cm([item for item in groups1+leads if item[2]=='bed' and name!=item[0]])
  print('clashes',filt.in_collision_single(tri(g),return_names=True),flush=True)
g=compact()
for y in (244.5,272.):
 for deg in [0,5,10]:
  tool=cq.Solid.makeCylinder(1.75,70,(-214.75,y,-321),(-1.,0,-np.tan(np.radians(deg))))
  test=cm([item for item in groups1+leads if item[2]=='bed' and not item[0].startswith('Stay M5')])
  print('driver',y,deg,test.in_collision_single(tri(tool),return_names=True),flush=True)
print('tie',band().distance(fork()),'fork',fork().isValid(),flush=True)
for n,g,c,m in active():
 if m!='bed':continue
 if n.startswith('MZ'):print('wire',n,compact().distance(g),flush=True)
