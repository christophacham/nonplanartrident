from yframe import *
import fcl
q=[compute(t,h)for t in range(0,31,3) for h in range(0,360,4)]
for k in [0,2]:
 T=basis(k);claws=object_for(root4(k),*[g for n,g,c,m in eyeGroup()if m=='z'])
 p=[(T.T@R@T,T.T@R@T@np.array([-d[k],0,0])) for R,_,_,d,*_ in q]
 for x,y,w in [(-23.5,0,8),(-22.,0,5),(-21,0,3),(-16.,0,1.5),(-16.,6.,1.5),(-16,14.5,1.5),(-16,16.,1.5),(-16,17.,1.5),(88,0,8)]:
    for z in [9.,10.,11.,12.,13.,14.,15.,16.,17.,18.,19.,20.,21.,22.,24.]:
        pin=object_for(post(x,y,z,z+12,w))
        if not any(hit(claws,place(pin,*pp))for pp in p):
            print(k,x,y,w,'z min',z,flush=True);break
    else:print(k,x,y,w,'fails')
