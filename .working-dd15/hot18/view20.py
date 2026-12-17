from catalog20 import *
from render import cad
from PIL import Image
path=Path('v20/draw')
path.mkdir(exist_ok=True)
def draw(k):
 items=[(mesh20(i),'#'+col20(i)) for i in head(k)]
 mark=(mm(ring20(k),.008,.14),'#11b9ab')
 sect=[(mesh20(i),'#'+col20(i))for i in head(k) if i in (ids20[k]+[mounted(k),front(k),'stock10']) or i.startswith(('stock32','stock33'))]
 for name,p,eye,target,v,w,h in [('front',items+[mark],(0,-450,79),(0,0,79),86,624,1250),('section',sect,(480,-98,39.5),(0,8,39.5),46.5,866,840),('close',items+[mark],(135,-480,-64),(0,0,14.5),22.5,1184,628)]:
  f=path/(k+name+'.jpg')
  if f.exists():continue
  a=Image.fromarray(cad(p,eye,target,v,w,h,True));a.save(f,quality=95,subsampling=0)
 print(k,flush=True)
for k in (sys.argv[1] if len(sys.argv)>1 else codes20):draw(k)
