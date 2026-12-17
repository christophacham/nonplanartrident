from imxpose import setup,axes as mountAxes
from iopt import *
from PIL import Image,ImageDraw
records=pickle.load(open('imx.pkl','rb'))
kit(records)
# Collision and occlusion checks include the other two cameras and their supports. Mask the viewer's own hardware.
def show(k,sz=1056):
 kit([r for r in records if r[0][0]!=k])
 ray.scene['kit']=ray.static['kit']
 return ray.render(cam(*setup[k]),sz,sz*9//16)
def put(d,x,y,t,sz=25,b=0,c=None,anchor=None):
 d.text((x,y),t,font=font(sz,'Bold'if b else 'SemiBold'),fill=c or ('#143244'if b else '#435f70'),anchor=anchor)
def save(im,nm,tn,w=1020):
 im.save(out/nm,quality=96,subsampling=0)
 im.thumbnail((w,1100));im.save(tn+'.jpg',quality=93)
def block(z):
 exec(Path("renderprint.py").read_text().split('vv=[];ff=[];off=0')[1].split("ray.D=D")[0].replace('for axis,','vv=[];ff=[];off=0\nfor axis,'),globals())
 bed(z)
 s=Path('ray.py').read_text().split('def render(')[1].split('def montage')[0]
 s='def render('+s.replace('213.4','305.8').replace('  diff=np.maximum','  if k=="object":\n   rgb[(abs(pts[:,2]+205.8)>.01)&((pts[:,2]+305.8)%10<.55)]*=.81\n  diff=np.maximum')
 exec(s,vars(ray))
def sheet():
 im=Image.new('RGB',(1936,1870),'#f4f6f6');d=ImageDraw.Draw(im)
 put(d,42,19,'Trident R2 250    /    Camera views',48,1)
 put(d,1891,37,'IMX415     +     2.8–12 mm     /     16:9',26,0,anchor='ra')
 put(d,43,104,'LEVEL BED     /     25 mm grid',26,1,'#0c7976')
 put(d,991,104,'TEST PRINT     /     120 × 120 × 100 mm',26,1,'#0c7976')
 for i,k in enumerate('FEC'):
  p,a,b,l=setup[k]
  y=150+553*i
  put(d,43,y,k+'     '+['Front right     /     Plate and top surface','Front left     /     Nozzle and left wall','Rear left     /     Back wall and gantry'][i],28,1)
  put(d,1891,y+2,f'{l:g} mm     •     {cam(*setup[k])[2]:.1f}° horizontal     •     {b}° down',24,0,anchor='ra')
 for j in range(2):
  if j:block(-305.8)
  ray.init(np.array([125,125]))
  for i,k in enumerate('FEC'):
   snap=show(k,1216).resize((896,504),Image.Resampling.LANCZOS)
   im.paste(snap,(44+j*948,194+i*553))
 put(d,42,1816,'Simulated full frames    /    Head at X125 Y125    /    Rear panel fitted    /    Ideal lens model. Actual cropping, distortion and focus may vary.',23)
 save(im,'Camera views.jpg','iviews')
if __name__=='__main__':sheet()
