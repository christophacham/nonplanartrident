import ray
from ray import *
import cadquery as cq
from PIL import Image,ImageDraw
init(np.array([125,125]))
vv=[];ff=[];off=0
for i,m in enumerate(cq.importers.importStep(str(out/'Placement study.step')).solids().vals()):
 if i<18 and i%3==2:continue
 v,f=m.tessellate(.04,.15);v=np.array([x.toTuple()for x in v]);f=np.asarray(f)
 c=[.04,.51,.71] if i<18 and i%3==0 else [.07,.20,.25] if i<18 else [1,.68,.11]
 vv.append(np.c_[v,np.tile([.4,-.4,.82,*c],(len(v),1))]);ff.append(f+off);off+=len(v)
D['extra']=(np.vstack(vv),np.vstack(ff));ray.scene['extra']=tri(*D['extra'])
W,H=1520,1660
cam=([-910,-1040,585],[-205,161,-180],32)
p,R,F=project(*cam)
def proj(v):
 a=R@(np.array(v)-p);return int(W/2+a[0]/a[2]*W/2/F[0]),int(H/2-a[1]/a[2]*W/2/F[0])
im=render(cam,W,H)
pen=ImageDraw.Draw(im)
for j in range(6):
 v,Rj,_=project(*cams[keys[j]]);x,y=proj(v-Rj[2]*25)
 dx,dy=[(-81,-108),(100,-39),(62,-110),(106,-66),(0,98),(-80,55)][j]
 pen.line((x,y,x+dx,y+dy),'#0d4356',4);x+=dx;y+=dy;pen.ellipse((x-26,y-26,x+26,y+26),'#06364b','#ffffff',3);pen.text((x,y-2),ids[j],font=font(31,'Bold'),fill='white',anchor='mm')
im.crop((0,0,1520,1340)).save("raw.jpg",quality=96);im.thumbnail((610,700));im.save("sample.jpg")
