from lookcompare import *
from vtk.util import numpy_support as vn
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as pl
from matplotlib import font_manager as fm
for q in ['Bold','Regular','Medium']:fm.fontManager.addfont('/usr/share/fonts/noto/NotoSans-'+q+'.ttf')
pl.rcParams['font.family']='Noto Sans'
face='#d06340';bg='#f2f5f7';outdir=root/'outputs'/'DownDraft mockups';outdir.mkdir(exist_ok=True)
def cad(items,eye,target,sc,w,h,shadow=True):
 win=vtk.vtkEGLRenderWindow();win.SetOffScreenRendering(1);win.SetSize(w,h);win.SetMultiSamples(0 if shadow else 4)
 ren=vtk.vtkRenderer();win.AddRenderer(ren);ren.SetBackground(rgb(bg))
 for m,c in items:
  a=actor(m,c);p=a.GetProperty();p.SetAmbient(.35);p.SetDiffuse(.72);p.SetSpecular(.125);p.SetSpecularPower(35)
  ren.AddActor(a)
 cam=ren.GetActiveCamera();cam.SetPosition(*eye);cam.SetFocalPoint(*target);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(sc);ren.ResetCameraClippingRange()
 kit=vtk.vtkLightKit();kit.SetKeyLightIntensity(.84);kit.SetKeyLightAzimuth(-30);kit.SetKeyLightElevation(36);kit.SetKeyLightWarmth(.53);kit.SetFillLightWarmth(.47);kit.SetKeyToFillRatio(3.1);kit.SetHeadLightWarmth(.50);kit.SetKeyToHeadRatio(5.1);kit.AddLightsToRenderer(ren)
 if shadow:
  ren.UseSSAOOn();ren.SetSSAORadius(2.95);ren.SetSSAOBias(.04);ren.SetSSAOKernelSize(96);ren.SetSSAOBlur(True)
 snap=vtk.vtkWindowToImageFilter();snap.SetInput(win);snap.ReadFrontBufferOff();snap.ShouldRerenderOff();win.Render();snap.Modified();snap.Update()
 b=vn.vtk_to_numpy(snap.GetOutput().GetPointData().GetScalars()).reshape(h,w,3)[::-1].copy()
 win.Finalize();return b
def sheet(view,names,scale=1,shadow=True):
 w,h,dist=(1380,740,18.8) if view=='Edge' else (880,1110,44.4)
 org='0' in names
 if view=='Angle':w,h,dist=1480,800,22.8
 if view=='Edge':eye,target=(0,-345,16.85),(0,-14,16.85)
 elif view=='Angle':eye,target=(108,-340,-66),(-1.95,-19,17)
 else:eye,target=(0,-370,39.2),(0,-15,39.2)
 heads={'0':'Current V16','A':'Closed rims','B':'Rounded corners','C':'Chamfered corners'}
 if len(names)==4:ncol=2;nrow=2
 else:ncol=len(names);nrow=1
 fig=pl.figure(figsize=(ncol*5.55,nrow*5.55*h/w+nrow*.60+.16),facecolor=bg)
 wd,ht=fig.get_size_inches()
 bits=parts(1)
 for i,v in enumerate(names):
  bits[7]=(tm.load('clean16.stl' if v=='0' else f'concept{v}.stl'),face)
  print('drawing',v,view,flush=True)
  xx=(i%ncol)/ncol; yy=1-(i//ncol+1)*(ht-.16)/ht/nrow
  hh=5.55*h/w/ht;cy=yy+hh+.204/ht
  ax=fig.add_axes([xx,yy,1/ncol,hh]);ax.imshow(cad(bits,eye,target,dist,int(w*scale),int(h*scale),shadow),interpolation='lanczos');ax.set_axis_off()
  fig.text(xx+.5/ncol,cy,('' if v=='0' else v+'    /    ')+heads[v],weight='bold',fontsize=14.4,ha='center',va='center',color='#1c354a' if v=='0' else '#104e51')
 for c in range(1,ncol):fig.add_artist(matplotlib.lines.Line2D([c/ncol]*2,[.035,.969],color='#cfdae0',lw=.9))
 if nrow==2:fig.add_artist(matplotlib.lines.Line2D([.018,.982],[.5+.08/ht]*2,color='#cfdae0',lw=.9))
 tag={'Edge':'Lower edge','Front':'Fronts','Angle':'Underside'}[view]
 if scale>=1:fig.savefig(outdir/(tag+'.png'),dpi=190,facecolor=bg)
 fig.savefig('look'+view+'.png',dpi=(92 if ncol==2 else 71),facecolor=bg)
 pl.close(fig)
if __name__=='__main__':
 for view in sys.argv[1:]:sheet(view,'0ABC' if view!='Front' else 'ABC',1.23,view!='Angle')
