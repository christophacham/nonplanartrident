from harness60 import *
def extract(a):
 d={}
 def tree(z,loc):
  loc=loc*z.loc
  if z.obj is not None:
   q=z.obj.moved(loc); k=z.name.split(' ')[0]; b=q.BoundingBox()
   d[k]=(q.Volume(),*(getattr(b,i+t) for i in 'xyz' for t in ['min','max']))
  for sub in z.children: tree(sub,loc)
 tree(a,cq.Location())
 return d
before=extract(cq.Assembly.load(str(original),importType='STEP'))
after=extract(cq.Assembly.load(str(dst/'60R2 - Chainless wiring.step'),importType='STEP'))
print('before/after',len(before),len(after));print('missing',sorted(set(before)-set(after)))
assert set(before)-set(after)==RETIRED and len(after)==119
print('worst absolute difference', max((abs(a-b),k) for k in after for a,b in zip(before[k],after[k])))
