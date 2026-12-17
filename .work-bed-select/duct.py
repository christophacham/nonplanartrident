from verify import *
d=cq.importers.importStep(str(out/'Nonplanar ducts/12032 pair - installed.step')).val().Solids()
print(len(d))
for i,g in enumerate(d):
 b=bb(g)
 if (b[1]-b[0]).max()>60:print(i,b.ravel())
for i,g in enumerate(d):
 b=bb(g)
 if b[0,1]>82 or b[0,0]>-300:continue
 for k in [0,2,17,18,188]:
  p=S[k][1].translate((.0003,0,3.35))
  for v in p.intersect(g).Solids():print(i,k,'intersect',v.Volume(),bb(v).round(2).ravel())
