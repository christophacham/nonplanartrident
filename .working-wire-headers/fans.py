"""Four manual speed control pairs, global R2 250. Rim exit allowances, no blade crossings."""
def fans(add,tie):
 for side in (-1,1):
  left=side<0
  for k in range(4):
   rear=k<2
   col=('red','black')[k%2]
   label=('Left exhaust' if left else 'Right intake')+(' rear' if rear else ' front')+(' positive' if k%2==0 else ' return')
   route_id=('FL' if left else 'FR')+str(k+1)
   x=-342 if left else -45
   y=(256.5 if rear else 181.5)+(0 if left else .375)-(k%2)*2.6
   z=-515.2-2.1*k
   start=-359 if left else -32
   reach=-353 if left else -37
   u=-525.3-(k%2)*2.7
   pts=[(start,y,u),(reach,y,u),(x,y,z)]
   if left:
    v=-529.5-2.1*k
    ex=-39-3*k
    pts.extend([(x,158,z),(-345.2,151,z),(-345.2,72,z),(-325,67,v),(-325,22,v),(-66,22,v),(-66,63,v),(ex,63,v),(ex,71,-542.5)])
   else:
    ex=-48+3*k
    pts.extend([(x,148,z),(ex,138,z),(ex,123,-542.5),(ex,116,-542.5)])
   add(route_id,'Cooling',label,col,1.5,pts,5)
 tie('TLF1',(-342,246,-516.25),(0,1,0),2.9)
 tie('TLF2',(-342,158,-518.35),(0,1,0),5)
 tie('TLF3',(-325,42,-532.65),(0,1,0),5)
 for j,x in enumerate([-272,-201,-106]):tie('TLF'+str(j+4),(x,22,-532.65),(1,0,0),5)
 tie('TRF1',(-45,228,-516.25),(0,1,0),2.9)
 tie('TRF2',(-45,155,-518.35),(0,1,0),5)
