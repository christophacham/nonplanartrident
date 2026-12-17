from ray import *
import ray,trimesh as tm
exec(Path('rrstudy/view.py').read_text().split('def mesh(rows):')[1].split('ray.init(')[0].join(['def mesh(rows):','']))
out=Path('../outputs/R2 250/Forward cooler camera');out.mkdir(exist_ok=True)
# replace earlier side ducts by current 40B
v,f=D['fixed'];m=v[f[:,0],:3];color=np.round(v[:,6:]*255).astype(int)@[65536,256,1]
old=((color==0x334957)&(v[:,2]<-205)&((v[:,0]>-35)|(v[:,0]<-355)))
print('duct',old.sum(),flush=True)
D['fixed']=v,f[~old[f].all(1)];ray.static['fixed']=tri(*D['fixed'])
g=tm.load('../.work-bed-select/revised/40B Duct - print two.stl')
w=(g.vertices-[294.5,96,9])[:,[2,1,0]]*[1,1,-1]+[-390,181,-500]
duct=[('L',w,g.faces,'334151'),('R',w*[-1,-1,1]+[-390,362,0],g.faces,'334151')]
orig=pickle.load(open('imx.pkl','rb'))+duct
def kit(r=[]):
 D['kit']=mesh(orig+r);ray.static['kit']=tri(*D['kit'])
kit()
def eye(x=30,y=328,z=-193,a=-127,b=4,l=3.3):
 p=np.array([x,y,z]);a,b=np.radians([a,b]);return p,p+230*np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),-np.sin(b)]),np.degrees(2*np.arctan(2.784/l))
if __name__=='__main__':
 ray.init(np.array([125,125]));im=Image.new('RGB',(1200,750),'white');d=ImageDraw.Draw(im)
 for j,(y,z)in enumerate([(330,-192),(330,-198),(330,-185),(302,-193),(270,-193),(200,-193),(338,-195),(340,-201),(310,-198)]):
  x=int(j%3*400);yy=j//3*250
  im.paste(render(eye(30,y,z,-90-np.degrees(np.arctan2(y-155,225))),400,225),(x,yy));d.text((x,yy+225),str((y,z)),font=font(16),fill='black')
 im.save('side4/try.jpg')
