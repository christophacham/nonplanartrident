from verify import *
import fcl
loc=[]
for k in [0,2]:
     claws=object_for(*(g for n,g,c,m in station(k) if m=='z'))
     T=basis(k)
     poses=[compute(t,h)for t in range(0,31,3) for h in range(0,360,3)]
     p=[(T.T@R@T,T.T@R@T@np.array([-d[k],0,0])) for R,_,_,d,*_ in poses]
     for x,y in [(-15,11),(-14,10),(-16,10),(-14,13),(-15,16),(-15,18),(-15,8.9),(-13,9.2)]:
        print(k,(x,y),end=' ',flush=True)
        for z in [12.,13.,14.,15.,16.,17.,18.,19.]:
            pin=object_for(post(x,y,z,z+13,3),post(x,-y,z,z+13,3))
            count=sum(hit(claws,place(pin,*pp))for pp in p)
            if count==0:
                print(z,round(min(distance(claws,place(pin,*pp))for pp in p),2),flush=True);break
        else:print('none')
