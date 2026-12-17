from camcompare import *
setkit(True);cc[2]=newC
data=Path('internalstress.py').read_text()
exec("v,f=D['fixed']"+data.split("v,f=D['fixed']")[1].split("g=np.mgrid")[0])
v=v.copy()
v[~keep,2]-=92.4
D['fixed']=(v,f);ray.static['fixed']=tri(v,f)
vv=[];ff=[];off=0
for axis,sign,col in [(2,1,'ffd37b'),(0,-1,'e67c37'),(0,1,'f4a23b'),(1,-1,'ee6235'),(1,1,'bc541d')]:
 axes=np.eye(3);o=np.array([-195,155.8,-255.8]);dim=np.array([120,120,100]);n=axes[axis]*sign
 a,b=[k for k in range(3) if k!=axis]
 v=np.array([o+n*dim[axis]*.5+u*axes[a]*dim[a]*.5+w*axes[b]*dim[b]*.5 for u,w in [(-1,-1),(-1,1),(1,1),(1,-1)]])
 vv.append(np.c_[v,np.tile(n,(4,1)),np.tile(np.array(list(bytes.fromhex(col)))/255,(4,1))]);ff.extend([[off,off+1,off+2],[off,off+2,off+3]]);off+=4
D['object']=np.vstack(vv),np.array(ff)
ray.static['object']=tri(*D['object'])
ray.D=D
ray.init(np.array([125,125]))
s=Path('ray.py').read_text().split('def render(')[1].split('def montage')[0]
s='def render('+s.replace('213.4','305.8').replace('  diff=np.maximum','  if k=="object":\n   rgb[(abs(pts[:,2]+205.8)>.01)&((pts[:,2]+305.8)%10<.55)]*=.81\n  diff=np.maximum')
exec(s,vars(ray))
a=Image.new('RGB',(1900,1730),'#f2f5f6');pen=ImageDraw.Draw(a)
pen.text((34,14),'Which faces does each camera see?',font=font(44,'Bold'),fill='#163045')
pen.text((36,80),'CAD views   /   120 × 120 × 100 mm part   /   Head centred   /   96° horizontal field assumed',font=font(26),fill='#46616f')
for j,(i,name)in enumerate(zip([0,1,2,3,4,5],['Left upper rail','Right upper rail','Rear crossrail','Front upper rail','Front left upright','Front right upright'])):
 x=36+930*(j%2);y=140+530*(j//2)
 m=ray.render(cc[i],864,486)
 m=m
 a.paste(m,(x,y));pen.text((x,y+488),'ABCDEF'[i]+'   '+name,font=font(27,'Bold'),fill='#163045')
pen.text((1875,91),'Full frame',font=font(20),anchor='ra',fill='#46616f')
a.save('../outputs/R2 250/Camera and light shortlist/Object views.jpg',quality=95)
a.thumbnail((950,870));a.save('sixview.jpg')
