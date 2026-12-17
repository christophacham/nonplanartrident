from check3 import *
def margin():
    # Use the rocking frame as the reference. Perturb the passive axis on both sides.
    g=rocker()
    cradle=object_for(g)
    eyeobj=object_for(eye())
    worst={}
    Bs=[rot(k) for k in range(3)]
    mm=[0.,-.5,.5,-1,1,-2,2,-3.,3.,-4.,4.,-5.,5.]
    E=[Rotation.from_euler('y',-d,degrees=True).as_matrix()for d in mm]
    for t in [0,5,10,15,20,25,30]:
        N=np.zeros(len(mm),int)
        lo=np.ones(len(mm))*100
        mx=np.zeros(len(mm))
        for h in range(0,360 if t else 1,2):
            R=radial(t,h)[0]
            for k,B in enumerate(Bs):
                model=Rotation.from_euler('y',-roll(k,R),degrees=True).as_matrix()@B.T@R@B
                for j,e in enumerate(E):
                    A=e@model
                    mx[j]=max(mx[j],math.degrees(math.acos(min(A[0,0],1))))
                    place(eyeobj,A,[0.,0.,0.])
                    if hit(eyeobj,cradle):N[j]+=1
                    if j==0 or t==30 and j<=4:lo[j]=min(lo[j],distance(eyeobj,cradle))
        print(t,'deg at nominal min gap',lo[0], 'angle',mx[0], 'hits',N,flush=True)
        for j,err in enumerate(mm):worst[t,err]=[t,err,round(mx[j],4),N[j],round(lo[j],4) if lo[j]<100 else '']
    with (out/'Passive angle sensitivity.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['Tilt','Bracket angle offset deg','Max SA4 residual deg','Contact samples of 540 at nonzero tilt, 3 at level','Sampled minimum gap mm']);w.writerows(worst.values())
margin()
