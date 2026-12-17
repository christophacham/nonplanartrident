from join import *
a=c.importers.importStep('14A Front corners.step').val()
for s in a.Solids():
 show('n',s)
 if s.Center().x<-195:continue
 t=min((q for q in a.Solids() if q.Center().x<-195),key=lambda q:abs(q.Volume()-s.Volume())).mirror('YZ',(-195,0,0))
 print('mirrored',*bb(t))
 k=t.cut(s);print('volume difference',k.Volume(),len(k.Solids()))
 for q in k.Solids()[:3]:show('missing',q)
