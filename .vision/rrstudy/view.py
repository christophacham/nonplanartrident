from ray import *
import ray,trimesh as tm
from scipy.spatial import ConvexHull
out=Path('../outputs/R2 250/IMX415 rear pocket')
cam=pickle.load(open('rrstudy/model.pkl','rb'))
def mesh(rows):
 vs=[];fs=[];i=0
 for k,v,f,c in rows:
  a=tm.Trimesh(v,f,process=False)
  if k in ('Electronics','Front cap','Rear cap','Mount shoe'):c='099e9c'
  if k=='Front element':c='195378'
  vs.append(np.c_[v,a.vertex_normals,np.tile(np.array(list(bytes.fromhex(c)))/255,(len(v),1))]);fs.append(f+i);i+=len(v)
 return np.vstack(vs),np.vstack(fs)
ray.init(np.array([125,125]))
D['kit']=mesh(cam);ray.scene['kit']=tri(*D['kit'])
im=Image.new('RGB',(1840,1330),'#eff4f6');d=ImageDraw.Draw(im)
ink='#152f40'
def put(x,y,s,n=23,b=False,col=ink,anchor='la'):d.text((x,y),s,font=font(n,'Bold' if b else 'SemiBold'),fill=col,anchor=anchor)
put(42,18,'Fourth IMX415    /    Inside the rear pocket',45,True)
put(44,86,'Trident R2 250     •     Original rear lens position and angle     /     CPAP installed     /     Black rear panel retained',25)
def snap(c):return render(c,1120,630).resize((848,477),Image.Resampling.LANCZOS)
im.paste(snap(([-169,212,-171],[-103,373,-190],46)),(42,206))
put(43,143,'01    From inside the printer',29,True)
put(44,698,'The lens fits between the hose and the drive.',25,True)
put(44,742,'The housing continues behind the black panel.',23)
ray.scene.pop('kit')
p=np.array([-107.,351.,-200.]);a,b=np.radians([24,1.6]);w=np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),np.sin(b)])
im.paste(snap((p,p-250*w,np.degrees(2*np.arctan(2.784/2.8)))),(42,799))
put(44,1281,'Hypothetical view   /   2.8 mm lens, centred head, level bed',23,True)
put(937,143,'02    Top view of the interference',29,True)
d.rectangle([936,206,1796,1276],fill='white')
def xy(x,y):return int(966+(x+172)*5.1),int(229+(475-y)*5.1)
def rect(x,y,xx,yy,c):d.rectangle([*xy(x,yy),*xy(xx,y)],fill=c)
def poly(v,col):
 v=v[:,:2];d.polygon([xy(*v[i])for i in ConvexHull(v).vertices],fill=col)
def caption(x,y,s,c='white',sz=21):put(*xy(x,y),s,sz,True,c,'mm')
rect(-174,403,-12,406,'#263849')
caption(-142,413,'Rear panel',ink)
for i,k,c,bx,m in load('.working-dd15/hw/10'):
 if i==100:poly(m.vertices[m.vertices[:,2]<-180],'#435465')
H=pickle.load(open('phead-select.pkl','rb'))
v=H[0][2];poly(v[abs(v[:,2]+200)<8],'#b3c3cb');caption(-142,380,'CPAP',ink)
mask=Image.new('L',im.size);pen=ImageDraw.Draw(mask)
for name,v,f,c in cam:
 poly(v,'#0d9997' if name in ('Front cap','Rear cap','Electronics','Mount shoe') else '#182f3e' if name!='USB lead stub' else '#869ea8')
 if name in ('Front cap','Rear cap','Electronics','Mount shoe'):
  pen.polygon([xy(*v[i,:2])for i in ConvexHull(v[:,:2]).vertices],fill=255)
from PIL import ImageChops
zone=Image.new('L',im.size);g=ImageDraw.Draw(zone)
g.rectangle([*xy(-174,406),*xy(-12,403)],fill=255)
for i,k,c,bx,m in load('.working-dd15/hw/10'):
 if i==100:
  v=m.vertices[m.vertices[:,2]<-180,:2];g.polygon([xy(*v[i])for i in ConvexHull(v).vertices],fill=255)
im.paste('#e04f3e',mask=ImageChops.multiply(zone,mask))
caption(-48,374,'Motor')
caption(-129,444,'Housing',ink)
d.line([xy(-117,442),xy(-100,425)],fill=ink,width=3)
for y in (403,438.24):d.line([xy(-44,y),xy(-26,y)],fill='#d64833',width=3)
d.line([xy(-35,403),xy(-35,438.24)],fill='#d64833',width=3)
caption(-37,446,'35.2 mm','#c93324',24)
u,v=xy(-107,351);d.ellipse((u-10,v-10,u+10,v+10),'#ffbb38',outline='white',width=3)
d.line([(u,v),xy(-127,306)],fill='#e79a0c',width=4)
caption(-74,339,'Original lens centre',ink,22)
caption(-96,292,'Red marks the two overlaps.','#b62e22',25)
caption(-96,282,'Housing overrun excludes the USB lead.',ink,20)
put(938,1281,'Projected outlines   /   Crossrail hidden for clarity',23,True)
im.save(out/'Inside rear pocket.jpg',quality=96,subsampling=0)
im.thumbnail((1020,780));im.save('rrstudy/preview.jpg',quality=92)
