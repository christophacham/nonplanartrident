from check import *
from multiprocessing import get_context
def inspect(k):
 h=get('head');t=get(k)
 d=h[:2];c=t.filtered(lambda n:n.startswith('Core'));f=t.filtered(lambda n:not n.startswith('Core'))
 fan=f.filtered(lambda n:'fan' in n or 'rail' in n or 'Face' in n or 'anchor' in n)
 lead=f.filtered(lambda n:'lead' in n)
 seat=f.filtered(lambda n:n in ['Seat block','Cartridge spine','Seat collar'])
 cols=[]
 def clash(label,l,r):
  a=cm(l);b=cm(r);hit,wh=a.in_collision_other(b,return_names=True)
  cols.append((label,wh if hit else 'clear'))
 clash('cart/head',t,h)
 clash('hot/fan',c,fan)
 clash('hot/guide',c,seat)
 clash('lead/hot',lead,c);clash('lead/seat',lead,seat)
 clash('cart/dock',t,dock().filtered(lambda n:'Wipe' not in n))
 clash('fan/seat',fan,seat)
 print(k,' CONTACTS ',[c for c in cols if c[1]!='clear'],flush=True)
 ds=bvh(combine(d));ex=bvh(combine(f))
 vals=[(dist(ex,ds,[0,-y,0]),y)for y in np.arange(0,50.01,.25)]
 print('sweep',k,min(vals),flush=True)
 return (k,round(min(vals)[0],4),round(min(vals)[1],3),' / '.join(label for label,wh in cols if wh!='clear'))
if __name__=='__main__':
 with get_context('fork').Pool(6) as pool:
  cases=pool.map(inspect,'BZHMPXG')
 with open('summary.csv','w')as fh:csv.writer(fh).writerows(cases)
