from render import *
def dump(n,g,eye,pt,h,dim):
 f=here/(n+'.gp')
 pickle.dump(({k:{c:(m.vertices.view(np.ndarray).astype('f'),m.faces.view(np.ndarray).astype('i'),m.vertex_normals.view(np.ndarray).astype('f')) for c,m in d.items()} for k,d in g.items()},eye,pt,h,dim),open(f,'wb'),protocol=4)
def feedpair(o=[0,0,0]):
 q=Group();p=np.array([[0,0,107],[0,0,126],[1,1,144],[8,4,159],[20,9,174]])+o
 q.wire('PTFE',teal,p,2.05,46)
 q.wire('Cable sleeve',wire,p+[9,1,0],2.45,46)
 return group(q)
@lru_cache(None)
def tool():return group(get('alps'),7000)
@lru_cache(None)
def h():return group(get('head'))
def single(e=0):
 return {'Receiver':h(),'CPAP hose':air(0,0,True),'Tool':shift(tool(),[0,-e,0]),'PTFE and loom':feedpair([0,-e,0])}
def viewcore():
 p=get('groups')
 # Remove front cooling and drive case to expose the load path, with card shown in place.
 return {k:group(v,12500) for k,v in p.items() if k in ('HeatCore and ALPS','Mount','Loom','ALPS board')}
def stack():
 p=get('groups')
 steps={'HeatCore and ALPS':[0,0,0],'Mount':[0,0,0],'Feed drive':[0,0,0],'ALPS board':[0,-39,4],'Heatsink cooling':[0,-42,0]}
 return {k:shift(group(p[k],9200),off) for k,off in steps.items()}
def tiny():
 for n,g,e,p,hh,w,v in [('lock',single(),[.43,-1,.21],[0,8,70],170,600,628),('unhook',single(72),[1,-.87,.34],[0,-22,73],183,845,610),('reveal',viewcore(),[.47,-1,.25],[0,0,52],117,640,695),('stack',stack(),[1,-.75,.42],[0,-22,52],139,754,642)]:
  im=render(g,e,p,hh,(w,v),1,ao=False);im.thumbnail((530,430));im.save('min'+n+'.png')
if __name__=='__main__':tiny()
