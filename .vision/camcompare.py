from comparec import *
from geometryC import out,axes as newaxes, config as newconf
oldC=cc[2]
oo,ff,_,_=newaxes(newconf[2]);newC=(oo+ff*4.38,oo+ff*200,96)
newrec=pickle.load(open('newC.pkl','rb'))
def setkit(new):
 insview.rec=[r for r in rec if not r[0].startswith('C')]+newrec if new else rec
 D['kit']=fitmesh();ray.static['kit']=tri(*D['kit'])
def compare():
 cols=[('C    Current   /   Right top rail',oldC),('C    Proposed   /   Rear crossrail',newC)]
 w,h=888,500
 canvas=Image.new('RGB',(2*w+94,h*2+230),'#eef3f5');pen=ImageDraw.Draw(canvas)
 for j,(title,cam) in enumerate(cols):
  setkit(j==1);x=34+j*(w+26)
  pen.text((x,19),title,font=font(34,'Bold'),fill='#153240')
  for i,xy in enumerate([[125,125],[75,225]]):
   init(np.asarray(xy));y=87+i*(h+72)
   im=render(cam,w,h)
   canvas.paste(im,(x,y));pen.text((x,y+h+9),f'X {xy[0]}   Y {xy[1]}    /    '+('Centre' if not i else 'Back left'),font=font(24),fill='#385568')
 canvas.save(out/'Camera C comparison.jpg',quality=95)
 canvas.thumbnail((1050,740));canvas.save('reviewc.jpg',quality=93)
 init(np.array([125,125]))
 pic=render(([-162,278,-209],[-111,377,-186],47),1050,690)
 pic.save(out/'Rear mount.jpg',quality=96);pic.thumbnail((610,450));pic.save('rearfit.jpg',quality=91)
if __name__=='__main__':compare()
