from d17 import *
v=cq.Shape.importBrep('flush.brep').Solids()[0]
exec(open('deliver17.py').read().split('verify(tm.load(f))')[1])
a=cq.Assembly(name='DownDraft 17')
a.add(v,name='DD17 rounded cover',color=cq.Color(221/255,103/255,70/255))
a.export(str(out/'DD17 - rounded cover.step'),mode='default')
q=cq.importers.importStep(str(out/'DD17 - rounded cover.step')).val()
print('named single',len(q.Solids()),q.isValid(),q.Volume())
assert len(q.Solids())==1 and q.isValid()
