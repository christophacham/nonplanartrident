import numpy as np, sys,re
from pathlib import Path
def readvec(s):
 return np.fromstring(s.replace('(',' ').replace(')',' '),sep=' ')
def field(fn,patch='internalField'):
 s=fn.read_text().split(patch,1)[1]
 return readvec(s.split('\n(\n',1)[1].split('\n)\n',1)[0])
def outcome(d,T):
 h=d/str(T)
 p=np.load(d/'mesh.npz');a=p['area']
 q1=-field(h/'phi','inlet');q2=field(h/'phi','outlet')
 speed=q2.sum()/a[-1,0]
 return [int(d.name),T,a[0,2]*1e6,a[-1,0]*1e6,q1.sum()*1000,q2.sum()*1000, speed, (q2.sum()/q1.sum()-1)*100, -q2[q2<0].sum()/q2.sum()*100]
def table(name,report=True):
 res=[]
 for d in sorted(Path(name).glob('??')):
  try:
   times=sorted(int(t.name) for t in d.iterdir() if t.name.isdigit() and (t/'phi').exists())
   rows=np.array([outcome(d,t) for t in times])
   if len(rows):
    row=rows[-1].tolist()+[(rows[-1,5]/rows[0,5]-1)*100]
    if report:print(np.round(row,4))
    res.append(row)
  except (ValueError,IndexError,FileNotFoundError) as e:print(str(e))
 r=np.array(res)
 if len(r)>0 and report:print('total',r[:,5].sum(),'CV',r[:,5].std()/r[:,5].mean(),'ratio',r[:,5].max()/r[:,5].min())
 return r
if __name__=='__main__':
 for f in sys.argv[1:]:table(f)
