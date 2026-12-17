from scene import *
from receiver import catches
import numpy as np
def renderF():
 r=recv();assert any('Arc outlet R F'==n for n,c,m in r)
 base=group(r);car=group(active(),8000)
 plate=group(loadmesh('rack','frame'));rails=group(loadmesh('rack','moving'))
 oldR=old()
 full={'R2':oldR['Printer'],'Gantry':oldR['Beam'],'Block':oldR['Slide'],'Level bed':bed(),'Lift frame':plate,'Bar':shift(rails,[0,64,198]),'Tools to comb':group(loadmesh('rack','live')),'Hose and drive loom':shift(group(loadmesh('rack','service')),[195,0,215.45]),'Bay circuits':shift(group(loadmesh('mech','harness60')),[195,0,215.45])}
 for j,x in enumerate(tips):full['T'+str(j)]=shift(car,[0,153.251,0] if j==2 else [x,64,198])
 full['Shared receiver']=shift(base,[0,153.251,0])
 dumpframe('live',full,[.71,-1,.37],[0,160,78],796,(1610,1512))
 dumpframe('toplift',full,[.59,-1,.42],[0,105,191],518,(1620,1250))
 a=Group([v for v in r if 'Swing latch' not in v[0]]);a.extend([v for v in catches(True) if 'Swing latch' in v[0]])
 qs={'Carriage':group(a),'Cartridge':shift(car,[0,-69,0])}
 dumpframe('freed',qs,[1,-.78,.37],[0,-15,66],172,(1660,1170))
 glb(qs,out/'F - open latch.glb')
 glb(full,out/'01 - ALPS F - level reference.glb')
if __name__=='__main__':renderF()
