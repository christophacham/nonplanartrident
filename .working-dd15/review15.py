from common import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch
import shapely as sp
from shapely.geometry import Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':'#182D3F'})
navy='#172E40';ink='#273D50';red='#E36740';steel='#d3dce5';duct='#40586c';car='#8985b4';gold='#e9b94e';paper='#f2f5f7';bg='#ffffff'
def section(g,a,x,col):
 n=np.array([1.,0.,0.])
 if isinstance(g,tm.Trimesh):
  lines=tm.intersections.mesh_plane(g,n,x*n)[:,:,[1,2]]
  geos=list(sp.polygonize(sp.get_parts(sp.set_precision(sp.MultiLineString(lines.tolist()),.00001))).geoms)
 else:
  planar=cq.Face.makePlane(220,220,(x*n).tolist(),n.tolist())
  sec=g.intersect(planar);geos=[]
  for f in sec.Faces():
   def loop(w):return [v.toTuple()[1:] for v in w.sample(.003)[0]]
   geos.append(Polygon(loop(f.outerWire()),[loop(w) for w in f.innerWires()]))
 for p in geos:
  if p.area<.000001:continue
  c=p.representative_point();level=sum(Polygon(pp.exterior).contains(c) for pp in geos)
  if isinstance(g,tm.Trimesh) and level%2==0:continue
  p=sp.orient_polygons(p)
  xy=MPath.make_compound_path(*[MPath(np.array(l.coords),closed=True) for l in [p.exterior,*p.interiors]])
  a.add_patch(PathPatch(xy,fc=col,ec=ink,lw=.65,joinstyle='round',zorder=2))
def label(x,y,t,size=13,color=navy,wt='normal',ha='left'):fig.text(x,y,t,fontsize=size,color=color,weight=wt,ha=ha,va='center')
def mark(a,xy,xytext,t,ha='left'):
 a.annotate(t,xy=xy,xytext=xytext,ha=ha,va='center',fontsize=10.5,color=ink,fontweight='bold',zorder=6,bbox=dict(boxstyle='round,pad=.24',fc='white',lw=0,alpha=.97),arrowprops=dict(arrowstyle='-|>',lw=1.25,color=ink,shrinkA=0,shrinkB=1))
fig=plt.figure(figsize=(12,8),facecolor=paper)
label(.04,.95,'DownDraft 4010    /    Lower cover retention',21,wt='bold')
for i,(cl,title) in enumerate([(red,'Front cover'),(duct,'4010 duct'),(steel,'Lower screw'),(car,'Carriage'),(gold,'Insert, illustrative')]):
 x=[.044,.23,.41,.60,.764][i];y=.89
 fig.add_artist(FancyBboxPatch((x,y-.009),.022,.018,transform=fig.transFigure,boxstyle='round,pad=.002,rounding_size=.003',lw=.6,ec=ink,fc=cl));label(x+.032,y,title,11,ink,'bold')
for j in (0,1):
 yt=.82-.386*j
 label(.04,yt,['V14    /    M3 × 35   ·   The head passes through the cover','V15    /    M3 × 40   ·   The head clamps the cover against the duct'][j],14,wt='bold')
 ax=fig.add_axes([.04,yt-.312,.92,.28]);ax.set(xlim=(-31,23.4),ylim=(13.95,24.95),aspect='equal');ax.set_axis_off()
 ax.add_patch(Rectangle((-31,13.95),54.4,11,fc=bg,lw=0))
 c=cover() if j==0 else cq.importers.importStep(str(out/'DD15 - captive front cover.step')).val()
 b=current(2) if j==0 else cq.Shape.importBrep('s1.brep')
 for g,cl in [(current(26),car),(c,red),(mk(37),duct),(b,steel)]:section(g,ax,15.135,cl)
 for z in (17.315,20.605):
  ax.add_patch(Rectangle((16.6,z),4,.97,ec=ink,fc=gold,lw=.6,zorder=4))
 ax.plot([-30.9,23.3],[19.445]*2,color='#6c8090',lw=.75,dashes=(4,4),zorder=3)
 ax.annotate('',xy=(14.6,19.445),xytext=(19.31,19.445),arrowprops=dict(arrowstyle='<->',shrinkA=0,shrinkB=0,lw=1.5,color='#19364c'),zorder=4)
 if not j:
  mark(ax,(-19.65,18.15),(-30,15.15),'Open passage')
  mark(ax,(-15.66,21.6),(-13.9,23.64),'Duct seat')
 else:
  mark(ax,(-20.68,21.5),(-29.95,23.55),'New screw seat')
  mark(ax,(-18,17.3),(-14.8,15.24),'5 mm integral shoulder')
  mark(ax,(18.8,17.6),(22.45,15.24),'M3 insert',ha='right')
 mark(ax,(16.7,19.43),(22.4,23.59),['4.70 mm reach','4.71 mm reach'][j],ha='right')
 ax.text(-30.15,19.82,'FRONT  →',fontsize=8,weight='bold',color=ink,zorder=6)
label(.04,.063,'Section 1 mm inboard of right axis. Reach starts at the carriage face. A 4 mm insert seated flush from the rear is shown for reference.',10.4,ink)
label(.04,.031,'Confirm insert location and screw engagement on the actual toolhead before use.',10.4,ink)
fig.savefig(out/'Lower screw section.png',dpi=190,facecolor=paper);fig.savefig('section.png',dpi=83,facecolor=paper)
