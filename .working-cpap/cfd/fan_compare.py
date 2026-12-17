import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.colors import Normalize
import csv
from pathlib import Path
from analysis import Case
from summary import case
out=Path('../../outputs/R2 250/CPAP prototype')
fan=Case('../../.working-dd15/flow20/BB')
fine=Case('../../.working-dd15/flow20/FB')
grid=np.linspace(-14,14,281)
x,y=np.meshgrid(grid,grid);f=np.linalg.norm(fan.layer(x,y),axis=2)
s=[('Dual 4010',fan.q.sum(),fan.ring(),f)]
for name in ['Q60','M110','Q160']:
 d,ui=case(name,210,False)
 s.append(('CPAP',d['Q'],np.array(d['sectors']),np.linalg.norm(ui((x,y,np.full_like(x,-.29))),axis=2)))
with open(out/'4010 vs CPAP.csv','w') as fd:
 w=csv.writer(fd)
 w.writerow(['Method','Total L/min','Ring mean m/s','Change from 4010 base %','Minimum sector m/s','Right','Rear right','Rear','Rear left','Left','Front left','Front','Front right'])
 for title,q,sec,img in s:
  w.writerow([title]+[round(v,4) for v in [q,sec.mean(),100*(sec.mean()/fan.ring().mean()-1),sec.min(),*sec]])
 w.writerow(['Dual 4010 finer mesh (sensitivity only)',round(fine.q.sum(),4),round(fine.ring().mean(),4),'']+[round(v,4) for v in [fine.ring().min(),*fine.ring()]])
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':'#172c40','xtick.color':'#304d64','ytick.color':'#304d64','font.size':10})
fig=plt.figure(figsize=(13,6.1),facecolor='#f6f8f9')
fig.text(.044,.899,'DownDraft  /  Dual 4010 vs CPAP',fontsize=21,weight='bold')
fig.text(.044,.831,'Air speed 0.55 mm above the bed   ·   Bambu 0.4 mm nozzle   ·   0.20 mm gap   ·   Rear at top',color='#415b71',fontsize=12)
for i,(name,q,t,v) in enumerate(s):
 left=.044+i*.227
 a=fig.add_axes((left,.337,.205,.205*13/6.1))
 im=a.imshow(v,extent=(-14.05,14.05,-14.05,14.05),origin='lower',norm=Normalize(0,16),cmap='magma')
 for r in (2,4):a.add_patch(plt.Circle((0,0),r,fill=False,edgecolor='white',lw=.83,linestyle='--'))
 a.add_patch(plt.Circle((0,0),.67,fc='#142438',ec='white',lw=.85))
 a.set_xticks([]);a.set_yticks([])
 a.set_title(name+'  ·  '+('%.1f'%q if not i else '%d'%q)+' L/min',loc='left',fontweight='bold',fontsize=12,pad=8)
 for k in a.spines.values():k.set_visible(False)
 fig.text(left,.273,'%.2f m/s'%t.mean(),weight='bold',fontsize=16)
 fig.text(left,.218,'Reference  ·  60 Pa per inlet' if i==0 else '%+.0f%%  vs dual 4010'%(100*(t.mean()/s[0][2].mean()-1)),color='#066b66' if i>1 else '#465e73',weight='bold',fontsize=10)
cax=fig.add_axes((.944,.337,.011,.205*13/6.1))
cb=fig.colorbar(im,cax=cax,ticks=[0,4,8,12,16]);cb.ax.set_title('m/s',pad=8,fontsize=10);cb.outline.set_visible(False)
fig.text(.044,.123,'Mean speed in the dashed 2–4 mm ring. All four cases use the base nozzle grid. The finer 4010 case gave 5.05 m/s.',fontsize=11)
fig.text(.044,.065,'OpenFOAM estimates with prescribed 4010 pressure and CPAP flow. Actual fan output and cooling rates remain unmeasured.',fontsize=10,color='#425d71')
fig.savefig(out/'4010 vs CPAP.png',dpi=165)
fig.savefig('fanview.png',dpi=80)
