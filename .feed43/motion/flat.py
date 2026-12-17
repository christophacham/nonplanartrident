from pathlib import Path
exec(Path('render.py').read_text().split("if __name__")[0].replace("open('render.pkl'","open('corner/render.pkl'"))
from functools import lru_cache
@lru_cache(None)
def font(s,w='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+w+'.ttf',s)
datas=[np.load('corner/sweep%d.npz'%j)for j in (0,2,3)]
def rotate(v):
 eye=unit(np.array(v));ex=unit(np.cross([0,0,1],eye));ey=np.cross(eye,ex)
 return np.stack([ex,ey,-eye])
def shot(u,ct,hg,track=0,i=-3):
 d=datas[track]
 return show(d['xy'][i],d['x'][i],target=ct,height=hg,R=rotate(u))
cameras=[([.3,-.79,.65],[-238,211,-113],389),([.48,-.84,.3],[-294,286,-130],253),([.57,-.3,1.5],[-260,278,-45],246),([-.91,-.59,.31],[-320,280.8,-206.7],51),([-.8,-.5,.4],[-320,280.8,-207],28),([-.62,-.91,.25],[-320,280.8,-199],56),([.62,-1,.15],[-320,280.8,-207],39),([-.4,-1,.09],[-320,280.8,-208.5],26),([.42,-1,.95],[-164,218,-124],509),([-.75,-.8,.52],[-290,270,-126],263),([-.4,-1,.5],[-320,284,-135],207),([.61,-1,.6],[-300,294,-138],235)]
def preview():
 setupgl(780,660,1.35)
 a=Image.new('RGB',(4*344,3*293),'grey')
 for j,cam in enumerate(cameras):
  im=shot(*cam);im.save('corner/img%d.png'%j);im.thumbnail((342,290));a.paste(im,((j%4)*344,(j//4)*293))
 a.save('corner/views.png')
if __name__=='__main__':preview()
