from scene39 import *
from PIL import Image,ImageDraw,ImageFont
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
dest=out
exec('def view('+ (here.parent/'.working-dock/render.py').read_text().split('def view(')[1].split('def plate(')[0].replace('p.SetAmbient(.31)','p.SetAmbient(.28)'))
def norm(a):
 m=mesh(a,.01)
 if hasattr(tm.graph,'smooth_shade'):return tm.graph.smooth_shade(m,angle=.58)
 return m
def vf(items,eye,center,height,dim):
 return view({(str(j),c):norm(m) for j,(n,m,c) in enumerate(items)},eye,np.array(center),height,dim,2)
ff,mm,dd=bodies()
def assembly(h):return ff+[(n,m.translate(tuple(slide(h))),c)for n,m,c in mm]+[(n,m,c)for _,n,m,c in springpieces(h)]
def font(sz,b='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+b+'.ttf',sz)
im=Image.new('RGB',(1656,1060),'#f9fafb')
d=ImageDraw.Draw(im);ink='#183446';mute='#435f6f';teal='#066c6a'
def text(x,y,s,sz=24,c=ink,style='SemiBold',a='la'):d.text((x,y),s,font=font(sz,style),fill=c,anchor=a)
text(29,17,'TRIDENT   /   39     •     SPRING RETURN',21,mute,'Bold')
text(29,58,'Passive dock for the existing toolhead',41)
text(1627,66,'ESS 3688     /     5 × 20 mm',29,teal,'Bold','ra')
for j,(h,lab,sp,ft) in enumerate([(11,'Parked','21.21 mm','1.06 N'),(0,'Pin down','36.77 mm','2.45 N')]):
 x=30+495*j
 im.paste(vf(assembly(h),[-.33,1,.23],[21,14,116],86,(480,666)),(x,141))
 text(x,826,lab,32)
 text(x,888,sp+' between studs',24,mute,'Regular')
 text(x,929,ft+' nominal tension',25,teal)
parts39=[]
for n,v,c in ff:
 if n=='spring stud':parts39.append((n,v.translate((0,23,0)),'526576'))
 if n=='fixed spring insert M3':parts39.append((n,v,brass))
 if n.startswith('Stationary spring spacer'):parts39.append((n,v.translate((0,4 if n.endswith('1') else 15,0)),'C59041'))
parts39.append(('anchor',post().intersect(box((28,7,131),(40,16,142))),gph))
parts39.append(('eye',springpieces(0)[0][2].translate((0,9.5,0)),'98ACB8'))
x=1020
im.paste(vf(parts39,[1,-.33,.43],[33.,25.75,136.4],25.5,(606,395)),(x,141))
text(x,551,'Spring anchor',30)
text(x,609,'Slide the parts onto each screw',23,mute,'Regular')
text(x,645,'from the head toward the insert.',23,mute,'Regular')
text(x,702,'Spacer   →   eye   →   spacer',30,teal)
text(x,780,'Use the same stack at both ends.',23,ink)
text(x,820,'Each 2.60 mm spacer centers the eye.',23,mute,'Regular')
text(x,858,'Both eyes should pivot freely without',23,mute,'Regular')
text(x,895,'rubbing the printed arms.',23,mute,'Regular')
d.line([(29,993),(1627,993)],fill='#ccdae2',width=2)
text(29,1008,'Stud spacing runs from center to center. Spring tension uses the inside hook length over Ø4 mm shoulders.',21,mute,'Regular')
im.save(dest/'Spring assembly.png');im.thumbnail((973,670));im.save(here/'bench.png')
