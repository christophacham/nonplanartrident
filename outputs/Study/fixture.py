from geometry import *
def raw(k):return cq.importers.importStep(str(HERE/'STEP parts'/(LABELS[k]+' carriage.step'))).val().Solids()[0]
if __name__=='__main__':
 b=raw(2)
 base=one(box(-107,-60,-10,10,5,16.4).fuse(box(-107,-94.2,-9.8,9.8,14,54)))
 feet=[along(22.5,32.5,v,ZROD+.05,1.55).fuse(box(22.5,32.5,v-1,v+1,-5.5,-1)) for v in [-5,5]]
 shoe=one(box(22.5,32.5,-7,7,-2,2).fuse(*feet))
 a=cq.Assembly(name='Rear study')
 for j,n,color in [(b,'Rear carriage','steelblue'),(base,'Fixed test stand','gray'),(shoe,'Load at 27.5 mm','orange')]:
  print(n,j.Volume(),j.distance(b),j.intersect(b).Volume())
  a.add(j,name=n,color=cq.Color(color))
 print('COMBINED solids',len(base.fuse(b,shoe).Solids()))
 a.export('02 Rear load test.step',write_pcurves=False)
