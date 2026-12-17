from mo75 import *
geom()
from PIL import ImageDraw,ImageFont
def txt(d,x,y,s,size=25,bold=False,c=None,an='la'):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold' if bold else 'SemiBold')+'.ttf',size),fill=c or ('#132d3c'if bold else '#375364'),anchor=an)
def detail(mesh,off,t,width,w,h,hi=11):
 im,uv=show(mesh,np.array(t)+off,np.array(t),width,round(w*1.25),round(h*1.25),hi)
 return im.resize((w,h),Image.Resampling.LANCZOS)
def pov(W,H):
 # centre crop from the actual CAD lens origin
 eye=P-.055*D;T=tip+[0,-1,-.20]
 focus=np.linalg.norm(eye-T)
 d=norm(T-eye);u=norm(np.cross(d,[0,0,1]));v=np.cross(u,d)
 bed=tm.creation.box([60,60,1]);bed.apply_translation(tip-[0,0,.7])
 q=tm.creation.cylinder(radius=1,segment=[[-28,-.02,0],[0,-.02,0]],sections=48)
 q.vertices[:,1]*=.25;q.vertices[:,2]*=.1;q.apply_translation(tip-[0,0,.1])
 meshes={k:m for k,m in installed().items()if not k.startswith('EZON')}|{'bed':bed,'line':q}
 sc,_=scene(meshes)
 gy,gx=np.mgrid[0:H,0:W];width=14.5
 dr=norm(d*focus+(gx.reshape(-1,1)-W/2)*u*width/W-(gy.reshape(-1,1)-H/2)*v*width/W)
 rr=sc.run(np.require(np.broadcast_to(eye,dr.shape),'f4','C'),np.require(dr,'f4','C'),output=1)
 rgb=np.zeros_like(dr)
 for i,(key,m) in enumerate(meshes.items()):
  a=rr['geomID']==i
  if not a.any():continue
  normals=m.face_normals[rr['primID'][a]];f=np.abs(np.sum(normals*dr[a],axis=1))
  col={'line':'09b89e','bed':'97a3ae','31_54':'414854','31_55':'e7aa60'}.get(key,cols.get(key,'476180'))
  rgb[a]=np.array(list(bytes.fromhex(col)))*(.65+.46*f[:,None])+18*f[:,None]**9
  if key=='bed':
   coords=eye+dr[a]*rr['tfar'][a,None];grid=np.abs((coords[:,:2]+.5)%1-.5)
   rgb[np.flatnonzero(a)[grid.min(1)<.016]]*=.82
 return Image.fromarray(np.uint8(np.clip(rgb.reshape(H,W,3),0,255)))
def page():
 im=Image.new('RGB',(2020,1490),'#fafaf9');pen=ImageDraw.Draw(im)
 txt(pen,40,22,'DownDraft   /   Integrated nozzle camera',49,True)
 txt(pen,1970,37,'75     /     FACEPLATE CONCEPT',25,True,'#b53523','ra')
 for i,(title,caption,tup) in enumerate([('Front    /    CPAP','The original screws hold the cover. The camera socket is part of the print.',(installed(),[27,-145,-40],[0,-16,16],82)),('Underside    /    Dual 4010','All six LEDs face the nozzle. The black keeper slides in from the right.',(installed('D'),[28,83,-132],[0,-15,12],48)),('Inside the cover    /    Service view','The camera slides into the bore first. The black fork retains it.',(separated(),[68,94,-60],[1,-15,12],50)),('Lens view    /    Simulated centre crop','The aim lands 1 mm in front of the tip. Grid spacing is 1 mm.',None)]):
  x=40+i%2*990;y=113+660*(i//2)
  txt(pen,x,y,title,30,True)
  if tup:shot=detail(*tup,950,531,10)
  else:shot=pov(1520,850).resize((950,531),Image.Resampling.LANCZOS)
  im.paste(shot,(x,y+52));txt(pen,x,y+592,caption,22)
 txt(pen,40,1434,'EZON 5 mm   /   Built-in LED ring      •      35.5° downward aim      •      0.2 mm simulated layer gap      •      Clip and camera fit require a physical check',23,False,'#536672')
 im.save(out/'Red faceplate.jpg',quality=97,subsampling=0);im.thumbnail((1150,940));im.save('preview75/proof.jpg',quality=94)
if __name__=='__main__':page()
