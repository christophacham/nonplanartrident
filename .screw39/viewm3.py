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
from math import pi
r=carriage();b=contactScrew();k=contactInsert()
steel='6E8595';metal='D49B40';red='C71826'
def trio(raiseBy=0,insertBy=0,mask=None):
 j=[('Slide',r,red),('button',b.translate((0,0,raiseBy)),steel),('insert',k.translate((0,0,insertBy)),metal)]
 if mask is not None:
  j=[(n,g.cut(mask)if n!='button' else g,col)for n,g,col in j]
 return j
def show():
 im=Image.new('RGB',(1740,973),'#f7f9fb');d=ImageDraw.Draw(im)
 ink='#102b3a';mute='#495e6e'
 def write(x,y,t,sz=26,col=ink,b='SemiBold',an='la'):
  d.text((x,y),t,font=font(sz,b),fill=col,anchor=an)
 write(30,22,'TRIDENT  250    /    CROSSBOW     •     39C',20,mute,'Bold')
 write(30,66,'Top-down M3 screw with a Voron heat set',44)
 write(1710,80,'Alternative slider    /    11 mm drop',24,mute,'SemiBold','ra')
 for idx,(items,eye,ctr,size,label,line) in enumerate([
 (trio(),[1,.56,.58],[24,23,102],65,'01   Assembled','M3 × 20 socket head · 2.5 mm hex'),
 (trio(34,9),[.77,.74,.32],[26,25,118],76,'02   Assembly order','Install the insert flush, then the screw.'),
 (trio(mask=box((nx,20,89),(48,39,125))),[1,.065,.12],[33.95,26.70,94.45],29,'03   Section at the nose','M3×5×4 insert · 12.45 mm exposed')]):
  x=30+idx*566
  a=vf(items,eye,ctr,size,(548,622))
  im.paste(a,(x,155));write(x,804,label,31);write(x,859,line,23,mute,'Regular')
 write(30,921,'Screw shown at its thread major diameter. Use the test strip to check the insert pilot and screw fit before printing the slide.',21,mute,'Regular')
 im.save(dest/'M3 installation.png');im.thumbnail((990,570));im.save(here/'m3.png')
show()
