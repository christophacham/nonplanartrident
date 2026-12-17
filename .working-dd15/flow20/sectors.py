from view import *
import csv
def tableplot():
 vals={a['Case']:a for a in csv.DictReader(open('Flow results.csv',encoding='utf-8-sig'))}
 cases=[c for c in vals if c[0]=='F']
 order=['FB','FU']+sorted([n for n in cases if n not in ('FB','FU')],key=lambda k:-float(vals[k]['Mean m/s']))
 fig=plt.figure(figsize=(13.7,9.9),dpi=140,facecolor='#ffffff')
 tx=fig.text
 tx(.048,.94,'Air speed around each installed nozzle',fontsize=20,weight='bold')
 tx(.948,.939,'DOWNDRAFT 4010   /   V20',fontsize=10,ha='right',weight='bold',color='#167d79')
 tx(.048,.893,'Flat print   •   Air speeds in m/s   •   Each column spans 45°   •   The outline marks the weakest direction. L and R indicate left and right.',fontsize=11,color='#506876')
 wd=.067;dy=.048;top=.808
 tx(.048,top+.018,'Hotend',fontsize=10.5,weight='bold')
 for i,ss in enumerate(['Front','Front L','Left','Rear L','Rear','Rear R','Right','Front R','Mean','vs Bambu']):
  tx(.298+i*wd,top+.018,ss,fontsize=10.3,weight='bold',ha='center')
 cm1=LinearSegmentedColormap.from_list('scale',['#ef9d76','#fce4ca','#f5f6ef','#92d9cb','#187e79','#08404e'])
 for j,n in enumerate(order):
  if n not in vals:continue
  row=vals[n];v=np.array([float(row[abbr[b].title()+' m/s']) for b in [6,5,4,3,2,1,0,7]])
  avg=v.mean();y=top-(j+.5)*dy-(.012 if j>1 else 0)
  a=names[n[1]] if n!='FU' else 'Bambu raised 0.64 mm'
  unsteady=float(row['Mean change over 30 iterations %'])>1.5 or float(row['Largest sector change m/s'])>.23
  tx(.048,y,a+(' *' if unsteady else ''),fontsize=11,weight='bold' if j<2 else 'regular',va='center')
  for i,q in enumerate(v):
   c=cm1(np.clip((q-2.4)/4.6,0,1));xx=.298+wd*i
   fig.add_artist(patches.Rectangle((xx-wd*.48,y-dy*.47),.96*wd,.94*dy,transform=fig.transFigure,fc=c,ec=('#183b4d' if i==v.argmin() else 'none'),lw=1.3))
   tx(xx,y,'%.2f'%q,fontsize=10.5,ha='center',va='center',color='white' if q>5.63 else '#132e39')
  tx(.298+wd*8,y,'%.2f'%avg,fontsize=11,ha='center',va='center',weight='bold')
  diff=100*(avg/float(vals['FB']['Mean m/s'])-1)
  tx(.298+wd*9,y,'Ref.' if n=='FB' else ('%+.1f%%'%diff),fontsize=10.8,ha='center',va='center',color='#415768' if abs(diff)<4 else ('#086e70' if diff>0 else '#9a4523'))
 tx(.048,.116,'* The last two solver checkpoints still differed by over 1.5% in mean speed or 0.23 m/s in a sector. Treat those comparisons as approximate.',fontsize=9.6,color='#506876')
 tx(.048,.079,'Fine grid   •   60 Pa per blower   •   Sampling radius 2–4 mm   •   0.55 mm above print   •   0.20 mm center gap',fontsize=9.6,color='#506876')
 tx(.048,.042,'The results estimate air motion only. Hotend contours and the assumed blower pressure affect the predictions.',fontsize=9.6,color='#506876')
 fig.savefig('Air by direction.png');plt.close(fig)
if __name__=='__main__':tableplot()
