from camcompare import *
setkit(True); cc[2]=newC
source=Path('internalstress.py').read_text().split('np.savez')[0]
source=source.replace('from insview import *','').replace('res=[];bc={}','res=[];bc={};tip=[]').replace(" res.append(fixed&bc[xy[1]]&hit(static['head'],d)&hit(tri(*mobile(xy))))",''' mob=tri(*mobile(xy))
 res.append(fixed&bc[xy[1]]&hit(static['head'],d)&hit(mob))
 pp=np.array([[-195.004,153.251,-205.7]+d+[dx,dy,0] for dx,dy in [(0,0),(0,1),(0,-1),(1,0),(-1,0)]])
 rays=[project(*cam)for cam in cc]
 p0=np.repeat([p for p,R,F in rays],len(pp),axis=0);dirs=np.tile(pp,(len(cc),1))-p0
 ok0=np.array([np.all(abs(((pp-p)@R.T)[:,:2])<((pp-p)@R.T)[:,2:]*F,axis=1)for p,R,F in rays])
 for sc,shift in [(static['fixed'],0),(ray.static['kit'],0),(static['head'],d),(static['beam'],[0,d[1],0]),(mob,0)]:
  ok0&=(cast(sc,p0-shift,dirs)['tfar']>.99999).reshape(len(cc),-1)
 tip.append(ok0[:,0])''')
exec(source)
np.savez('choices',arr=res,tips=tip)
