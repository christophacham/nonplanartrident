from finalstudy import *
from PIL import ImageDraw,ImageFont
def font(sz,wt='SemiBold'):
 return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+wt+'.ttf',sz)
static={k:tri(*D[k]) for k in ['fixed','beam','head']}
def init(xy):
 global scene,shift
 shift=np.r_[xy-[125,122.451],0]
 D['moving']=mobile(xy);scene=static|{'moving':tri(*D['moving'])}
def render(cam,W=1008,H=567):
 p,R,F=project(*cam)
 gy,gx=np.mgrid[0:H,0:W];vec=unit(np.c_[(gx.ravel()+.5-W/2)*2/W*F[0],(H/2-gy.ravel()-.5)*2/W*F[0],np.ones(W*H)]@R)
 P=np.broadcast_to(p,vec.shape)
 depth=np.full(W*H,5000.);im=np.tile(np.array([.86,.9,.92]),(W*H,1))+.055*gy.ravel()[:,None]/H
 for k,sc in scene.items():
  d=shift if k=='head' else [0,shift[1],0] if k=='beam' else 0
  r=cast(sc,P-d,vec);b=(r['tfar']<depth)&(r['primID']>=0)
  if not np.any(b):continue
  depth[b]=r['tfar'][b];v,f=D[k]
  u,w=r['u'][b],r['v'][b];a,b1,c=f[r['primID'][b]].T
  nm=unit((1-u-w)[:,None]*v[a,3:6]+u[:,None]*v[b1,3:6]+w[:,None]*v[c,3:6])
  nm[(nm*vec[b]).sum(1)>0]*=-1
  rgb=v[a,6:].astype(float);pts=p+vec[b]*depth[b,None]
  plate=np.abs(pts[:,2]+213.4)<.02
  area=plate&(np.abs(pts[:,0]+195)<=125)&(np.abs(pts[:,1]-155.8)<=125)
  rgb[plate]=[.65,.71,.73]
  rgb[area]=[.56,.68,.71]
  rgb[area&(np.min(abs((pts[:,:2]-[-320,30.8]+12.5)%25-12.5),1)<.4)]=[.32,.54,.58]
  rgb[area&((abs(pts[:,0]+195)>123.5)|(abs(pts[:,1]-155.8)>123.5))]=[.04,.93,.76]
  diff=np.maximum(0,nm@unit(np.array([.42,-.49,.76])))
  spec=np.abs((nm*vec[b]).sum(1))
  im[b]=rgb*(.74+.42*diff[:,None])+.08*spec[:,None]**10+.12*(1-spec[:,None])**3
 depth=depth.reshape(H,W);sh=np.zeros((H,W))
 for j in range(22):
  a=j*2.399;rad=(1+(j/8)**2)*W/780;dd=depth-np.roll(depth,[int(rad*np.cos(a)),int(rad*np.sin(a))],(0,1))
  sh+=np.clip((dd-1)/4,0,1)*np.clip((64-dd)/48,0,1)
 im=im.reshape(H,W,3)*(1-.024*sh[:,:,None])
 return Image.fromarray(np.uint8(np.clip(im*255,0,255)))
def montage(xy,title,path,n=6):
 init(np.array(xy))
 canvas=Image.new('RGB',(1920,136+595*(n//2)+26),'#eef2f3');pen=ImageDraw.Draw(canvas)
 pen.text((38,13),title,font=font(45,'Bold'),fill='#123044')
 pen.text((40,81),f'R2 250   /   NOZZLE   X {xy[0]}   Y {xy[1]}     •     LEVEL AT +65 mm     /     25 mm GRID     •     CAD SIGHTLINES    /    SHADING ILLUSTRATIVE',font=font(24),fill='#45606e')
 for j,key in enumerate(keys[:n]):
  im=render(cams[key],1440,810).resize((912,513),Image.Resampling.LANCZOS)
  x=34+940*(j%2);y=134+595*(j//2)
  canvas.paste(im,(x,y));pen.text((x+1,y+522),ids[j]+'    '+names[j],font=font(31,'Bold'),fill='#103145')
  pen.text((x+912,y+527),str(cams[key][2])+'° horizontal',anchor='ra',font=font(25),fill='#496574')
 canvas.save(out/path,quality=94)
 canvas.thumbnail((860,950));canvas.save(path)
if __name__=='__main__':
 montage([125,125],'What each camera sees   /   Head at centre','Centre.jpg')
 montage([250,0],'What each camera sees   /   Front right limit','Front corner.jpg')
