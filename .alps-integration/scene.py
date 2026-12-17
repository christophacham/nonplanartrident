from local import *
from render import group,shift,glb,bed,old,render,Image,ImageDraw,ImageFont
from receiver import head,catches
from functools import lru_cache
def dumpframe(n,g,eye,pt,h,dim):
 f=work/(n+'.gp')
 pickle.dump(({k:{c:(m.vertices.view(np.ndarray).astype('f'),m.faces.view(np.ndarray).astype('i'),m.vertex_normals.view(np.ndarray).astype('f')) for c,m in d.items()} for k,d in g.items()},eye,pt,h,dim),open(f,'wb'),protocol=4)
@lru_cache(None)
def active():return loadmesh('mech','alps')
@lru_cache(None)
def recv():return loadhead('head')
def build():
 g=group(recv());c=group(active(),8000)
 chassis=old()
 base={'R2':chassis['Printer'],'Gantry':chassis['Beam'],'Slide':chassis['Slide'],'Plate':bed(),'Front lift':group(loadmesh('rack','frame')),'Tool bar':shift(group(loadmesh('rack','moving')),[0,64,198]),'Ten services':group(loadmesh('rack','live')),'Drive and air':shift(group(loadmesh('rack','service')),[195,0,215.45])}
 for j,x in enumerate(tips):base['T'+str(j)]=shift(c,[0,153.251,0] if j==2 else [x,64,198])
 base['Receiver']=shift(g,[0,153.251,0])
 dumpframe('full',base,[.63,-1,.34],[0,164,124],695,(1664,1424))
 qs={'Carriage':g,'Tool':c}
 dumpframe('tool',qs,[.51,-1,.22],[0,9,66],155,(1420,1290))
 dumpframe('lips',qs,[.45,-1,-.27],[0,0,21],79,(1584,1032))
 dumpframe('jet',qs,[.29,-1,.05],[0,0,24],75,(1520,1040))
 qs['Tool']=shift(c,[0,-74,0])
 dumpframe('open',qs,[1,-.78,.36],[0,-14,65],174,(1600,1190))
 glb(qs,out/'C2 - separated.glb')
 glb(base,out/'01 - ALPS view.glb')
if __name__=='__main__':build()
