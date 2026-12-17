from film import *
views.update({'Stay':([-235,260,-321],[-1,.25,-.55],42),'Anchor':([-218,326,-372],[-1,.44,-.88],30),'Side':([-219,346,-356],[-1,.36,-.48],53),'Stay2':([-235,260,-321],[-.52,-.2,-1],47),'Stay3':([-235,260,-321],[-.45,-.17,.9],42),'Screws':([-223,381,-353],[-1,.45,.23],42),'Anchor2':([-217,325,-370],[-.78,-.35,-1],32),'Slot':([-217,325,-370],[-.78,-.35,-1],30)})
for name in ('Stay','Stay2','Stay3','Side','Screws','Anchor','Anchor2','Slot'):
 focus(name)
 for nm,a,m,k in actors:
  if name.startswith('Stay'):
   flag=k in ['local','terminals','probe'] or nm.startswith(('Rear 2020','Rear Outer','Stay ','Rear MGN12','Rear Rail'))
   if name=='Stay3':flag=nm.startswith('Compact')
  else:flag=k=='saddle' or m=='z2'
  if name=='Slot':flag=nm.startswith('Rear Z fork')
  a.SetVisibility(flag)
 cable.SetVisibility(name not in ('Slot','Stay3'))
 im=frame(0,0,0,name);im.save(out/'Views'/(name+'.png'));im.thumbnail((520,338));im.save(name+'.jpg')
win.Finalize()
