from insview import *
import insview
from pathlib import Path
out=Path('../outputs/R2 250/IMX415 CEF');out.mkdir(exist_ok=True)
v,f=D['fixed']
def same(x):return np.rint(255*v[:,6:]).astype(int)@[65536,256,1]==int(x,16)
kill=(v[:,1]>402.998)&(v[:,1]<406.002)&same('232c35')&(v[:,0]>=-386.502)&(v[:,0]<=-3.498)&(v[:,2]>=-506.502)&(v[:,2]<=-33.498)
kill[427292:427568]=True
# Rear panel retained.
data=Path('internalstress.py').read_text()
exec("bedcolors="+data.split("bedcolors=")[1].split("static['fixed']")[0])
original=v.copy()
def bed(z=-213.4):
 v=original.copy();v[~keep,2]+=z+213.4
 D['fixed']=v,f;ray.static['fixed']=tri(v,f)
bed()
lights=[r for r in rec if r[0].startswith('L')]
cover=tm.creation.box([77.6,22.4,310]);cover.apply_translation([-277.8,368.4,-342])
def kit(ex=[]):
 insview.rec=lights+[('Cover',cover.vertices,cover.faces,'313f49')]+ex
 D['kit']=fitmesh();ray.static['kit']=tri(*D['kit'])
kit()
def cam(p,a,b,mm):
 a,b=np.radians([a,b]);p=np.array(p);d=np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),-np.sin(b)])
 return p,p+d*250,np.degrees(2*np.arctan(2.784/mm))
def matrix(cands,filename,xy=[125,125]):
 ray.init(np.array(xy));im=Image.new('RGB',(1200,250*((len(cands)+2)//3)),'white');pen=ImageDraw.Draw(im)
 for j,c in enumerate(cands):
  p,t,h=cam(*c);m=render((p,t,h),400,225);x,y=j%3*400,j//3*250
  im.paste(m,(x,y));pen.text((x+3,y+225),str(j)+'  '+str(c),font=font(14),fill='black')
 im.save(filename)
if __name__=='__main__':
 cands=[([-350,-54,-198],34,9,3.6),([-40,-54,-198],-34,9,3.6),([-195,-140,-102],0,24,4),
 ([-355,-66,-112],34,27,3.5),([-35,-66,-115],-34,27,3.5),([-195,348,115],180,60,4),
 ([-112,412,-197],197,10,3.2),([-110,450,-192],195,10,3.6),([-220,430,-199],175,10,3.4),
 ([-330,430,-240],153,0,3.2),([-455,310,-192],118,10,3.2),([65,310,-192],-118,10,3.2),
 ([-195,80,158],0,77,4),([-270,315,180],155,67,4),([-195,-82,-191],0,13,3.2)]
 matrix(cands,'itest.jpg')
