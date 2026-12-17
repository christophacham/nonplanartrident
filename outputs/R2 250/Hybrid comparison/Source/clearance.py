from library import *
from compare import mesh,object_for,place,hit
import gzip,base64,json,csv,fcl
I=np.eye(3)
def ductref():
    page=(root/'Four-wall truss arms/Bed travel.html').read_text()
    chunks=json.loads(gzip.decompress(base64.b64decode(page.split('id=payload>')[1].split('</script>')[0])))
    return mesh([(np.frombuffer(base64.b64decode(v),'<i2').reshape(-1,3)/40,
                  np.frombuffer(base64.b64decode(f),'<u4').reshape(-1,3)) for n,c,v,f in chunks if n=='duct'])
def distance(a,b):return fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())
def study():
    common,orig,hyb=models()
    plate=object_for(*(e.geo for e in common if e.movement=='bed'))
    guides=[object_for(*(e.geo for e in hyb if e.movement=='guide' and e.station==k)) for k in range(3)]
    slides=[object_for(*(e.geo for e in hyb if e.movement=='slide' and e.station==k)) for k in range(3)]
    studgrp=object_for(*(e.geo for e in hyb if e.movement=='stud'))
    duct=ductref()
    rows=[]; sample=[]
    for tilt in range(31):
        for hd in range(360 if tilt else 1):
            R,O,z,tr=radial(tilt,hd)
            buffers=np.minimum(tr+14.5,31.5-tr)
            place(plate,R,O)
            place(studgrp,R,O)
            row=[tilt,hd,*z,*tr,*buffers]
            for k in range(3):
                a=place(guides[k],I,[0,0,z[k]])
                b=place(slides[k],I,[*(dirs[k]*tr[k]),z[k]])
                row.extend([int(hit(plate,a)),int(hit(plate,b)),int(hit(studgrp,a)),int(hit(duct,a)),int(hit(duct,b))])
                if (tilt%5==0 and hd%10==0) or (tilt==15 and hd==330):
                    sample.append((tilt,hd,k,distance(plate,a),distance(plate,b),distance(studgrp,a),distance(duct,a),distance(duct,b)))
            rows.append(row)
        print('tilt',tilt,'clashes',np.array(rows)[:,11:].sum(),flush=True)
    columns=['T frame vs arm','T frame vs slider','Stud vs arm','Duct vs arm','Duct vs slider']
    with (dest/'Travel.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['Tilt','Heading']+[tag+' '+s for tag in ['Z','Travel','Stop gap'] for s in labels]+[s+' '+t for s in labels for t in columns])
        for row in rows:w.writerow([round(float(x),4) if isinstance(x,(float,np.floating))else int(x) for x in row])
    with (dest/'Sample gaps.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['Tilt','Heading','Station',*columns]);w.writerows([[t,h,labels[k],*[round(x,4)for x in v]]for t,h,k,*v in sample])
    A=np.array(rows);B=np.array(sample)
    print('travel minimum',A[:,5:8].min(0),'maximum',A[:,5:8].max(0),'reserve',A[:,8:11].min(0),'min gaps',B[:,3:].min(0))
    for i in range(11,A.shape[1]):
        if A[:,i].sum():print('first collision',labels[(i-11)//5],columns[(i-11)%5],A[A[:,i]>0,:2][:1],A[:,i].sum())
    assert len(rows)==10801 and not A[:,11:].any() and np.min(A[:,8:11])>0
if __name__=='__main__':study()
