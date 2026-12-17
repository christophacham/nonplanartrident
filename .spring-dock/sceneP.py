from model import *
import pickle
sys.path.insert(0,str(S.work))
import render as render
from PIL import Image,ImageDraw,ImageFont
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
keep=pickle.load(open(S.work/'scene.pkl','rb'))
ref={(tag,col):obj for (tag,col),obj in keep.items()if tag in ['Post','Idler','Lever','Head','Caddy']}
del keep
fx,mv,tr=bodies()
def addSpring(h):
 # 3D helical centerline between hooks with extension varying along guide
 a=r0+slide(h);b=r1
 e=(b-a)/np.linalg.norm(b-a);w=np.array([e[2],0,-e[0]]);v=np.array([0,1.,0.])
 t=np.linspace(0,2*pi*27,27*20+1)
 helix=a+np.outer(np.linspace(4.1,np.linalg.norm(b-a)-4.1,len(t)),e)+np.outer(2.3*np.cos(t),w)+np.outer(2.3*np.sin(t),v)
 hookA=np.array([a+.1*e+2.3*(np.sin(i)*e+np.cos(i)*w)for i in np.linspace(2.498,2*pi,24)])
 hookB=np.array([b-.1*e+2.3*(np.sin(i)*e+np.cos(i)*w)for i in np.linspace(0,3.785,24)])
 return np.vstack((hookA,helix,hookB))
def wire(coords):
 p=vtk.vtkPoints();p.SetData(numpy_to_vtk(coords,deep=True))
 line=vtk.vtkCellArray();line.InsertNextCell(len(coords))
 for j in range(len(coords)):line.InsertCellPoint(j)
 obj=vtk.vtkPolyData();obj.SetPoints(p);obj.SetLines(line)
 tub=vtk.vtkTubeFilter();tub.SetInputData(obj);tub.SetRadius(.20);tub.SetNumberOfSides(10);tub.CappingOn()
 tri=vtk.vtkTriangleFilter();tri.SetInputConnection(tub.GetOutputPort());tri.Update();m=tri.GetOutput()
 return tm.Trimesh(vtk_to_numpy(m.GetPoints().GetData()),vtk_to_numpy(m.GetPolys().GetData()).reshape(-1,4)[:,1:],process=False)
clr={'contact pin':'84E4D7','roller':'C8D2DB','shuttle':'C81A28','striker':'EC9B27'}
mech={(tag+'/'+name,clr.get(name,col)):render.normals(mesh(g,.01)) for tag,L in [('a',fx),('b',mv),('c',tr)]for name,g,col in L}
ref.update(mech)
for nm in ('sideR','crown'):
 ref['c/'+nm,'D88E27']=render.normals(mesh(cq.Shape.importBrep(str(here/(nm+'.brep'))),.018))
def center(h,x,y,i):
 rr={}
 for (n,col),m in ref.items():
  if n in ['Post','Idler']:p=T(-offset)
  elif n in ['Head','Caddy','Lever']:p=T(delta+[x,y,0])@(S.rot(i) if n=='Lever' else T([0,10*sin(radians(i))+1.744*(1-cos(radians(i))),0]) if n=='Caddy' else np.eye(4))
  else:p=T(slide(h)) if n.startswith('b/') else T([x,y,0]) if n.startswith('c/') else np.eye(4)
  rr[n,col]=m.copy().apply_transform(p)
 rr['spring','9AAEC3']=wire(addSpring(h))
 return rr
def draw(scene,eye,pt,h,dim,s=1):return render.view(scene,eye,np.array(pt),h,dim,s)
def thumbs():
 q=center(0,0,0,0)
 grid=Image.new('RGB',(4*358,2*332),'white')
 for j,eye in enumerate([[.53,1,.27],[-.4,1,.2],[-.05,1,.02],[.37,-1,.2],[-.5,-1,.32],[1,-.58,.21],[-.8,1,.35],[.52,1,-.49]]):
  near={k:m for k,m in q.items()if k[0] not in (['Post','Head','Caddy','Idler']if j<=2 else ['Post','Idler'] if j>5 else [])}
  grid.paste(draw(near,eye,[26,15,111]if j<3 else [31,25,98],86 if j<3 else 62,(358,332)),((j%4)*358,(j//4)*332))
 grid.save(here/'thumb.png')
if __name__=='__main__':thumbs()
