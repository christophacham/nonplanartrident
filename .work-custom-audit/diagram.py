import re,matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path
out=Path('../outputs/R2 250/M3 audit')
fig=plt.figure(figsize=(10,5.15),facecolor='white')
a=fig.add_axes([.025,.045,.59,.78]);a.axis('off');a.set_aspect('equal');a.set_xlim(-201,-33);a.set_ylim(-514,-399)
for path in re.findall(r'<path d="([^"]+)',Path('eco.svg').read_text()):
 p=[(float(y),-float(x)) for x,y in re.findall(r'[ML]([^,]+),([^ ]+)',path)]
 if p:a.plot(*zip(*p),color='#1c3542',lw=.85)
blue='#007870';orange='#bf4319'
for x,z in [(-142.81,-434.39),(-117.38,-476.29),(-94.08,-432.31)]:
 a.add_patch(Circle((x,z),4.1,color=blue,alpha=.22));a.add_patch(Circle((x,z),4.1,fill=False,color=blue,lw=2))
for x,z,dx,dz in [(-185,-414.51,-13,0),(-105.51,-500,0,-12),(-49.17,-500,0,-12)]:
 a.annotate('',(x,z),(x+dx,z+dz),arrowprops=dict(arrowstyle='-|>',lw=2.3,color=orange,mutation_scale=16));a.add_patch(Circle((x,z),2,color=orange))
fig.text(.05,.904,'Eco Turbo  /  rear bracket',size=20,weight='bold',color='#182d3a')
fig.text(.05,.853,'Trident R2 250   •   Tab 41   •   View from inside the printer',size=10,color='#526877')
for y,col,head,detail in [(.68,orange,'3 × M5 to the frame','Two into the bottom rail\nOne into the centre upright\n\nØ5.4 mm clearance holes\nM5 × 10 screws and T-nuts'),(.31,blue,'3 × M3 to the bracket','Blower mounting bosses\nØ3.4 mm clearance holes\nM3 × 8 kit screws\nNo T-nuts at this joint')]:
 fig.text(.635,y,head,size=14,weight='bold',color=col)
 fig.text(.635,y-.045,detail,size=11,color='#1c3542',va='top',linespacing=1.35)
fig.savefig(out/'Eco mounting points.png',dpi=170)
fig.savefig('preview.png',dpi=85)
