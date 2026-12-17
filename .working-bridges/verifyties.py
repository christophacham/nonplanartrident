from prepare import *
src=Path('../outputs/BLDC hex deck/CAD source')
data=json.loads((src/'lattice.json').read_text())
f=(src/'meshcheck.py').read_text().replace('from parms import *','').split('if __name__')[0];exec(f)
assert len(data['cells'])==218 and len(data['portals'])==499
parts=[solid(tr.load(out/(n+'.stl'))) for n in names[:4]]
strapTest=solid(strap(3.6,1.4))
count=np.zeros(218,int); bad=[]
for k,(x,y,a,i,j) in enumerate(data['portals']):
 p=strapTest.rotate([0,0,a]).translate([x,y,0])
 for q in parts:
  l,b,z,r,h,Z=q.bounding_box()
  if not l-9<=x<=r+9 or not b-9<=y<=h+9:continue
  hit=q^p
  if not hit.is_empty() and abs(hit.volume())>.00001:
   bad.append((k,x,y,hit.volume()));break
 else:count[i]+=1;count[j]+=1
print('3.6 x 1.4 mm strap, 499 routes checked. Blocked',len(bad),bad[:5],'cells with access',np.count_nonzero(count),'min openings',count.min(),flush=True)
assert not bad and count.min()>=1
