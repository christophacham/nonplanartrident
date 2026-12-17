exec(open('review15.py').read().split('fig=plt.figure')[0])
from align import *
origsect=section
def section(g,ax,x,col):
 print(x,col,flush=True)
 return origsect(g if isinstance(g,tm.Trimesh) else mesh(g,.003),ax,x,col)
def std(i):return cq.Shape.importBrep(f'default{i}.brep')
fig=plt.figure(figsize=(12,8.05),facecolor=paper)
label(.04,.95,'DownDraft 4010    /    What holds the cover at the top?',20,wt='bold')
for i,(cl,title) in enumerate([(red,'Cover'),(duct,'Duct'),(steel,'Screw'),('#72978d','Hotend mount'),(car,'Carriage'),(gold,'Insert')]):
 x=[.044,.175,.305,.441,.658,.819][i];y=.895
 fig.add_artist(FancyBboxPatch((x,y-.009),.022,.018,transform=fig.transFigure,boxstyle='round,pad=.002,rounding_size=.003',lw=.6,ec=ink,fc=cl));label(x+.032,y,title,10.8,ink,'bold')
for j in [0,1]:
 yt=.826-.347*j
 label(.04,yt,['Stock V4    /    Front access','V16    /    Same Ø6 mm opening'][j],13,wt='bold')
 ax=fig.add_axes([.04,yt-.287,.586,.26],facecolor=bg)
 ax.set(xlim=(-31,31),ylim=(63,80.75),aspect='equal',xticks=[],yticks=[])
 for f in ax.spines.values():f.set_visible(False)
 c=[ref(37),vc][j];mt=[ref(42),current(4)][j]
 d=[ref(41),mk(37)][j];b=[std(36),moved(1)[0]][j];ca=[ref(10),current(26)][j]
 for g,cl in [(ca,car),(c,red),(mt,'#72978d'),(d,duct),(b,steel)]:section(g,ax,16.135,cl)
 ax.plot([-30.2,30],[71.055]*2,color='#476781',lw=.65,dashes=(5,4),zorder=3)
 mark(ax,(2.59,73.32),(-3,78.6),'Duct seat','right')
 mark(ax,(-24,71.08),(-29,65.3),'Open path')
 mark(ax,(27.55,71),(29,65.3),'M3×25 tip','right')
label(.646,.826,'V16    /    Vertical cover screw',13,wt='bold')
ax=fig.add_axes([.646,.18,.313,.61],facecolor=bg)
ax.set(xlim=(-24.7,-9.7),ylim=(65,82.5),aspect='equal',xticks=[],yticks=[])
for f in ax.spines.values():f.set_visible(False)
q,p=components(1)
for g,cl in [(vc,red),(current(4),'#72978d'),(p,gold),(q,steel)]:section(g,ax,10.6435,cl)
mark(ax,(-17.7,79.2),(-24.1,81.3),'M3×6 button head')
mark(ax,(-19.49,72.90),(-24.1,67.4),'M3 heat-set insert')
label(.041,.128,'The upper front screws seat deep in the ducts. The two vertical screws secure the orange cover to the hotend mount.',11,ink,'bold')
label(.041,.082,'Sections through the right side. Both sides were checked. V16 shows the front screw centered on the carriage bore.',10.6)
label(.041,.045,'A flush 4 mm insert gives about 3.2 mm nominal overlap with the vertical M3×6. Threads and heat-set deformation are omitted.',10.3)
fig.savefig(out/'Upper fastener comparison.png',dpi=185,facecolor=paper);fig.savefig('top16ps.png',dpi=85,facecolor=paper)
