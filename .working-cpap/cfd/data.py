from summary import *
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt,colors
out=Path('../../outputs/R2 250/CPAP prototype')
cases=['Q60','M110','Q160','Q110']
table=[];data={}
for n in cases:
 cd,ui=case(n,210,False)
 table.append([n]+[round(float(v),4) for v in [cd['Q'],cd['net'],cd['L'],cd['R'],cd['dp'],cd['ring'],*cd['sectors']]])
 x,y=np.meshgrid(np.linspace(-16,16,321),np.linspace(-16,16,321))
 v=ui((x,y,x*0-.29));speed=np.linalg.norm(v,axis=2)
 data[n]=cd
 np.savez_compressed(n+'plot.npz',V=v,s=speed)
with open(out/'Head CFD.csv','w') as f:
 w=csv.writer(f);w.writerow(['Case','Imposed lpm','Net outlet lpm','Left lpm','Right lpm','Inlet total pressure Pa','Annulus mean mps','Right','Rear right','Rear','Rear left','Left','Front left','Front','Front right']);w.writerows(table)
Path('stats.json').write_text(json.dumps(data,indent=1))
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':'#152538','axes.labelcolor':'#35455c','font.size':11,'xtick.color':'#415168','ytick.color':'#415168'})
fig=plt.figure(figsize=(13.4,6.65),facecolor='#f5f7f8')
fig.text(.048,.91,'Air speed at the print surface',fontsize=22,fontweight='bold')
fig.text(.049,.848,'DownDraft   /   Bambu 0.4 mm      •      0.20 mm nozzle gap      •      Sampled 0.55 mm above the bed      •      Rear is up',fontsize=11.5)
axs=[]
for i,n in enumerate(cases[:3]):
 g=np.load(n+'plot.npz')
 ax=fig.add_axes([.049+i*.292,.245,.255,.514]);axs.append(ax)
 cd=data[n]
 im=ax.imshow(g['s'],origin='lower',cmap='magma',extent=(-16.05,16.05,-16.05,16.05),vmin=0,vmax=16)
 ax.set_xticks([-12,-6,0,6,12]);ax.set_yticks([-12,-6,0,6,12] if i==0 else [])
 for r in [2,4]:
  ax.add_patch(plt.Circle((0,0),r,fill=False,edgecolor='#f9ffff',lw=.8,alpha=.9,ls='--'))
 ax.add_patch(plt.Circle((0,0),.64,fc='#07131c',ec='white',lw=.8))
 ax.set_title('%d L/min'%cd['Q'],loc='left',weight='bold',pad=11,fontsize=13)
 fig.text(.049+i*.292,.158,'%.2f m/s'%cd['ring'],fontsize=16,fontweight='bold')
 fig.text(.049+i*.292,.12,'Mean in the 2–4 mm ring',fontsize=10.5)
 for sp in ax.spines.values():sp.set_visible(False)
cb=fig.colorbar(im,cax=fig.add_axes([.92,.245,.013,.514]),ticks=[0,4,8,12,16]);cb.set_label('m/s');cb.outline.set_visible(False)
fig.text(.049,.042,'X and Y in mm from the nozzle. OpenFOAM • 304,497 cells • imposed inlet flow • blower output unmeasured.',fontsize=10,color='#536570')
fig.savefig(out/'Nozzle airflow.png',dpi=165)
fig.savefig('flowview.png',dpi=75)
