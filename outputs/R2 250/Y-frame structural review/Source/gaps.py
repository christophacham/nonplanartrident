from structure import *
cases=[]
for k in range(3):
    g=object_for(put(formed(k),k))
    pieces=[object_for(put(r[1],k))for r in [list(ends(k))[0],list(ends(k))[1],list(track())[0][:1]+(list(track())[0][1].translate((offsets[k],0,0)),),('extrusion',extrusion(k))]]
    best=[(1e6,) for _ in pieces]
    for t in range(31):
        for h in range(360 if t else 1):
            pose=compute(t,h);place(g,*change(k,'z',pose))
            for j,f in enumerate(pieces):
                place(f,*change(k,'bed',pose));best[j]=min(best[j],(distance(f,g),t,h))
    for l,b in zip(['Outer cap','Cap screw','Rail','Extrusion'],best):
        print(labels[k],l,b,flush=True);cases.append([labels[k],l,*b])
with open(results/'Fork gap.csv','w',newline='')as f:
 w=csv.writer(f);w.writerow(['Station','Measured to','Minimum mm','Tilt','Heading']);w.writerows(cases)
