from r2 import *
src=cq.importers.importStep('20 R2 magnetic lift.step').val().Solids()
L=parts()
vol=[];dif=[]
for i,(name,g,col) in enumerate(placed(L)):
 vol.append(abs(src[i].Volume()-g.Volume()));dif.append(max(abs(bbox(g)-bbox(src[i]))))
 if vol[-1]>.25 or dif[-1]>.01:print(i,name,vol[-1],dif[-1])
print('compared',len(vol),max(vol),max(dif))
