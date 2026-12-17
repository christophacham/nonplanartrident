from footprint import *
import json,csv
from collections import OrderedDict
names=dict(zip('BUDCEZAPSHRGT',['Bambu','Bambu raised','Dragon HF','Chube Compact','Revo Voron','TZ-V6 v2','Dragon ACE','Rapido HF','Tricorn Short','HeatCore Air','Rapido UHF','Goliath Air','Tricorn Long']))
abbr=['right','rear right','rear','rear left','left','front left','front','front right']
prefix={'F':'Fine flat','B':'Base flat','L':'Left up 12°','R':'Right up 12°'}
def get(n):
 ts=sorted(int(f.name) for f in Path(n).glob('[1-9]*') if (f/'phi').exists())
 if not ts:return
 c=Case(n,ts[-1]);v=c.ring();b=Case(n,ts[-2]).ring() if len(ts)>1 else np.zeros(8)
 p=list(hits(c))
 return [n,names[n[1]],prefix[n[0]],int(c.t),int(c.fluid.sum()),*c.q,abs(100*c.error),v.mean(),v.min(),abbr[v.argmin()],100*np.std(v)/v.mean(),*v,c.ring(.2).mean(),c.ring(1.).mean(),c.ring(rs=(1.25,2)).mean(),c.ring(rs=(4,6)).mean(),*p[0],*p[1],abs(100*(b.mean()/v.mean()-1)),np.max(abs(v-b)),('Mesh OK.' in (Path(n)/'check.log').read_text())]
def table():
 cases=[get(p+k) for p in prefix for k in names if Path(p+k).is_dir()]
 cases=[c for c in cases if c]
 labels=['Case','Hotend','Condition','Final iteration','Cells','Left L/min','Right L/min','Flux imbalance %','Mean m/s','Weakest m/s','Weakest direction','Sector CV %']+[a.title()+' m/s' for a in abbr]+['Mean at 0.2 mm m/s','Mean at 1 mm m/s','1.25 to 2 mm mean m/s','4 to 6 mm mean m/s','Left pressure peak X mm','Left pressure peak Y mm','Left peak Pa','Right pressure peak X mm','Right pressure peak Y mm','Right peak Pa','Mean change over 30 iterations %','Largest sector change m/s','Passed checkMesh']
 with open('Flow results.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(labels)
  for a in cases:
   assert len(a)==len(labels)
   w.writerow([round(i,4) if isinstance(i,float) else i for i in a])
   print('%s %3d ring %.2f min %.2f %-11s front %.2f cv%2.f%%, 0.2/1.0 %.2f %.2f, inner/outer %.2f %.2f, drift %.2f%% %.2f' %(a[0],a[3],a[8],a[9],a[10],a[18],a[11],*a[20:24],*a[-3:-1]))
if __name__=='__main__':table()
