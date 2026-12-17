from examine import *
file='42 CPAP - hose and umbilical'
a=cq.Assembly(name=file)
for j,(k,(g,col,loc)) in enumerate(getParts('43').items()):
 assert len(g.Solids())==1
 a.add(g.Solids()[0],name='%02d '%(j+1)+k,color=cq.Color(*(j/255 for j in bytes.fromhex(col))))
dest=out/(file+'.step')
a.export(str(dest),write_pcurves=True)
print('written',dest.stat().st_size,flush=True)
s=cq.importers.importStep(str(dest)).val().Solids()
for g in s: print('solid',g.isValid(),bounds(g),round(g.Volume(),1),flush=True)
