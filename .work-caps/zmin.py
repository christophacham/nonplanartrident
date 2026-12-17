from cap import *
for k in (0,2):
  arm=put(next(g for n,g,c,m in mech(k)if m=='z'),k)
  z=object_for(arm)
  mats=[(change(k,'z',compute(30,a)),change(k,'bed',compute(30,a)))for a in range(0,360,3)]
  for i in range((-25 if not k else -34),(-10 if not k else -19)):
    def safe(h):
        f=object_for(put(box(i,i+1,-8.5,8.5,h,27),k))
        for a,b in mats:
            place(z,*a);place(f,*b)
            if hit(z,f):return False
        return True
    lo=13;hi=26
    for n in range(7):
        mid=.5*(lo+hi)
        if safe(mid):hi=mid
        else:lo=mid
    print(k,i,round(hi,2),flush=True)
