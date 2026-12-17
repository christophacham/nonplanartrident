import cadquery as cq
old=cq.Assembly.add
idx=0
def mod(self,arg,**kwargs):
 global idx
 name=kwargs.get('name') or getattr(arg,'name','body')
 if name in self.objects:
  idx+=1
  kwargs['name']=name+'@'+str(idx)
 return old(self,arg,**kwargs)
cq.Assembly.add=mod
from extract import *
