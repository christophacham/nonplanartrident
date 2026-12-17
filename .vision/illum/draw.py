from check import bb
from final import *
import ray
from ray import font
from PIL import Image,ImageDraw
import trimesh as tm
import cadquery as cq
from pathlib import Path
out=Path('../outputs/R2 250/Lighting layout study');out.mkdir(exist_ok=True)
names=['Front','Left upper','Right upper','Left low','Right low','Left rear','Right rear']
colors=['ffaf21']*3+['0fdbd3']*2+['fd6957']*2
def mesh(rows):
 V=[];F=[];i=0
 for q,f,c in rows:
  m=tm.Trimesh(q,f,process=False)
  col=np.array(list(bytes.fromhex(c)))/255
  V.append(np.c_[q,m.vertex_normals,np.tile(col,(len(q),1))]);F.append(f+i);i+=len(q)
 return np.vstack(V),np.vstack(F)
def setupCAD():
 shapes=[];a=cq.Assembly(name='Trident lighting study')
 with open(out/'Placement.csv','w')as fp:
  writer=csv.writer(fp)
  writer.writerow(['Station','Face length mm','Face width mm','Body depth mm','X centre','Y centre','Z centre','Face normal X','Normal Y','Normal Z','Degrees down','Start X','Start Y','Start Z','End X','End Y','End Z','Light cutoff below horizontal deg'])
  for j,key in enumerate(keys):
   c,axis,length,n,w=bars[key];t=6 if key=='right' else 8
   writer.writerow([names[j],length,w,t,*np.round(c,2),*np.round(n,5),round(np.degrees(np.arcsin(-n[2])),1),*(c-axis*length/2),*(c+axis*length/2),cutoff(key)])
   m=bb(key);shapes.append((m.vertices,m.faces,colors[j]))
   g=cq.Workplane(cq.Plane(origin=tuple(c-t*.5*n),xDir=tuple(axis),normal=tuple(n))).box(length,w,t).val()
   a.add(g,name=names[j],color=cq.Color(*[i/255 for i in bytes.fromhex(colors[j])]))
 a.export(str(out/'Proposed diffuser envelopes.step'))
 b=cq.importers.importStep(str(out/'Proposed diffuser envelopes.step')).solids().vals()
 assert len(b)==7 and all(x.isValid()for x in b)
 for i,x in enumerate(b):
  for y in b[:i]:assert x.intersect(y).Volume()<1e-6
 ray.D['lamps']=mesh(shapes)
 ray.D['kit']=mesh([(v,f,c)for k,v,f,c in refs])
 ray.D['head']=mesh([(v,f,'ce2429' if k=='78-0' else '3e464e' if k!='31_55' else 'ca934a')for k,v,f in heads['cpap']])
 for k in ['head','kit','lamps']:ray.static[k]=tri(*ray.D[k])
 ray.init(np.array([125,125]))
def put(d,x,y,text,sz=26,c='#153143',b=False,anc='la'):
 d.text((x,y),text,font=font(sz,'Bold'if b else 'SemiBold'),fill=c,anchor=anc)
def save(im,name,sm):
 im.save(out/(name+'.jpg'),quality=97,subsampling=0);im.thumbnail((1120,900));im.save('illum/'+sm+'.jpg',quality=94)
def draw():
 im=Image.new('RGB',(2000,1450),'#f4f7f7');pen=ImageDraw.Draw(im)
 put(pen,52,23,'Trident R2 250    /    Lighting during a print',50,b=True)
 put(pen,54,101,'Concept only     •     Colours identify the light positions. All seven would emit the same neutral white.',27,'#446170')
 views=[([-1050,-1070,350],[-205,145,-195],32.8),([952,1180,353],[-190,179,-180],33.5)]
 for j,view in enumerate(views):
  x=52+j*962;y=164
  pic=ray.render(view,1190,1010).resize((934,793),Image.Resampling.LANCZOS)
  im.paste(pic,(x,y))
  put(pen,x+20,181,['FRONT LEFT','REAR RIGHT'][j],25,b=True)
  p,r,fh=project(*view)
  for key,off,w in ([('front',[-135,-99],0.10),('left',[-136,-65],0.15),('lowsL',[-147,-6],-.02),('tailL',[-84,107],-.23)] if j==0 else [('right',[186,-52],.33),('lowsR',[132,38],.21),('tailR',[129,82],-.15)]):
   ix=keys.index(key);c,axis,l,n,width=bars[key];point=c+axis*w*l
   pt=r@(point-p);a,b=np.rint(np.array([x+467,y+396])+467*pt[:2]*[1,-1]/(pt[2]*fh[0])).astype(int)
   e,g=max(x+39,min(x+893,a+off[0])),max(y+54,b+off[1])
   pen.line((a,b,e,g),'#f6fcfc',8);pen.line((a,b,e,g),'#153143',3)
   pen.ellipse((a-8,b-8,a+8,b+8),'#'+colors[ix],outline='#123246',width=3)
   pen.ellipse((e-26,g-26,e+26,g+26),'#153143',outline='white',width=3)
   put(pen,e,g-1,str(ix+1),27,'white',True,'mm')
 for j,(t,a,b,c) in enumerate([('1–3   Upper lights','Front 300 mm','Left 250 mm   /   Right 300 mm','Aim down across the plate.'),('4–5   Low side lights','Left and right 350 mm each','19 mm above the first layer','Aim inward and 10° down.'),('6–7   Rear side lights','Two vertical 100 mm lights','Outside the open sides','Aim at the rear of the print.')]):
  x=52+644*j;pen.rounded_rectangle((x,995,x+597,1006),radius=5,fill='#'+colors[[0,3,5][j]])
  put(pen,x,1029,t,33,b=True)
  for i,row in enumerate([a,b,c]):put(pen,x,1088+i*47,row,26,'#294956')
 pen.line((52,1263,1948,1263),'#bdccd2',2)
 put(pen,52,1284,'Nozzle view',29,b=True)
 put(pen,290,1286,'Use the six built-in LEDs around the close-up lens as a separate, low-power fill.',27)
 put(pen,52,1352,'Black back panel retained     /     1.75 m of emitting length     /     Mounts, wiring and glare shields are not shown.',25,'#456173')
 save(im,'Layout','layout')
setupCAD();draw()
