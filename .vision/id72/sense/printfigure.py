import sys
sys.path.insert(0,'..')
from solidbg import *
import json,base64
from PIL import ImageFont,ImageDraw
from pathlib import Path
a=pickle.load(open('bed','rb'))
data=json.load(open('addons.json'))
out=Path('../../../outputs/R2 250/Sensor mockup')
meshes={}
for i,(n,v,f,c,tag,k) in enumerate(a):
 if tag=='bed':continue
 m=tm.Trimesh(v,f)
 m.vcolor=c;meshes[str(i)]=m
for i,(tag,c,p,f) in enumerate(data):
 if tag!='imu':continue
 v=np.frombuffer(base64.b64decode(p),'f4').reshape(-1,3);ff=np.frombuffer(base64.b64decode(f),'u4').reshape(-1,3)
 m=tm.Trimesh(v,ff);m.vcolor=c;meshes['A'+str(i)]=m
def draw(size=1200,spp=8):
 from PIL import Image
 W=int(size);H=int(size*.565)
 page=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(page)
 for j,(eye,c,width)in enumerate([([.001,-.42,1],[0,59,-26],570),([1,-.42,.58],[28,85,-5],91)]):
  boxW=int(size*.476);boxH=int(size*.366)
  meshes1=meshes if j==0 else {k:m for k,m in meshes.items()if k.startswith('A') or k in ['2','17','21','22'] or ('70' in k)}
  im=render(meshes1,eye,c,width,boxW,boxH,spp)
  page.paste(im,(int(W*(.016+.493*j)),int(W*.112)))
 def lab(x,y,s,f,col='#173246',wt='SemiBold'):
  font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+wt+'.ttf',int(W*f));d.text((x*W,y*W),s,fill=col,font=font)
 lab(.021,.016,'TRIDENT  R2  250     /     SENSOR STUDY',.014,'#037b7a','Bold')
 lab(.019,.041,'Measuring Y120 bed tilt',.036,wt='Bold')
 lab(.018,.488,'Rear 2020 arm · build plate hidden',.021,wt='Bold')
 lab(.515,.488,'XIAO Sense · USB faces outwards',.021,wt='Bold')
 lab(.018,.526,'The teal shelf follows the rigid bed carrier.',.0155)
 lab(.515,.526,'Edge spacers keep the underside components clear.',.0155)
 page.save(out/'Sensor shelf.jpg',quality=95)
 page.thumbnail((880,560));page.save('proof.jpg')
draw(1700,40)
