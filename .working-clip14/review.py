from fit import *
from clips import *
sys.path.insert(0,str(base.parent/".working-dock"))
import render as R
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(base.parent/'.working-dock'))
from trimesh.transformations import translation_matrix as T
outdir=base.parent/'outputs/R2 250/V14 inside clips'
hardware=pickle.load(open(base.parent/'.working-servo/dock.pkl','rb'))
rails={}
def normal(m):return R.normals(m)
for j,n,c,b,m in S.hw(10):
 if j in [479,488,480,499,500,501,126,41,42,349,668,487,482]:
  rails[j]=normal(m)
q=harness();wireParts={('clip'+str(j),('0dd8c3' if j==0 else 'ef2527')):normal(mesh(g))for j,(n,g,c) in enumerate(q)}
def render(key,g,eye,pt,h,w=550,height=425,ss=1):
 pic=R.view(g,eye,np.array(pt),h,(w,height),ss)
 pic.save(base/(key+'.png'));pic.thumbnail((414,355));pic.save(base/(key+'S.png'))
def group(items,servo=False):
 g={('rail'+str(j),'364553' if j not in [499,500,501] else '51616b'):rails[j] for j in items}
 g.update(wireParts)
 if servo:g.update(hardware)
 return g
def cutaway():
 a=clip()
 # Extrusion coordinates as measured on the lower channel of the left rail
 slot=[(-9,0),(-3,0),(-3,2),(-6,2),(-6,2.94),(-2.94,6),(-.52,6),(0,6.3),(.52,6),(2.94,6),(6,2.94),(6,2),(3,2),(3,0),(9,0),(10,1),(10,7),(8,7),(8,4),(7.06,4),(4,7.06),(4,9.48),(3.7,10),(4,10.52),(4,12.94),(7.06,16),(8,16),(8,13),(10,13),(10,19),(9,20),(3,20),(3,18),(6,18),(6,17.06),(2.94,14),(.52,14),(0,13.7),(-.52,14),(-2.94,14),(-6,17.06),(-6,18),(-3,18),(-3,20),(-9,20),(-10,19),(-10,13),(-8,13),(-8,16),(-7.06,16),(-4,12.94),(-4,10.52),(-3.7,10),(-4,9.48),(-4,7.06),(-7.06,4),(-8,4),(-8,7),(-10,7),(-10,1)]
 # Working face uppermost, profile front at Y = 0
 g=xz([(x,-z) for x,z in slot],0,39).cut(cyl((0,-1,-10),Y,2.1,42))
 c=a.rotate((0,0,0),X,-90)
 h={('clip','f1201f'):normal(mesh(c)),('profile','34424f'):normal(mesh(g)),('cable','13DCC1'):normal(mesh(cyl((0,-4.5,-3),Y,1.6,48)))}
 return h
if __name__=='__main__':
 a=clip()
 render('one',{('clip','ec2429'):normal(mesh(a))},[.88,-1,1.45],[0,1,5],15)
 render('shape',{('clip','ec2429'):normal(mesh(a))},[.8,1.12,1.5],[0,1,5],15)
 render('cut',cutaway(),[.63,-1,.64],[0,7,-6],24)
 render('face',cutaway(),[.13,-1,.18],[0,3,-3],14)
 render('up',group([488,480],True),[.93,.18,-.69],[-390,196,-46],131,915,335)
 render('turn',group([488,479,487,41,42]),[1,-.36,-.45],[-385,371,-68],112,518,529)
 render('drop',group([488,479,487,41,42,499,500,501,482]),[1,-.24,.15],[-379,390,-273],540,222,720)
 render('mounted',group([488,480],True),[1,.46,-.67],[-380,42,-46],92,640,448)
