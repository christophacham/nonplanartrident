from common import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as Mp
from matplotlib.patches import PathPatch
import shapely as sp
from shapely.geometry import Polygon
from PIL import Image
def drawpp(p,ax,col,ec):
 p=sp.orient_polygons(p)
 a=Mp.make_compound_path(*[Mp(np.array(l.coords),closed=True) for l in [p.exterior,*p.interiors]])
 ax.add_patch(PathPatch(a,fc=col,ec=ec,lw=.74,joinstyle='round'))
def cadsect(g,d,ax,c,ec):
 p=cq.Face.makePlane(150,150,(0,d,0),(0,1,0))
 for f in g.intersect(p).Faces():
  def loop(w):return [v.toTuple()[::2] for v in w.sample(.002)[0]]
  drawpp(Polygon(loop(f.outerWire()),[loop(w) for w in f.innerWires()]),ax,c,ec)
def meshsect(m,d,ax,c,ec):
 lines=tm.intersections.mesh_plane(m,[0,1,0],[0,d,0])[:,:,[0,2]]
 polys=sp.polygonize(sp.get_parts(sp.set_precision(sp.MultiLineString(lines.tolist()),.00001))).geoms
 for p in polys:
  if sum(Polygon(pp.exterior).contains(p.representative_point()) for pp in polys)%2:drawpp(p,ax,c,ec)
v=cq.importers.importStep(str(out/'DD15 - captive front cover.step')).val()
m=mk(37)
fig=plt.figure(figsize=(11,6.4),facecolor='#f1f5f8')
def label(x,y,t,size=12,col='#182e42',weight='bold',ha='left'):
 fig.text(x,y,t,weight=weight,fontsize=size,va='center',ha=ha,color=col)
label(.04,.94,'V15   /   Inside the lower screw mounts',21)
label(.04,.873,'Rear view of the cover alone',12)
a=fig.add_axes([.04,.549,.92,.28])
a.imshow(Image.open('back0.png'));a.set_ylim(810,455);a.set_axis_off()
for i in [0,1]:
 x=.039+.472*i
 label(x,.50,['1    Cross section through the collar','2    Same cut with the duct fitted'][i],12)
 ax=fig.add_axes([x,.085,.44,.382],facecolor='#ffffff')
 ax.set(xlim=(24,8),ylim=(14.3,23.8),aspect='equal',xticks=[],yticks=[])
 for f in ax.spines.values():f.set_visible(False)
 cadsect(v,-19.3,ax,'#ee7849','#903b20')
 if i:meshsect(m,-19.3,ax,'#364e62','#102638')
 ax.annotate(['Open screw bore','Clearance for duct'][i],xy=[(16.135,19.445),(19.02,19.5)][i],xytext=[(23.64,15.22),(23.6,15.22)][i],fontsize=10,weight='bold',ha='left',color='#142d45',bbox=dict(boxstyle='round,pad=.23',fc='#fff',lw=0),arrowprops=dict(arrowstyle='-|>',color='#102638',lw=1.2))
 if not i:ax.annotate('Joined here',xy=(13.18,19.6),xytext=(8.35,22.35),fontsize=10,weight='bold',ha='right',color='#142d45',bbox=dict(boxstyle='round,pad=.23',fc='#fff',lw=0),arrowprops=dict(arrowstyle='-|>',color='#102638',lw=1.2))
label(.04,.044,'Both sections show the mount on the left of the rear view. The orange cover and blue-grey duct are separate parts.',10,weight='normal')
fig.savefig(out/'Inside review.png',dpi=180);fig.savefig('reportreview.png',dpi=88)
