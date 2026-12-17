from inspection import *
prefix=sys.argv[1]
base=cq.Assembly.add
def attach(self,obj,**kwargs):
 if isinstance(obj,cq.Assembly) and obj.name in self.objects:
  idx=1
  while obj.name+'_repeat'+str(idx) in self.objects:idx+=1
  kwargs['name']=obj.name+'_repeat'+str(idx)
 return base(self,obj,**kwargs)
cq.Assembly.add=attach
exec(open('donors.py').read())
