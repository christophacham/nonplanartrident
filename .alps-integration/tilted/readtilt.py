"""Check the sampled air field in local plane coordinates. Input x rises toward the right."""
from analyze import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib import patheffects
cases=['RefV9','RefF','TiltV9','TiltF','TiltJ']
dst=Path('../../outputs/R2 250/ALPS industrial/Sloped surface')
dst.mkdir(parents=True,exist_ok=True)
def run(it=160):
 data={};rows=[]
 for name in cases:
  for t in [40,80,120,160]:
   if t>it or not Path(f'{name}/{t}/phi').exists():continue
   row,ui=calc(name,t)
   rows.append(row)
   print(name,t,np.round([row['net'],row['Ptotal'],row['mean'],row['weakest']],3),flush=True)
   if it!=t:continue
   x,y=np.meshgrid(np.linspace(-12.8,12.8,281),np.linspace(-12.8,12.8,281))
   a=np.radians(20.0 if name.startswith('Tilt') else 0.)
   xx=x*np.cos(a)-.55*np.sin(a)
   zz=x*np.sin(a)+.55*np.cos(a)-.2
   zeta=(zz-26*np.tan(a)*xx/26.2)/(1-np.tan(a)*xx/26.2)
   U=ui((xx,y,zeta))
   data[name]=(row,np.linalg.norm(U,axis=2))
 if len(data)!=5:return
 fields=['name','iteration','cells','net','left','right','Ptotal','mean','weakest','E','NE','Rear','NW','W','SW','Front','SE']
 with open(dst/'Tilt results.csv','w')as f:
  w=csv.writer(f)
  w.writerow(['Case','Iteration','Cells','Exhaust L/min','Left inlet L/min','Right inlet L/min','Pressure Pa','Mean m/s','Weakest sector m/s','Right','Rear right','Rear','Rear left','Left','Front left','Front','Front right'])
  for row in rows:w.writerow([round(float(row[k]),6) if k not in ('name','iteration','cells') else row[k] for k in fields])
 fg='#172A34';muted='#445C6B';bg='#F5F8F9';teal='#077672'
 plt.rcParams.update({'font.family':'DejaVu Sans','text.color':fg,'xtick.color':muted,'ytick.color':muted})
 fig=plt.figure(figsize=(16,9),facecolor=bg)
 def txt(x,y,s,size=12,c=fg,bold=False):fig.text(x,y,s,fontsize=size,color=c,fontweight='bold' if bold else 'normal')
 txt(.045,.933,'R2 250    /    HC4 ALPS                                           OPENFOAM    /    20° CROSS-SLOPE',11,teal,True)
 txt(.043,.858,'Air speed near the tip on a 20° slope',28,fg,True)
 txt(.045,.803,'The surface rises to the right. Each case gets 110 L/min. The dashed rings enclose the 2–4 mm sampling band.',14,muted)
 high=22
 for i,(case,label) in enumerate(zip(cases[2:],['V9    /    Original slots','F    /    Installed split cone','J    /    Wider split cone'])):
  left=.045+i*.29
  r,m=data[case]
  txt(left,.72,label,15,teal if i==1 else fg,True)
  ax=fig.add_axes([left,.255,.246,.437])
  im=ax.imshow(m,extent=(-12.8,12.8,-12.8,12.8),origin='lower',vmin=0,vmax=high,cmap='inferno')
  for rr in (2,4):ax.add_patch(plt.Circle((0,0),rr,fill=False,color='white',lw=1.2,alpha=.95,ls=(0,(4,2))))
  for y0,nm in [(11.3,'REAR'),(-11.45,'FRONT')]:ax.text(0,y0,nm,ha='center',va='center',fontsize=9,color='white',weight='bold',path_effects=[patheffects.withStroke(linewidth=1.6,foreground=fg)])
  ax.set_axis_off()
  txt(left,.204,'Mean   %.2f m/s'%r['mean'],14,fg,True)
  txt(left,.157,'Weakest   %.2f m/s    ·    %.0f Pa'%(r['weakest'],r['Ptotal']),11,muted)
 bar=fig.add_axes([.903,.254,.011,.438]);cb=fig.colorbar(im,cax=bar);cb.outline.set_visible(False);bar.set_title('m/s',fontsize=11,color=muted,pad=8)
 fig.add_artist(Line2D([.045,.956],[.123,.123],transform=fig.transFigure,color='#C6D2D8',lw=1))
 txt(.045,.079,'0.20 mm vertical nozzle gap    •    Samples 0.55 mm normal to the plane    •    One slope direction    •    Iteration '+str(it),11,muted)
 txt(.045,.036,'The sheared mesh is a separate sensitivity check. Use its own level controls. These values estimate flow, not polymer cooling.',11,muted)
 fig.savefig(dst/'20 degree comparison.png',dpi=138,facecolor=bg)
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 160)
