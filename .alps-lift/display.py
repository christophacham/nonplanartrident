from stages import *
from tethers import path,OFFSET
def wires(i,p,mounted=False):
 pts=path(i,*p,mounted)
 return {teal:hose(pts,2.05,102),wire:hose(pts+OFFSET,2.45,102)}
@lru_cache(None)
def rack():return group(get('lift'))
@lru_cache(None)
def supports():return group(get('supports'))
@lru_cache(None)
def lighttool():return group(get('alps'),2900)
def pose(r=1,i=2,x=0,y=174,full=False,carried=True,bedz=0):
 g={'Lift supports':supports(),'Front bar':shift(rack(),[0,Y,198*r]),'Shared CPAP head':shift(h(),[x,y,0]),'CPAP hose':air(x,y,False)}
 for j,x0 in enumerate(tips):
  mounted=carried and i==j
  p=[x,y,0] if mounted else [x0,Y,198*r]
  g[f'T{j} HeatCore ALPS']=shift(lighttool(),p);g[f'T{j} hose pair']=wires(j,p,mounted)
 if full:
  g['Trident R2 frame']=old()['Printer'];g['X beam']=shift(old()['Beam'],[0,y-153.251,0])
  g['Slide']=shift(old()['Slide'],[x,y-153.251,0]);g['Level bed']=shift(bed(),[0,0,bedz])
 return g
def bare():
 g=viewcore()
 grp=get('groups')
 g['Loom']=group(grp['Loom'].filtered(lambda n:n!='Fan lead'))
 g['Anchor']=group(grp['Feed drive'].filtered(lambda n:n in ['Collet','Release ring','Loom boot','Guide lip','Cable anchor']))
 g['Guide']=feedpair()
 return g
def isolated():
 d=get('groups')
 g={'Sensor core':group(d['HeatCore and ALPS'],23000)}
 # expose mounting screws and sensor shoulders
 for n,q in [('Adaptor',d['Mount'].filtered(lambda n:'Spine' not in n and 'Datum' not in n and 'retainer' not in n and not ('screw' in n or 'head' in n))),('Bolts',d['Mount'].filtered(lambda n:'screw' in n or 'head' in n))]:
  g[n]=shift(group(q),[0,0,10 if n=='Adaptor' else 21])
 g['PCB']=shift(group(d['ALPS board']),[41,7,-28])
 a=Group()
 a.wire('Signal',teal,[(0,11.5,58),(6,14,59),(15,11.5,60),(19,3,60),(19,-7,58),(23.8,-10,57)],.83)
 g['Pigtail']=group(a);return g
def wipe():
 g={'Cartridge':tool(),'Cradle':group(dock()),'Tube':feedpair()}
 return g
def vista():
 a=pose(1,2,0,168,True,bedz=0)
 dump('park',a,[.73,-1,.42],[0,113,159],605,(1512,1250))
 glb(a,out/'R2 - parked.glb')
 a=pose(0,2,0,64,True)
 dump('low',a,[.73,-1,.42],[0,113,159],605,(1512,1250))
 glb(a,out/'R2 - handoff.glb')
 a=pose(0,2,0,157,False)
 dump('rails',a,[.47,-1,.4],[0,93,111],312,(1720,1040))
 b=pose(1,2,0,160,False)
 dump('paths',b,[1,-.68,.29],[0,107,205],520,(1540,1360))
 g=single()
 dump('seat',g,[.46,-1,.22],[0,8,72],173,(1190,1180))
 g=single(72);dump('remove',g,[1,-.85,.34],[0,-16,73],182,(1610,1190))
 glb(g,out/'HC4 - released.glb')
 g=stack();dump('open',g,[.78,-1,.42],[0,-18,51],135,(1400,1160))
 g=bare();dump('wire',g,[-.53,-1,.18],[0,-3,56],145,(1160,1230))
 glb(g,out/'ALPS - service path.glb')
 g=isolated();dump('unit',g,[.35,-1,.38],[22,2,49],110,(1400,1260))
 dump('detail',wipe(),[1,-.31,.13],[0,-6,9],35,(1170,840))
 d=pose(1,2,0,154,True,bedz=62.95)
 excerpt={k:v for k,v in d.items() if k in ['Shared CPAP head','CPAP hose','X beam','Slide','Level bed','T2 HeatCore ALPS','T2 hose pair']}
 dump('probe',excerpt,[.66,-1,.18],[0,154,56],167,(1360,1060))
if __name__=='__main__':vista()
