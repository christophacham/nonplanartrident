import trimesh,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,sys
from matplotlib.patches import Polygon as Pg
G='geometry/cones/A1 mini - Clearance cones parts - '
T=np.array([-30.624,-99.799,-263.2])
def L(n,dx=0):
    m=trimesh.load(G+n+'.stl'); m.apply_translation(T+[dx,0,0]); return m
parts={'C3':L('C3 sock - Purple C3 v3'),'5015':L('C3 sock - 5015 housing'),'imp':L('C3 sock - Impeller')}
for n in ['Nozzle','Heater','Nozzleholder','Hotendholder','Heatsink','Rubber_Piece','Silicone_Sock','Toolhead Block','Hotend Fan Housing','Extruder Module','Extruder Front Cover','Clip']:
    parts[n]=L('Stock - '+n,-120)
col={'C3':'purple','5015':'k','imp':'gray','Silicone_Sock':'orange'}
def draw(ax,normal,origin,ix,iy,title):
    for k,m in parts.items():
        s=m.section(normal,origin)
        if s is None: continue
        for e in s.discrete:
            ax.fill(e[:,ix],e[:,iy],fc=col.get(k,'lightgray'),ec=col.get(k,'gray'),lw=.3,alpha=.6)
    ax.set_aspect('equal');ax.set_title(title,fontsize=8);ax.grid(lw=.2)
fig,axs=plt.subplots(2,3,figsize=(18,12))
draw(axs[0,0],[1,0,0],[0,0,0],1,2,'X=0 (Y-Z through nozzle)')
draw(axs[0,1],[0,1,0],[0,0,0],0,2,'Y=0 (X-Z through nozzle)')
draw(axs[0,2],[1,0,0],[-15,0,0],1,2,'X=-15 (through blower outlet)')
for a,z in zip(axs[1],[1.0,3.0,8.0]):
    draw(a,[0,0,1],[0,0,z],0,1,f'Z={z}')
for a in axs.flat: a.plot(0,0,'r+',ms=10)
axs[0,0].set_ylim(-3,40);axs[0,1].set_ylim(-3,40);axs[0,2].set_ylim(-3,40)
plt.tight_layout();plt.savefig('work/sections.png',dpi=110)
