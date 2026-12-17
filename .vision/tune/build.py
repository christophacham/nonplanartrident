from pathlib import Path
exec(Path('../outputs/R2 250/IMX415 CEF/Source/build.py').read_text().split('out=Path')[0])
s=Path('imx.py').read_text()
exec('case='+s.split('case=')[1].split('def mount(')[0])
setup['G']=([25,353,-203.5],-132,3,4.35)
out=Path('../outputs/R2 250/Forward cooler camera');out.mkdir(exist_ok=True)
def mount(k):
 p,R=axes(k);loc=plane(p,R[:,0],R[:,2]).location
 def at(g):return g.moved(loc)
 a=np.array([10.,389.99970015,0]);n=X
 holes=[a+Z*z for z in [-213,-258]]
 plate=B(a+2*n-235.5*Z-Y*1.5,[15,58,4],1.9,x=Y,n=X)
 base=bridge(a+n*3.5,a+n*26,-226,-227,-248,-248,13)
 arm=bridge(a+n*18,[58,384,0],-227,-226,-248,-242,14)
 pad=at(B([0,-28,56.5],[29,40,6],6.5,x=X,n=Y))
 post=base.fuse(arm).cut(at(B([0,27,55],[160,108,95])))
 g=post.fuse(plate,pad)
 g=g.cut(at(B([0,-35,62],[6.9,11,35],3.4,x=X,n=Y)))
 g=g.cut(at(cyl([0,-65,62],Y,10.5,34)))
 for h in holes:g=g.cut(cyl(h-n,n,1.76,7))
 return g.clean(),holes,n,loc
exec('def items('+s.split('def items(')[1].split('if __name__')[0])
import trimesh as tm
from trimesh.collision import CollisionManager
A=cq.Assembly(name='G above right cooler');rec=[];gg=[]
rail=cq.Shape.importBrep('../.feed43/motion/corner/frame478.brep')
for name,g,c in items('G'):
 assert len(g.Solids())==1 and g.isValid(),(name,len(g.Solids()))
 assert rail.intersect(g).Volume()<1e-4
 for tag,j in gg:
  if (np.minimum(box(g)[1],box(j)[1])-np.maximum(box(g)[0],box(j)[0])).min()>.00001:
   vol=g.intersect(j).Volume()
   if vol>.0001:print('overlap',name,tag,vol)
 gg.append((name,g))
 if name in ('Bracket','Flat washer','Lens hood'):print(name,box(g),flush=True)
 if name=='Bracket':c='109f97';g.exportStep(str(out/'G - bracket.step'))
 A.add(g.Solids()[0],name=name,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]));rec.append((name,*tess(g),c))
pickle.dump(rec,open('tune/G.pkl','wb'));A.export(str(out/'G - right upright mockup.step'))
back=cq.importers.importStep(str(out/'G - right upright mockup.step')).solids().vals();print(len(back),all(g.isValid()for g in back))
kit=CollisionManager()
for name,v,f,c in rec:kit.add_object(name,tm.Trimesh(v,f,process=False))
D=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))
for k in ['head','beam']:
 v,f=D[k];q=v[f,:3]
 lo=q.min(1)+[-125 if k=='head'else 0,-122.451,0];hi=q.max(1)+[125 if k=='head'else 0,127.549,0]
 print(k,min((np.linalg.norm(np.maximum(0,np.maximum(lo-u.max(0),u.min(0)-hi)),axis=1).min(),name) for name,u,ff,c in rec))
m=tm.load('../.work-bed-select/revised/40B Duct - print two.stl')
m.vertices=((m.vertices-[294.5,96,9])[:,[2,1,0]]*[1,1,-1]+[-390,181,-500])*[-1,-1,1]+[-390,362,0]
print('cooler',kit.min_distance_single(m,return_name=True))
for i,n,c,b,m in pickle.load(open('../.working-dd15/hw/10.pkl','rb')):
 if i==478 or 157<=i<=271 or 287<=i<=292 or 334<=i<=346 or b[3]<-10 or b[4]<250 or b[5]<-300 or b[2]>-120:continue
 d=kit.min_distance_single(m)
 if d<15:print(i,n[-23:],d)
