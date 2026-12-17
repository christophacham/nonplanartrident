from inspection import *
r=[q for _,q,_ in solidset('receiver')]
c=[q for _,q,_ in solidset('cart')]
w=csv.writer(open(dest/'V25 hex flank check.csv','w'))
w.writerow(['Mating part','Key rotation deg','Gap mm','Overlap mm3','Theoretical contact deg per side'])
for obj,dim,name in [(r[33],8.72,'Sleeve'),(c[45],8.90,'Socket')]:
 angle=30.-math.degrees(math.acos(dim/8.55*math.cos(math.pi/6)))
 for th in [0,angle-.10,angle-.01,angle+.01,angle+.1]:
  g=r[34].rotate((-5,0,87),(-5,1,87),th)
  val=[name,round(th,6),round(g.distance(obj),8),round(g.intersect(obj).Volume(),10),round(angle,6)]
  print(val,flush=True);w.writerow(val)
print('Sleeve vs motor filler',r[33].distance(r[35]),'Rear plate to motor',r[35].distance(r[24]))
