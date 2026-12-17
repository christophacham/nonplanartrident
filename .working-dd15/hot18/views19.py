from render import *
from rings19 import *
if __name__=='__main__':
 for k in codes:
  base=[(view(i),'#'+col(i)) for i in group(k)]
  guide=mm(ring(k),.003,.11);guide.apply_translation((xref[k],0,zref[k]))
  base.append((guide,'#11bca5'))
  z=zref[k]
  for name,eye,tar,sc,w,h in [('fr',(0,-500,79),(0,0,79),86,932,1660),('rt',(500,5,79),(0,5,79),86,932,1660),('cone',(100,-425,-68),(0,0,16+z),24,1710,960),('tip',(0,-400,8+z),(0,0,8+z),11,1430,641)]:
   if Path(k+name+'19.png').exists():continue
   v=Image.fromarray(cad(base,eye,tar,sc,w,h,True))
   v.save(k+name+'19.png')
   v.thumbnail((450,350));v.save(k+name+'19s.png');print(k,name,flush=True)
