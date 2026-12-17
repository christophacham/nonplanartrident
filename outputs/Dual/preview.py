from plots import *
from installed import *
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
# Visible cut taken directly from the finished solid in the plane 19 mm off its back
W,H=1880,1140
paper='#F5F7F7';navy='#122d3c';green='#007970';grey='#425a6b';turq='#087f86';gold='#f6c775'
im=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(im)
def label(x,y,t,size,c=navy,b=True,anchor='lm'):
 d.text((x,y),t,font=font(size,b),fill=c,anchor=anchor)
def dim(x,y,w,t):
 d.line((x,y,x+w,y),fill=green,width=2)
 for dx in (x,x+w):d.line((dx,y-10,dx,y+10),fill=green,width=3)
 a=(x*2+w)//2
 d.rectangle([a-104,y-21,a+104,y+21],fill=paper)
 label(a,y,t,26,green,True,'mm')
d.rectangle((0,0,W,125),fill=navy)
label(53,61,'Twin 12032',52,'#ffffff')
label(414,65,'One-piece side cooling',33,'#8fdfdb')
label(W-52,64,'TRIDENT 250     /     V30',25,'#f1f5f9',True,'rm')
h,f=[g for n,g,c in parts()]
screws=fasteners();hard=[(x,'#a2adb7') for x in screws]
# lighting adjusted to retain face and rim contrast
items=[(h,'#168791'),(f,'#2e3949'),*hard]
r=render(items,(810,-378,336),(5,1,148),166,675,829,bg=paper)
im.paste(r,(10,171));label(59,173,'01   /   Complete module',28,green)
label(59,1027,'Use the same print on both rails.',26)
label(59,1074,'Turn the second one 180° so both intakes face in.',23,grey,False)
d.line((698,166,698,1089),fill='#c8d8db',width=2)
label(753,173,'02   /   Inside the manifold',28,green)
dim(769,244,1030,'232 mm')
# Slice triangles and build filled regions from ordered segments in the CAD section
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MP
s=h.intersect(box(-10,10,-121,121,0,310))
face=max([g for g in s.Faces() if abs(g.Center().x-10)<1e-4],key=lambda g:g.Area())
print(face.Area(),len(face.Wires()),bounds(face))
import io
def section_image():
 fig=plt.figure(figsize=(10.30,4.8),dpi=200,facecolor=paper)
 ax=fig.add_axes([0,0,1,1]);ax.set_facecolor(paper);ax.set_xlim(-116.,116.);ax.set_ylim(189,297.12);ax.axis('off')
 ax.add_patch(plt.Rectangle((-72,189),144,3,color=paper))
 for g in [face.outerWire()]+face.innerWires():
  pts=np.array([p.toTuple()[1:] for p in g.sample(.022)[0]])
  ax.fill(pts[:,0],pts[:,1],color=turq if g.isSame(face.outerWire()) else paper,edgecolor=None,lw=0)
 ax.add_patch(plt.Rectangle((6.3,189),57.4,2.8,color='#df8329',lw=0))
 stream=io.BytesIO();fig.savefig(stream,dpi=200);plt.close(fig);stream.seek(0)
 return Image.open(stream).convert('RGB').resize((1030,480),Image.Resampling.LANCZOS)
im.paste(section_image(),(769,285))
label(1439,793,'Blower outlet',22,'#9f500c',True,'mm')
label(756,842,'12 air passages spread from the offset fan outlet.',29)
label(756,891,'The exit spans 226.8 mm, including the dividers. Each slot is 7 mm high.',25,grey,False)
d.rounded_rectangle((751,947,1825,1094),16,fill='#dfedee')
for i,(v,t) in enumerate([('296.6 × 232 × 43 mm','Print size, back down'),('357 g','ASA per side'),('12 h 45 min','H2S estimate per side')]):
 xx=[781,1221,1498][i];label(xx,995,v,31,navy);label(xx,1046,t,22,grey,False)
im.save('Twin ducts.png')
im.resize((1128,684),Image.Resampling.LANCZOS).save('ref/check.png')
