from setup import *
def comp(rows):
 d=[];total=0
 for k,o in rows.items():
  if k.startswith(('M','H','PE')) or k=='P05':continue
  p=vec(o['points']);D=np.linalg.norm(np.diff(p,axis=0),axis=1)
  a=np.vstack([np.linspace(u,v,n,endpoint=False)for u,v,n in zip(p,p[1:],np.maximum(1,np.rint(D/.5).astype(int)))])
  d.extend((-a[:,2]-508-o['diameter']/2)[a[:,1]>=20])
 print(len(d),np.percentile(d,[25,50,75,90,95,97,99]).round(1),np.round([np.mean(np.array(d)<n)*100 for n in (2,6,10,15,20,27,35,40,50)],1))
old=json.load(open('../.working-loom/kit/Source/Inspection paths.json'))
comp({r['id']:r for r in old if r['id'] in wires});init(sys.argv[1]);comp(R)
