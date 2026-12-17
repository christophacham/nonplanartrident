from target import *
from PIL import Image,ImageDraw,ImageFont
import cadquery as cq
def unit(p):
 p=np.array(p);return p/np.maximum(1e-12,np.linalg.norm(p,axis=-1,keepdims=True))
for n in ['31_3','31_7']:
 v,f=cq.Shape.importBrep('../../.working-cpap/'+n+'.brep').tessellate(.025,.13)
 fan[n]=tm.Trimesh([p.toTuple() for p in v],f,process=False)
def col(t):
 if t.startswith('35_') or t in ('33','34'):return '34495b'
 return {'32_0':'d64226','31_54':'28303a','31_55':'ce905a','31_1':'242d36','31_0':'171f27','31_2':'b1bdc6','31_6':'b1bdc6','cam':'079ea2','eye':'0a3848','barrel':'12b2b9','lightL':'ffbd23','lightR':'ffbd23','bed':'709597','track':'ee562c'}.get(t,'87969c')
def render(meshes,eye,T,width,W,H,persp=False):
 d=unit(np.array(T)-eye);u=unit(np.cross(d,[0,0,1]));v=np.cross(u,d)
 def uv(pt):
  r=np.array(pt)-T
  return (int(W*.5+W/width*(r@u)),int(H*.5-W/width*(r@v)))
 gy,gx=np.mgrid[0:H,0:W]
 o=eye+(gx.reshape(-1,1)-W/2)*u*width/W-(gy.reshape(-1,1)-H/2)*v*width/W
 if persp:dr=unit((o-eye)+(T-eye));o=o*0+eye
 else:dr=o*0+d
 sc,idx=scene(meshes)
 rr=sc.run(np.require(o,'f4','C'),np.require(dr,'f4','C'),output=1)
 depth=rr['tfar'];gids=rr['geomID'];rgb=np.tile(np.array([223.,232.,235.]),(len(o),1));rgb+=(gy.ravel()/H)[:,None]*9
 for i,key in enumerate(meshes):
  a=gids==i
  if not a.any():continue
  normal=meshes[key].face_normals[rr['primID'][a]];normal=normal.copy()
  normal[(normal*dr[a]).sum(1)>0]*=-1
  q=normal@unit([-.34,-.72,.59]);h=np.abs((normal*dr[a]).sum(1));b=np.array(list(bytes.fromhex(col(key))))
  rgb[a]=b*(.67+.36*np.maximum(q,0)+.18*h)[:,None]+(16*(1-h)**4+10*h**12)[:,None]
  if key=='bed':
   loc=(o[a]+depth[a,None]*dr[a]);r=np.abs((loc[:,:2]+.5)%1-.5);rgb[np.flatnonzero(a)[r.min(1)<.023]]*=.72
  if key.startswith('light'):rgb[a]=[255,203,35]
 depth=np.minimum(1e3,depth.reshape(H,W));shade=np.zeros_like(depth)
 for j in range(16):
  angle=j*2.399;rad=1+j*.53
  q=depth-np.roll(depth,[int(np.cos(angle)*rad),int(np.sin(angle)*rad)],(0,1))
  shade+=np.clip(q*.8,0,1)*np.clip((12-q)*.12,0,1)
 rgb=rgb.reshape(H,W,3)*(1-.024*shade[:,:,None])
 return Image.fromarray(np.clip(rgb,0,255).astype('uint8')),uv
# Diagnostic placeholders, not hardware
d=unit(pt)
add={'cam':model(pt+d*3,[4.6,2.4,7]),'barrel':disc(pt,2.75,3.6),'eye':disc(pt-d*.12,1.65,.15)}
for p,k in zip(lights,'LR'):add['light'+k]=model(p,[3.5,2.6,2.2])
def put(d,x,y,s,size=23,c='#142f41',bold=False,anc='la'):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold'if bold else 'SemiBold')+'.ttf',size),fill=c,anchor=anc)
def tag(pen,x,y,s,target,c,side=1):
 pen.line([(x,y+17),(x+side*52,y+17),target],fill='#f8faf9',width=6)
 pen.line([(x,y+17),(x+side*52,y+17),target],fill=c,width=3)
 xx,yy=target;pen.ellipse((xx-6,yy-6,xx+6,yy+6),fill=c,outline='#fff',width=2)
 w=155 if len(s)>8 else 108
 pen.rounded_rectangle([x-w if side>0 else x,y,x if side>0 else x+w,y+36],radius=6,fill=c)
 put(pen,x-side*w/2,y+16,s,20,'white',True,'mm')
im=Image.new('RGB',(1800,1240),'#f5f8f9');pen=ImageDraw.Draw(im)
put(pen,43,19,'DownDraft   /   Nozzle camera and lighting',46,bold=True)
put(pen,45,88,'Proposed positions seen from below the front cover.   Teal shows the camera and yellow shows the two optional LEDs.',25,'#425e71')
for j,(name,model1) in enumerate([('A    CPAP',air),('B    Dual 4010',fan)]):
 x,y=45+j*868,184
 put(pen,x,133,name,30,bold=True)
 a,uv=render(fixed|model1|add,[0,-125,-104],np.array([0,-10,17]),72,1260,768)
 a=a.resize((840,512),Image.Resampling.LANCZOS)
 im.paste(a,(x,y));conv=lambda t:tuple((np.rint(np.array(uv(t))*2/3)+[x,y]).astype(int))
 tag(pen,x+184,y+55,'Camera',conv(pt+O+d*1.7),'#007578')
 tag(pen,x+146,y+234,'LED',conv(lights[0]+O),'#84520c')
 tag(pen,x+686,y+234,'LED',conv(lights[1]+O),'#84520c',-1)
 tag(pen,x+610,y+416,'Nozzle',conv(O),'#283f5d',-1)
put(pen,45,726,'Lens view   /   12 mm centre crop',29,bold=True)
bed=tm.creation.box((80,80,1));bed.apply_translation(O+[0,0,-.7])
a,_=render(fixed|air|{'bed':bed},pt+O,O,12,1260,630,True)
im.paste(a.resize((840,420),Image.Resampling.LANCZOS),(45,780))
put(pen,915,726,'Shared mounting position',29,bold=True)
for j,(label,detail) in enumerate([('Lens centre','16 mm forward, 10.5 mm above the tip'),('Aim','33° down toward the nozzle'),('Focus target','19 mm from the lens'),('LED centres','7.6 mm either side of the centreline'),('Attachment','New insert under the 25 mm fan')]):
 y=792+62*j
 put(pen,915,y,label,23,'#075e66',True);put(pen,1140,y,detail,23)
pen.line((915,1104,1753,1104),fill='#abc4cb',width=2)
put(pen,915,1121,'CAD sightlines only. The grid is 1 mm at a 0.2 mm tip gap.',23,'#425e71')
put(pen,915,1162,'The nozzle hides the point directly beneath it.',23,'#425e71')
out=root/'IMX415 CEF';im.save(root/'DownDraft nozzle camera study.jpg',quality=95,subsampling=0);im.thumbnail((1080,780));im.save('test.jpg',quality=94)
