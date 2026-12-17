from results import *
def preview(file,n):
 ren.RemoveAllViewProps()
 a=tm.load(file)
 show(a,'454a51')
 for q in ['Left','Right']:
  show(tm.load(F/f'liveV_{q} rear corner - half hex.stl'),'3b4047')
  show(tm.load(F/f'liveV_{q} rear foot accent.stl'),'d51d19')
 for k in (235,248,251,231,250,258,261):
  show(tm.load(F/('Rplug%d.stl'%k)),'1d2c3b' if k in (235,248,251) else '637280')
 for k in [508,509,510,504,505,489,499]:
  show(tm.load(F/('Rch%d.stl'%k)),'242a2e')
 for k in [2,3]:
  show(tm.load(F/('directCAD%d.stl'%k)),'40454a')
  show(tm.load(F/('directCADscrews%d.stl'%k)),'767b81')
 for k in [0,1,2,3,5,6,8,9]:
  show(tm.load(F/('sidefan%d.stl'%k)),'252b32')
 for k in [0,1]:
  show(tm.load(F/('spacer%d.stl'%k)),'393c42')
 ren.SetSSAOBias(.39);ren.SetSSAORadius(4.2)
 pic(n+'rear',(-195,391,-552),(-.08,1,-.11),111,1580,390)
 pic(n+'side',(-195,194,-550),(.48,1,.19),209,1500,553)
preview('new.stl','finished')
