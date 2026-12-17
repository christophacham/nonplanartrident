"""Five connector visual study in printer coordinates, no CAD writes."""
from pathlib import Path
import numpy as np, pickle, json, gzip, base64
import rend5 as rr
exec(Path('../.working-seated/harness.py').read_text().split('def add(')[0])
ctrl=json.load(open('../.working-full/it2.json'))
P={k:p for k,c,r,p in rr.paths}
edits={};handles={};prefixes={}
def setpath(k,a,rad=7.5):
 handles[k]=np.array(a,float),rad
 pts=rounded(a,rad)[1]
 edits[k]=pts[pts[:,2]<-495].round(3).tolist()
def l(n):
 y=326.2602+n*5.6
 return [[-360.4,y,-509.23],[-353.3,y,-509.7]]
def b(part,n):
 x=(-338.025 if part==1 else -306.025)+n*5.6
 return [[x,360.5,-508.75],[x,352.9,-510.1]]
def dc(part,n):
 x=(-137.06 if part==1 else -104.10)+n*5.6
 return [[x,37.4,-524.35],[x,52,-524.35]]
# Service access at the side rail
for i,k in enumerate(['LP','LN']):
 a=ctrl[k]
 setpath(k,a[:8]+[[-367-i*1.4,347-i*1.8,-535.2-i*1.3],[-378.6,342-i*2,-534-i*1.9],[-378.6,306,-534-i*1.6],[-371,300-i*1.5,-518],[-358,300-i*1.5,-513]]+a[10:],6)
# Rear corner. Each switch/inlet tail is preserved. Only allocations for rendering.
setpath('A02',ctrl['A02'][:2]+[[-331,335,-530],[-340,337.46,-510]]+l(2)[::-1])
setpath('A03',ctrl['A03'][:2]+[[-290,321,-535],[-314,321,-532],[-349.225,334,-527]]+b(1,-2)[::-1])
setpath('A04',ctrl['A04'][:2]+[[-300,317,-537],[-317.225,325,-530]]+b(2,-2)[::-1])
setpath('A20',l(-2)+[[-339,314,-518],[-320,314,-517],[-272.8,315.06,-509.6]]+ctrl['A20'][4:])
setpath('A21',b(1,-1)+[[-343.625,318.5,-516],[-270.2,318.5,-510.2]]+ctrl['A21'][4:])
setpath('A22',b(2,-1)+[[-311.625,321.8,-514],[-267.6,321.8,-510.1]]+ctrl['A22'][4:])
setpath('A10',l(-1)+[[-334,320.66,-519],[-310,325.5,-512],[-243,325.5,-510.6],[-229,318,-525]]+ctrl['A10'][-2:])
setpath('A11',b(1,0)+[[-338.025,329,-518],[-247,329,-510.2]]+ctrl['A11'][-3:])
setpath('A12',b(2,0)+[[-306.025,332.3,-514],[-261,332.3,-510.5]]+ctrl['A12'][-3:])
setpath('A31',l(0)+[[-343,326.26,-523],[-321,335.8,-522],[-255,335.8,-514]]+ctrl['A31'][2:])
setpath('A33',ctrl['A33'][:5]+[[-251,349,-520],[-275,344,-514],[-326.825,344,-517]]+b(1,2)[::-1])
setpath('A34',ctrl['A34'][:5]+[[-277,348,-513],[-294.825,348,-517]]+b(2,2)[::-1])
setpath('A36',b(2,1)+[[-300.425,339.8,-518],[-257,339.8,-510.1]]+ctrl['A36'][2:])
# DC seats on front panel 03. Keep connectors and existing partial routes fixed.
setpath('D10',ctrl['D10'][:3]+[[-225,328,-530],[-206,310,-517],[-207.65,276,-517.7],[-207.65,190,-517.7],[-207.65,165,-517.7],[-207.65,130,-517.7],[-207.65,98,-514.7],[-194,81.2,-513.6],[-148.26,81.2,-513.6]]+dc(1,-2)[::-1],10)
setpath('D11',ctrl['D11'][:3]+[[-220,332,-526],[-209.65,310,-522],[-207.65,276,-520.6],[-207.65,190,-520.6],[-207.65,165,-520.6],[-207.65,130,-520.6],[-207.65,105,-517.9],[-191,84.6,-513.6],[-109.7,84.6,-513.6]]+dc(2,-1)[::-1],10)
setpath('D12',ctrl['D12'][:4]+[[-198,77.6,-515],[-115.3,77.6,-514]]+dc(2,-2)[::-1],8)
setpath('V01',dc(1,2)+[[-125.86,62,-521],[-76,62,-516],[-67.4,73,-517]]+ctrl['V01'][-2:])
setpath('V02',dc(2,2)+[[-92.9,66,-521],[-78,66,-516],[-71,76,-517]]+ctrl['V02'][-2:])
for i,k in enumerate(['K04','K05','EV1','EV2']):
 a=ctrl[k]
 x=[-142.66,-104.10,-137.06,-98.5][i]
 x1=[-149,-146,-155,-152][i]
 z=[-513.9,-514.5,-515,-514][i]
 extra=[[x1,267+4*i,z],[x1,230,z],[x1,200,-514.9],[x1,175,-513],[x1,156,-513],[x1,117+i*2.7,z],[x,92+i*2.6,-515.8]]
 if i==1 or i==3: extra[5:]=[[x1,120+i*3,z],[x,114+i*4,-519.5],[x,94,-521]]
 pos=[77,81,77,77][i]
 prefix=P[k][:pos]
 a=[P[k][pos-1],ctrl[k][7 if i<2 else 14]]
 if i==3:a[1]=[-143.,294,-511.6]
 prefixes[k]=prefix
 setpath(k,a+extra+dc(1 if i%2==0 else 2,[-1,0,0,1][i])[::-1])
 edits[k]=prefix[:-1]+edits[k]
if Path('optimized.json').exists() and 'solve5' not in sys.argv[0]:
 for k,a in json.load(open('optimized.json')).items():
  setpath(k,a,handles[k][1])
  if k in prefixes: edits[k]=prefixes[k][:-1]+edits[k]
def allowed(n,g):return (g!='mock' or n in ['J7','J8']) and g!='wire'
def paint(n,g,c):
 if g=='fanctl' or g=='mock':return 'b18ce7' if c!='263341' else c
 if g=='dc' and c=='39c7e7':return 'ff8e20'
 if g=='dc' and n=='saddle':return '426978'
 return c
hardware=[[n,g,paint(n,g,c),v,f] for n,g,c,v,f in rr.draws if allowed(n,g)]
paths=[[k,c,r,edits.get(k,p)]for k,c,r,p in rr.paths if k!='A35']
# Retain the detours around the rear right frame when clipping the upper machine.
raw={w['id']:np.array(w['points']) for w in json.load(open('../.working-full/paths.json'))}
for run in paths:
 k=run[0]
 if k not in raw: continue
 a=raw[k];ii=np.where(a[:,2]<-495)[0]
 if len(ii)==ii[-1]-ii[0]+1:continue
 ix=np.nonzero(np.diff(ii)>1)[0][-1]+1
 assert np.linalg.norm(a[ii[ix]]-run[3][ix])<.004
 run[3]=a[ii[0]:ii[ix]].round(3).tolist()+run[3][ix:]
def write():
 old=json.loads(gzip.decompress(base64.b64decode(Path('scene.dat').read_text())))[0]
 data=[[n,g,paint(n,g,c),v,f,z]for n,g,c,v,f,z in old if allowed(n,g)]
 Path('scene5.dat').write_text(base64.b64encode(gzip.compress(json.dumps([data,paths],separators=(',',':')).encode(),5)).decode())
def view(k):
 wires=[[n,'wire',c[1:],*rr.tube(p,r/2)] for n,c,r,p in paths]
 def draw(name,w,h,center,span,slope=(0,0),omit=(),detail=False,wire=True):
  if k and name not in k:return
  rr.draws[:]=[m for m in hardware if m[1] not in omit and (wire or m[1] not in ('ties','shell'))]
  if wire:rr.draws.extend([m for m in wires if not detail or m[0] in edits or m[0] in ['A01','A32','FL1','FL2','FL3','FL4','P01','P02','P03','P04']])
  rr.view(name,w,h,center,span,slope,kind=10)
 draw('full5',1240,1450,[-195,158,-525],420)
 draw('cut5',1290,1290,[-195,195,-524],417,omit=['iec','display','skirt'])
 draw('rear5',1130,778,[-310,335,-516],165,omit=['iec','skirt','shell'],detail=True)
 draw('dc5',1080,695,[-121,56,-518],154,(-.13,.29),omit=['display','skirt'])
 draw('port5',1090,732,[-304,334,-514],177,(-.05,-.22),omit=['skirt'])
 draw('unwired5',1060,1060,[-195,195,-524],417,omit=['iec','display','skirt','mock'],wire=False)
if __name__=='__main__':
 if 'data' in sys.argv:write()
 else:view(sys.argv[1:])
