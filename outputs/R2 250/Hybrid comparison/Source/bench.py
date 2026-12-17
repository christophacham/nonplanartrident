from library import *
def verify():
    new=list(cartridge())
    studbody=stud()
    items=new[:-1]
    log=[]
    for t in (0,15,30):
        for h in range(0,360 if t else 1,15):
            R,_,_,_=radial(t,h)
            g=moving(studbody,R,np.zeros(3))
            for n,part,c,m in items:
                if m!='slide':continue
                vol=overlap(part,g)
                if vol>1e-4:log.append((n,t,h,vol))
    print('Lip, stud, lower seat, sleeve and screw intersections',log,flush=True)
    common,old,hyb=models()
    for ang,hd in [(0,0),(15,330),(30,45),(30,330)]:
        pose=radial(ang,hd)
        allparts=variant(common+hyb,pose)
        boxes=np.array([bounds(g) for i,g in allparts])
        catches=[]
        for j,(p,g) in enumerate(allparts):
            if j<len(common):continue
            masked=np.flatnonzero(((boxes[:j,1]>boxes[j,0]+.0001)&(boxes[:j,0]<boxes[j,1]-.0001)).all(1))
            for k in masked:
                other,body=allparts[k]
                v=overlap(g,body)
                if v>.0001:catches.append((p.station,p.name,other.name,k,round(v,5)))
        print(ang,hd,len(catches),catches[:25],flush=True)
if __name__=='__main__':verify()
