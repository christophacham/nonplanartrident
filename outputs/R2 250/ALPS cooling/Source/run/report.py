"""Results and annotated flow maps from the saved velocity and pressure fields."""
from analyze import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from matplotlib.colors import Normalize
from matplotlib import patheffects
from matplotlib.lines import Line2D
from pathlib import Path
import csv,os
D=Path(__file__).resolve().parents[1]/'Rebuilt'
D.mkdir(exist_ok=True)
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
axes=['E','NE','Rear','NW','W','SW','Front','SE']
def collect(keys):
 data=[];maps={}
 for name in keys:
  for t in ([20,40,60,80] if name.startswith('Match') else [80,120,160]):
   if not (ROOT/name/str(t)/'phi').exists():continue
   check=ROOT/name/str(t)/'aerodata.npz'
   if check.exists():
    c=np.load(check);u=c['U'];k=c['keys'].tolist();r=dict(zip(k,c['values']))
    r['name']=name
    r.update(iteration=int(r['iteration']),cells=int(r['cells']))
   else:
    r,interp=calc(name,t)
    c=np.linspace(-13,13,341);x,y=np.meshgrid(c,c)
    u=np.linalg.norm(interp((x,y,np.full_like(x,.35))),axis=2)
    keys0=[k for k in r if k!='name']
    np.savez_compressed(check,keys=np.array(keys0),values=[r[k]for k in keys0],U=u)
   maps[name,t]=u;data.append(r)
 return data,maps
def save(data):
 names=['name','iteration','cells','net','left','right','Ptotal','mean','weakest']+axes
 header=['Case','Iteration','Cells','Exhaust L/min','Left branch L/min','Right branch L/min','Total pressure Pa','Ring mean m/s','Weakest sector m/s','Right','Rear right','Rear','Rear left','Left','Front left','Front','Front right']
 with open(D/'Flow results.csv','w')as f:
  w=csv.writer(f);w.writerow(header)
  for r in data:w.writerow([round(float(r[key]),5) if isinstance(r[key],(float,np.float64)) else r[key] for key in names])
def plot(data,maps,trial,match=False):
 k=['Standard',trial]
 rr={r['name']:r for r in data if r['iteration']==(80 if match and r['name']==trial else 160) and r['name'] in k}
 assert len(rr)==2
 fg='#182934';muted='#486075';blue='#4F6D86';cyan='#008270';bg='#F6F8F9'
 plt.rcParams.update({'font.family':'DejaVu Sans','text.color':fg,'axes.labelcolor':fg,'xtick.color':muted,'ytick.color':muted})
 f=plt.figure(figsize=(15.9,8.7),facecolor=bg)
 def label(x,y,txt,size=11,c=fg,bold=False,**kw):
  return f.text(x,y,txt,fontsize=size,color=c,weight='bold' if bold else 'normal',**kw)
 label(.042,.937,'R2 250   /   HEATCORE 4 ALPS                                         PART COOLING     •     OPENFOAM 1912',10,cyan,True)
 label(.04,.872,'What changes at similar pressure?' if match else 'How much air reaches the print?',27,fg,True)
 label(.042,.818,('Same hotend. V9 gets 110 L/min and the split cone gets %.1f L/min to approximate the same pressure at the branch inlets.'%rr[trial]['net']) if match else 'Same hotend and 110 L/min total flow. The circles mark the 2–4 mm ring sampled 0.55 mm above a level bed.',13,muted)
 names=['V9  /  straight slots','Split cone  /  '+trial[-1]]
 for i,j in enumerate(k):
  v=rr[j];xx=.042+i*.281
  label(xx,.735,names[i],14,[blue,cyan][i],True)
  ax=f.add_axes([xx,.272,.24,.437]);ax.set_facecolor(bg)
  im=ax.imshow(maps[j,rr[j]['iteration']],origin='lower',extent=[-13,13,-13,13],cmap='inferno',vmin=0,vmax=16,interpolation='bilinear')
  for size in [2,4]:ax.add_patch(plt.Circle((0,0),size,fill=False,color='white',alpha=.92,lw=1.18,ls=(0,(4,2))))
  ax.text(0,11.8,'REAR',color='white',fontsize=8.5,ha='center',va='center',weight='bold',path_effects=[patheffects.withStroke(linewidth=1.8,foreground=fg)])
  ax.text(0,-11.7,'FRONT',color='white',fontsize=8.5,ha='center',va='center',weight='bold',path_effects=[patheffects.withStroke(linewidth=1.8,foreground=fg)])
  ax.set_xticks([]);ax.set_yticks([])
  for s in ax.spines.values():s.set_visible(False)
  label(xx,.225,'Mean  %.2f m/s'%v['mean'],13,fg,True)
  label(xx,.182,'Weakest  %.2f m/s    ·    %.0f Pa'%(v['weakest'],v['Ptotal']),11,muted)
 cax=f.add_axes([.576,.272,.0105,.437]);co=f.colorbar(im,cax=cax,ticks=np.arange(0,17,4))
 co.outline.set_visible(False);cax.set_title('m/s',fontsize=10,color=muted,pad=10)
 label(.662,.735,'Air speed by sector, m/s',14,fg,True)
 ax=f.add_axes([.714,.224,.231,.451]);ax.set_facecolor(bg)
 pos=np.arange(8)
 for i,j in enumerate(k):
  p=rr[j]
  ar=[p[m]for m in ['Rear','NE','E','SE','Front','SW','W','NW']]
  b=ax.barh(pos+(-.177 if i==0 else .177),ar,height=.285,color=[blue,cyan][i])
  ax.bar_label(b,labels=['%.1f'%m for m in ar],padding=4,fontsize=9.2,color=fg)
 ax.set_yticks(pos,['Rear','Rear R','Right','Front R','Front','Front L','Left','Rear L'])
 ax.set_ylim(7.5,-.5);ax.set_xlim(0,max(13,max(rr[j][m] for m in axes for j in k)+2.4));ax.set_xticks([])
 ax.tick_params(length=0,axis='y',pad=8)
 for s in ax.spines.values():s.set_visible(False)
 label(.716,.176,'■   V9',10.2,blue,True);label(.793,.176,'■   Split cone '+trial[-1],10.2,cyan,True)
 f.add_artist(Line2D([.042,.956],[.145,.145],transform=f.transFigure,color='#C6D2D8',lw=1))
 label(.042,.096,'Nozzle gap 0.20 mm   •   Mean speed on a 2–4 mm ring 0.55 mm above the bed   •   Pressure from a section 3 mm below the branch inlets' if match else 'Nozzle gap 0.20 mm   •   55 L/min per side   •   Pressure measured in the model 3 mm below the inlet shoulder   •   Iteration 160',10.6,muted)
 label(.042,.050,'Steady airflow estimates exclude the hose, upper manifold, fan curve, heated plastic and heat transfer. Air speed alone cannot predict part cooling.',10.6,muted)
 f.savefig(D/('Similar pressure.png' if match else 'Air speed comparison.png'),dpi=137,facecolor=bg)
 plt.close(f)
if __name__=='__main__':
 names=['Standard']+['Cone'+i for i in 'ABCDEFGHIJ']
 rows,maps=collect(names+[p.name for p in sorted(ROOT.glob('Match?')) if p.is_dir()])
 save(rows)
 for r in rows: print('%s %d net %.2f mean %.3f weakest %.3f pressure %.1f'%(r['name'],r['iteration'],r['net'],r['mean'],r['weakest'],r['Ptotal']),flush=True)
 if len(sys.argv)>1:
  plot(rows,maps,'Cone'+sys.argv[1])
  if ('Match'+sys.argv[1],80) in maps:plot(rows,maps,'Match'+sys.argv[1],True)
