from kin import *
import csv,json,base64
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
f=np.load('full.npz');d=np.load('fullDepth.npz')
dest=Path('../../../outputs/R2 250/Thermal and Z study')
z=d['depth']*.1;g=d['label']
xx,yy=np.meshgrid((np.arange(160)+.5)/80-1,1-(np.arange(120)+.5)/60)
e=np.stack([xx*f['F'][0],yy*f['F'][1],np.ones_like(xx)],axis=2)
palette=['111e2c','ffb347','2b3d50','7991a9','6174db','14a995']
def rle(k):
 a=k.ravel();i=np.r_[0,np.flatnonzero(np.diff(a))+1];lengths=np.diff(np.r_[i,len(a)]);pairs=np.stack([a[i],lengths],1).astype('<u2')
 return base64.b64encode(pairs.tobytes()).decode()
def view(i,j):
 c=f['cam'][i];r=f['camrot'][i];vec=e@r
 q,R,dz=pose(*f['angles'][j])
 if j==12:q=q+[0,0,100]
 n=R[:,2]
 dist=((q-c)@n)/(vec@n)
 bed=(c+vec*dist[:,:,None]-q)@R
 hit=np.max(abs(bed[:,:,:2]),2)<=(50 if j==12 else 125)
 k=np.where(hit[None],np.where(z[:,i]<dist[None],g[:,i]+2,1),0)
 return k,q,dz
X={}
with (dest/'Visibility.csv').open('w')as file:
 w=csv.writer(file)
 w.writerow(['position','lens above top rail (mm)','head type','head x','head y','target width','tilt','downhill azimuth','lift','z1 travel','z2 travel','z3 travel','inside lens %','visible %'])
 for i,cam in enumerate(f['names']):
  for j,an in enumerate(f['angles']):
   masks,q,dz=view(i,j)
   for h,mask in enumerate(masks):
    t=min(h,24) if h<25 else 12
    xx1,yy1=f['xy'][t]
    frac=round(float(100*(f['data'][t,4,i,j]if h<25 else f['dual'][i,j])),1)
    lens=round(float(f['data'][t,0,i,j]*100),1)
    X[str(i)+'/'+str(j)+'/'+str(h)]=[frac,lens,rle(mask)]
    w.writerow([cam,f['cam'][i,2]+20,'CPAP'if h<25 else '4010',xx1,yy1,100 if j==12 else 250,*an,*dz.round(3),lens,frac])
json.dump(dict(m=X,a=f['angles'].tolist(),p=palette,xy=f['xy'].tolist(),centres=[(view(0,j)[1]-O).round(1).tolist()for j in range(13)],dz=[pose(*an)[2].round(1).tolist()for an in f['angles']]),open('cases','w'),separators=(',',':'))
# A quantitative line-of-sight chart using the sensor grid. Colours are categorical.
def font(px,b=False):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold' if b else 'Regular')+'.ttf',px)
canvas=Image.new('RGB',(1776,861),'#f2f5f6');dr=ImageDraw.Draw(canvas);ink='#192e40'
def put(x,y,s,sz,color=ink,b=False):dr.text((x,y),s,font=font(sz,b),fill=color)
put(40,22,'Y120    /    FLIR LEPTON 3.5    /    CPAP',22,'#076c6b',True)
put(38,62,'What the overhead camera sees',46,ink,True)
put(40,131,'Simulated sightlines to the first layer. Each coloured square represents one camera pixel. No temperature data.',25)
for a,(i,h,title) in enumerate([(0,12,'Original · head centred'),(2,12,'110 mm lower · centred'),(0,20,'Original · head rear left')]):
 x=40+570*a;y=245
 mask=view(i,0)[0][h]
 put(x,190,title,27,ink,True)
 ar=np.array([list(bytes.fromhex(c))for c in palette],np.uint8)
 im=Image.fromarray(ar[mask]).resize((556,417),Image.Resampling.NEAREST)
 canvas.paste(im,(x,y))
 put(x,681,str(X[str(i)+'/0/'+str(h)][0])+'% visible',32,ink,True)
 put(x,728,'Lens '+str(int(f['cam'][i,2]+20))+' mm above frame',22)
for a,(i,label) in enumerate([(1,'Visible plate'),(3,'Gantry / belts'),(4,'Toolhead'),(5,'Hose / cables'),(2,'Fixed hardware'),(0,'Outside plate')]):
 x=40+284*a
 dr.rounded_rectangle([x,801,x+23,824],radius=4,fill='#'+palette[i])
 put(x+35,796,label,21)
canvas.save(dest/'Thermal sightlines.png');canvas.thumbnail((968,488));canvas.save('review.png')
print('complete',len(X))
