import sys,os,csv,json
from pathlib import Path
src=Path(os.environ['V2'])/'Source'
sys.path.insert(0,str(src))
from library import *
out=Path(os.environ['OUT'])/'CAD'
def gen():
    common,orig,m=models()
    A,B,C,D=geometry()
    toret=[]
    for k in range(3):
        for i in range(9):toret.append([k,i,D[16+31*k+i]])
        toret.extend([[k,9,A[10+k]],[k,10,A[19+4*k]]])
    new=[];old=[];ass=cq.Assembly(name='V2 radial modules')
    for j,v in enumerate(m):
        name='V2 '+labels[v.station]+' - '+v.name+' '+str(j+1).zfill(2)
        x=v.geo;assert x.isValid()
        ass.add(x,name=name,color=cq.Color(*(p/255 for p in bytes.fromhex(v.color))))
        lo,hi=bounds(x)
        new.append([v.station, v.movement, name,v.color,((lo+hi)/2).round(4).tolist(),(hi-lo).round(4).tolist()])
    for k,i,g in toret:
        lo,hi=bounds(g);old.append([k,i,((lo+hi)/2).round(4).tolist(),(hi-lo).round(4).tolist()])
    fn=out/'29P Hybrid V2 radial modules.step'
    assert len(old)==33 and len(new)==63
    ass.export(str(fn),write_pcurves=False)
    check=cq.importers.importStep(str(fn)).val()
    matches=[]
    for body in check.Solids():
        lo,hi=bounds(body)
        scores=sorted((np.linalg.norm((lo+hi)/2-c)+np.linalg.norm(hi-lo-d),j)for j,(_,_,_,_,c,d)in enumerate(new))
        matches.append(scores[0][1])
        assert scores[0][0]<.01 and scores[1][0]>.3
    assert check.isValid() and len(set(matches))==len(check.Solids())==63
    print('63 regenerated bodies valid',fn,fn.stat().st_size)
    Path('geometry.json').write_text(json.dumps([new,old]))
    with open(out/'V2 placement.csv','w')as f:
        w=csv.writer(f);w.writerow(['Station','Motion','Part','Color','X','Y','Z','Width X','Depth Y','Height Z'])
        for k,v,n,c,loc,ext in new:w.writerow([labels[k],v,n,c,*loc,*ext])
if __name__=='__main__':gen()
