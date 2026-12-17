exec(open('../.daylight/sight.py').read().split('def test(k,fl)')[0])
import ray,trimesh as tm
from ray import font
from PIL import ImageDraw,Image
from scipy.ndimage import binary_dilation
exec(Path('illum/draw.py').read_text().split('def mesh')[1].split('def setupCAD')[0].join(['def mesh','']))
ray.D['kit']=mesh([(v,f,c) for group in cams7.values() for k,v,f,c in group[:7]])
ray.D['head']=mesh([(v,f,'ce2429' if k=='78-0' else '3e464e')for k,v,f in heads['4010']])
for k in ['head','kit']:ray.static[k]=tri(*ray.D[k])
ray.static['fixed']=fixed;ray.scene=ray.static;ray.shift=np.zeros(3)
image=Image.new('RGB',(1700,1240),'#f4f6f8');d=ImageDraw.Draw(image)
def text(x,y,t,sz=24,c='#152d39'):d.text((x,y),t,font=font(sz,'Bold'),fill=c,anchor='lt')
text(36,28,'Daylight 80D    /    Camera obstruction',42)
text(38,91,'Coral marks lighting hardware in front of the original view.   •   Nominal lenses   /   Dual 4010 at centre',24,'#536573')
for i,k in enumerate(cfg):
 p,a,b,fl=cfg[k];cam=(*axes(p,a,b),np.degrees(2*np.arctan(2.8/fl)));p,r,F=project(*cam)
 x=38+(i%2)*828;y=144+540*(i//2)
 msk=np.load('../.daylight/mask'+k+str(fl)+'.npz');mask=np.zeros(1080*1920,bool);mask[msk['center']]=True;mask=mask.reshape(1080,1920)
 print(k,'view at centre',mask.mean()*100)
 pic=np.array(ray.render(cam,960,540));mask=mask.reshape(540,2,960,2).any((1,3));pic[mask]=pic[mask]*.22+np.array([246,57,41])*.78
 image.paste(Image.fromarray(pic).resize((796,448),Image.Resampling.LANCZOS),(x,y+47))
 text(x,y,k+'   '+['Rear left','Front left','Front right','Right cooler'][i],29);text(x+623,y+3,str(fl)+' mm',24,'#56697b')
 text(x,y+505,['No lighting obstruction across nozzle travel','Feed wire in the background','Only the feed wire enters the frame','No direct LED centres at this zoom'][i],21)
 if k=='C':
  V=noz-p;pts=np.broadcast_to(p,noz.shape);q=cast(lamp,pts,V);hit=q['tfar']<1;print('block center',rays(p,tip0.reshape(1,3)))
  ok=visible(fixed,pts,V)&visible(mount,pts,V);print('before/after static',ok.sum(),(ok&~hit).sum())
  for row in [0,50,100,125,150,200,250]:
   z=np.where(hit.reshape(251,251)[:,row])[0];print(row,(min(z),max(z))if len(z)else 'clear')
  for label,ids in [('hood',[27]),('board',[0]),('other',list(range(1,27))+list(range(28,len(rows))))]:
   sc=tri(*fuse([rows[j] for j in ids]));print(label,(cast(sc,pts,V)['tfar']<1).sum())
  for level in [-205.65,-285,-400]:
   Q=P[P[:,2]==level];vv=Q-p;pr=vv@r.T;sel=np.all(abs(pr[:,:2])<=pr[:,2:]*F,axis=1);pp=np.broadcast_to(p,Q.shape)
   orig=sel&visible(fixed,pp,vv)&visible(mount,pp,vv)&visible(beam,pp,vv)&visible(headsGeo['4010'],pp,vv)
   print(level,orig.sum(),(orig&rays(p,Q)).sum())
image.save(folder/'Camera check.jpg',quality=96);image.thumbnail((940,800));image.save('../.daylight/checksm.jpg',quality=90)
