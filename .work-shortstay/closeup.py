from film import *
views.update({'Joint':([-224,332,-356],[-1,-.45,-.74],97),'Exit':([-241,265,-315],[-.92,.04,-.55],39),'Pocket':([-217,325,-371],[-.63,-.38,-1],23),'Support':([-213,330,-359],[-.87,.29,-.64],95)})
for label in ['Joint','Exit','Pocket','Support','Bed']:
 focus(label)
 for n,a,m,k in actors:
  if label=='Exit':a.SetVisibility(k in ('local','terminals','probe') or n.startswith(('Rear 2020','Rear MGN12','Rear Outer','Stay ')))
  if label in ('Pocket','Support'):a.SetVisibility(n.startswith('Rear Z fork') if label=='Pocket' else (m=='z2' or k=='saddle'))
  if label=='Joint':a.SetVisibility((m=='z2' or k in ['saddle','terminals','probe','local'] or n.startswith(('Rear','Stay '))))
 if label=='Pocket':cable.SetVisibility(False)
 im=frame(0,0,0,label);im.save(out/'Views'/(label+'.png'));im.thumbnail((520,338));im.save(label+'.jpg')
win.Finalize()
