# Finite-element surface stress views, MPa. Use VTK to display the surface of the tetrahedra.
import numpy as np, vtk, sys
from vtk.util import numpy_support as ns
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,Normalize
from matplotlib.cm import ScalarMappable
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyArrowPatch
mpl.rcParams.update({'font.family':'DejaVu Sans','axes.unicode_minus':False})
color=LinearSegmentedColormap.from_list('stress',['#203e69','#146fa0','#17a2a4','#8fcc90','#fee26b','#fa9537','#e64323','#bd1438'])
ink='#142d43'; muted='#486477'; accent='#006c65'
vmax=50.
def surface(name,force,view=0,scale=0.):
 g=np.load(name)
 p=g['p'].T.copy();f=g['f'].T.copy();disp=g['disp'].T*force/30
 t=g['t'].T
 vm=g['vm']*force/30
 # attach actual per-tetrahedron stress to exposed faces
 lookup={tuple(sorted(v)):j for j,v in enumerate(f)}
 ff=np.zeros(len(f))-1
 for nodes in [t[:,[0,1,2]],t[:,[0,1,3]],t[:,[0,2,3]],t[:,[1,2,3]]]:
  for i,row in enumerate(np.sort(nodes,axis=1)):
   j=lookup.get(tuple(row))
   if j is not None:ff[j]=vm[i]
 assert ff.min()>=0
 p+=scale*disp
 m=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(ns.numpy_to_vtk(p,deep=True));m.SetPoints(pts)
 fac=vtk.vtkCellArray();fac.SetData(3,ns.numpy_to_vtkIdTypeArray(f.astype('int64').flatten(),deep=True));m.SetPolys(fac)
 col=(color(np.minimum(1.,ff/vmax))[:,:3]*255).astype('uint8')
 m.GetCellData().SetScalars(ns.numpy_to_vtk(col,deep=True,array_type=vtk.VTK_UNSIGNED_CHAR))
 n=vtk.vtkPolyDataNormals();n.SetInputData(m);n.ConsistencyOn();n.AutoOrientNormalsOn();n.SetFeatureAngle(54);n.Update()
 mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(n.GetOutputPort());mp.SetColorModeToDirectScalars()
 actor=vtk.vtkActor();actor.SetMapper(mp);actor.GetProperty().SetAmbient(.66);actor.GetProperty().SetDiffuse(.38)
 w=vtk.vtkEGLRenderWindow();w.SetOffScreenRendering(1);W,H=1440,770;w.SetSize(W,H);w.SetMultiSamples(4);r=vtk.vtkRenderer();w.AddRenderer(r);r.SetBackground(1,1,1);r.AddActor(actor);cam=r.GetActiveCamera()
 cam.SetPosition(*[(176,-430,230),(125,-448,-225),(-90,-448,270)][view]);cam.SetViewUp(0,0,1);cam.SetFocalPoint(-13,0,18 if view==0 else 12);cam.ParallelProjectionOn();cam.SetParallelScale(68);r.ResetCameraClippingRange()
 w.Render();snap=vtk.vtkWindowToImageFilter();snap.SetInput(w);snap.ReadFrontBufferOff();snap.Update()
 dat=ns.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(H,W,3)[::-1].copy()
 targets=[]
 for point in [(-59.3,-7.7,17.38),(-23.0,3.8,-6.6),(-15.5,-9.4,-17),(27.465,-5,-7),(-59.7,-12,17.6),(0,0,-31.55),(-71.,-15.5,38),(90,0,-10.35)]:
  r.SetWorldPoint(*point,1);r.WorldToDisplay();x,y,z=r.GetDisplayPoint();targets.append((x,H-y))
 w.Finalize()
 return dat,targets
def show(kg):
 force=[156.075,301.749][kg==36]
 fig=plt.figure(figsize=(14.4,10.7),dpi=140)
 def label(x,y,t,size=12,bold=False,c=ink,ha='left'):
  fig.text(x,y,t,size=size,weight='bold' if bold else 'normal',color=c,ha=ha)
 label(.035,.955,'TRIDENT 250     /     REAR CARRIAGE',11,True,accent)
 label(.966,.955,'LINEAR STATIC     /     ASA MODEL',11,True,muted,'right')
 label(.035,.902,'Where the rear arm takes the load',24,True)
 label(.035,.864,f'{kg} kg payload + 2 kg bed     •     30° rear low     •     {force:.1f} N down on the two rod seats     •     Undeformed geometry',13,False,muted)
 old=np.loadtxt('../FullTilt/FE2_2.0.csv',delimiter=',')[-3]
 new=np.loadtxt('C2_2.0.csv',delimiter=',')[-1]
 for i,(title,res,file) in enumerate([('Current arm',old,'../FullTilt/rear30.npz'),('Compact prototype',new,'C2_2.0.npz')]):
  x=.035+.49*i
  label(x,.813,title,17,True)
  label(x,.782,f'{res[1]*force/30:.1f} mm at the seat    /    {res[2]*force/30:.1f} MPa at the 99.9th percentile',11.6,False,muted)
  for j in [0,1]:
   ax=fig.add_axes([x-.015,.46-j*.317,.47,.338]);ax.axis('off')
   im,p=surface(file,force,j);ax.imshow(im)
   ax.text(22,62,['From above','From below'][j],size=10.4,color=muted,va='center')
   def mark(idx,xy,txt,ha='center'):
    ax.annotate(txt,p[idx],xytext=xy,ha=ha,va='center',color=ink,weight='bold',fontsize=11.2,bbox=dict(boxstyle='round,pad=.22',fc='white',ec='none',alpha=.96),arrowprops=dict(arrowstyle='-|>',lw=1.25,color=ink,shrinkA=2,shrinkB=1.5,connectionstyle='arc3,rad=0.06'))
    ax.scatter([p[idx][0]],[p[idx][1]],s=92,facecolors='none',edgecolors='white',linewidth=1.25)
   if i==0 and j==0:mark(1,(720,155),'B   End of rod groove');mark(3,(1090,300),'Load')
   if i==0 and j==1:mark(0,(136,664),'A   Nut mount','left');mark(2,(836,660),'C   Insert hole')
   if i==1 and j==0:mark(6,(662,116),'Twin ribs');mark(3,(1090,300),'Load')
   if i==1 and j==1:mark(4,(158,665),'Nut mount','left');mark(5,(943,667),'26 mm deep beam')
   ax.set(xlim=(0,1440),ylim=(770,0))
 label(.035,.116,'von Mises stress (MPa)',11.5,True)
 ax=fig.add_axes([.28,.116,.667,.015]);bar=fig.colorbar(ScalarMappable(norm=Normalize(0,vmax),cmap=color),cax=ax,orientation='horizontal')
 bar.set_ticks([0,10,20,30,40,50],labels=['0','10','20','30','40','50+']);bar.outline.set_visible(False);bar.ax.tick_params(length=0,labelsize=10,pad=4,colors=ink)
 label(.035,.051,'High stress identifies places to inspect. It cannot establish which layer cracks first. Both plots use the same scale.',11,False,muted)
 label(.035,.024,'Independent tetrahedral analysis, nominal 2 mm mesh. Solid isotropic ASA, fixed rail and nut seats. Hot strength and creep untested.',10.5,False,muted)
 fig.savefig('Stress-'+str(kg)+'kg.png',facecolor='white')
 fig.savefig('preview'+str(kg)+'.png',dpi=72)
 plt.close(fig)
if __name__=='__main__':show(int(sys.argv[1]))
