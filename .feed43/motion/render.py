from check import *
import moderngl as gl
from PIL import Image,ImageFont,ImageDraw
import subprocess,os,sys
eye=unit(np.array([.22,-.49,1.42]))
ex=unit(np.cross([0,0,1],eye));ey=np.cross(eye,ex)
R=np.stack([ex,ey,-eye])
def setupgl(width=1344,height=1060,hi=1.34):
 global ctx,buffer,program,outbuf,things,mode,prog2,post,W,H,W0,H0
 W0=width;H0=height;W=int(width*hi);H=int(height*hi)
 ctx=gl.create_standalone_context()
 print(ctx.info['GL_RENDERER'],flush=True)
 program=ctx.program(vertex_shader='''#version 330
 in vec3 p;in vec3 normal;in vec3 col;out vec3 vn;out vec3 rgb;
 uniform mat3 rot,view; uniform vec3 offset,target,mag;
 void main(){gl_Position=vec4(mag*(view*(rot*p+offset-target)),1.0);vn=view*rot*normal;rgb=col;}''',fragment_shader='''#version 330
 in vec3 vn;in vec3 rgb;out vec4 color;
 void main(){
 vec3 n=normalize(vn); if(n.z>0)n=-n;vec3 light=normalize(vec3(-.45,.61,-.84));
 float diff=max(dot(n,light),0.);
 float spec=pow(max(dot(n,normalize(light+vec3(0,0,-1))),0.),26.);
 float edge=pow(1.+n.z,3.);
 color=vec4(rgb*(.64+.44*diff+.065*n.x)+vec3(.70,.85,1.)*(.115*spec+.075*edge+.03*max(n.y,0)),1.);
 }''')
 prog2=ctx.program(vertex_shader='''#version 330
 out vec2 uv;void main(){uv=vec2((gl_VertexID==1)?2:0,(gl_VertexID==2)?2:0);gl_Position=vec4(uv*2.0-1.,0.,1.);}''',fragment_shader='''#version 330
 in vec2 uv; uniform sampler2D base,dep;out vec4 color;uniform vec2 stepf;
 void main(){
 float z=texture(dep,uv).r;
 if(z>.9999){color=vec4(mix(vec3(.85,.89,.91),vec3(.965,.975,.987),uv.y),1);return;}
 vec3 rgb=texture(base,uv).rgb;
 float derx=dFdx(z)*2400.;float dery=dFdy(z)*2400.;
 float shadow=0.;
 for(int i=0;i<25;i++){
 float a=float(i)*2.39996; float d=.85+float(i*i)*.051;
 vec2 off=vec2(cos(a),sin(a))*d;
 float delta=(z-texture(dep,uv+off*stepf).r)*2400.;
 float dd=delta+clamp(derx*off.x+dery*off.y,-d*.22,d*.22);
 shadow+=smoothstep(.18,.38+d*.19,dd)*(1.-smoothstep(4.,19.,delta));
 }
 color=vec4(rgb*(1.-shadow*.023),1.);
 }''')
 clr=ctx.texture((W,H),4);dep=ctx.depth_texture((W,H));dep.compare_func='';dep.repeat_x=dep.repeat_y=False;dep.filter=(gl.NEAREST,gl.NEAREST)
 buffer=ctx.framebuffer([clr],dep);outbuf=ctx.simple_framebuffer((W,H),components=3)
 clr.use(0);dep.use(1);prog2['base'].value=0;prog2['dep'].value=1;prog2['stepf'].value=(1/W,1/H)
 post=ctx.vertex_array(prog2,[])
 things={}
 for n,(v,f)in pickle.load(open('render.pkl','rb')).items():
  things[n]=vao(v,f)
def vao(v,f):
 vb=ctx.buffer(v.astype('f4').tobytes());ib=ctx.buffer(f.astype('i4').tobytes());return ctx.vertex_array(program,[(vb,'3f 3f 3f','p','normal','col')],ib),vb,ib
def draw(n,t=[0,0,0],rot=np.eye(3)):
 program['offset'].value=tuple(t);program['rot'].write(np.float32(rot.T).tobytes());things[n][0].render()
def wire(n,p,rad,color,segs=14,rib=False):
 u=unit(np.gradient(p,axis=0));alt=np.array([.36,.69,.584])
 v=unit(np.cross(u,alt));bad=abs(u@alt)>.95
 # Round tubes permit parallel transport by double reflection
 from scipy.spatial.transform import Rotation
 axis=np.cross(u[:-1],u[1:]);w=np.r_[np.eye(3)[None],Rotation.from_rotvec(axis).as_matrix()]
 for i in range(1,len(w)):w[i]=w[i]@w[i-1]
 v=w@v[0];q=np.cross(u,v)
 a=2*np.pi*np.arange(segs)/segs
 nm=np.cos(a)[None,:,None]*v[:,None,:]+np.sin(a)[None,:,None]*q[:,None,:]
 if rib:
  ll=seg(p);r=8.92+.58*np.cos(ll*2*np.pi/4.35)
  verts=p[:,None,:]+nm*r[:,None,None];nm=unit(nm+(.58*2*np.pi/4.35*np.sin(ll*2*np.pi/4.35))[:,None,None]*u[:,None,:])
 else:verts=p[:,None,:]+rad*nm
 data=np.column_stack((verts.reshape(-1,3),nm.reshape(-1,3),np.tile(np.asarray(list(bytes.fromhex(color)))/255.,(len(p)*segs,1)))).astype('f4')
 if n not in things:
  j=np.arange(len(p)*segs-segs);k=j+1-(j%segs==segs-1)*segs
  faces=np.vstack([np.stack([j,k,j+segs],1),np.stack([k,k+segs,j+segs],1)])
  things[n]=vao(data,faces)
 else:things[n][1].write(data.tobytes())
 draw(n)
def bez(p,m):
 t=np.linspace(0,1,m);a=1-t;return np.stack([a**3,3*t*a*a,3*t*t*a,t**3],1)@p
ha=np.array([-142.,363.4,-184]);hb=np.array([-101.0407,355.3648,-354.9487])
hf=bez([ha,ha-83*np.array([0,0,1]),hb+70*np.array([-.104528,0,.994522]),hb],371)
ca=np.array([-157.6,363.4,-184]);cb=np.array([-165.5,364,-402])
cf=bez([ca,ca-[0,0,75],cb+[0,0,95],cb],88)
def show(xy,x,target=(-151,232,-94),height=576,R=R):
 buffer.use();ctx.enable(gl.DEPTH_TEST);buffer.clear(.95,.96,.97,depth=1.)
 program['view'].write(np.float32(R.T).tobytes());program['mag'].value=(2*H/(height*W),2/height,1/1200);program['target'].value=tuple(target)
 delta=np.array([xy[0]-125,xy[1]-122.451,0])
 draw('fixed');draw('head',delta);draw('beam',[0,delta[1],0])
 cp=poles(x,xy);p=M@cp
 centers,rots=clipFrames(p,cp,x)
 for j in range(6):draw('saddle'if j<4 else 'snap',centers[j],rots[j])
 h,c,t=p
 wire('hose',np.vstack([fit(h,1018),np.linspace(h[-1],ha,50)[1:-1],hf]),9.5,'E8E5DC',26,True)
 wire('cable',np.vstack([c,cf,cb-[0,0,81]]),3,'202632',16)
 wire('ptfe',np.vstack([t[0]-[0,0,13.],t]),2,'00BFB9',16)
 outbuf.use();ctx.disable(gl.DEPTH_TEST);post.render(vertices=3)
 img=Image.frombytes('RGB',(W,H),outbuf.read(components=3,alignment=1)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 return img.resize((W0,H0),Image.Resampling.LANCZOS)
if __name__=='__main__':
 t=time.time();setupgl(1140,1000,1.4);print('ready',time.time()-t,flush=True)
 d=np.load('usable2.npz')
 for i in [0,36,120,184,270,315]:
  img=show(d['xy'][i],d['x'][i]);img.thumbnail((780,700));img.save('shot%d.png'%i);print(i,time.time()-t,flush=True)
