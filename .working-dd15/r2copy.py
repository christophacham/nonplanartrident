from collar import *
import re
kit=out/'R2 250'
kit.mkdir(exist_ok=True)
org=(-195.004,153.251,-204.809)
v=cq.importers.importStep(str(out/'DD15 - captive front cover.step')).val().Solids()[0]
bolts=[cq.Shape.importBrep('s%d.brep'%i) for i in (-1,1)]
assem([v]+bolts,out/'DD15 - mounting set.step','DD15 - lower retention',(['DD15 front cover','Left M3x40','Right M3x40'],['dd6746','a9b6c2','a9b6c2']))
assem([v.translate(org)],kit/'32 DD15 wave cover.step','DD15 - wave cover',(['V15 wave cover'],['dd6746']))
def local(g):
 return g.translate((126.699,120.751,66.647)).rotate((0,0,0),(1,0,0),90)
# Preserve the placements and all other BREP definitions from the R2 project's AP242 hardware.
text=next(base.glob('31*.step')).read_text()
def xfer(s,source,number,offset,side):
 p=local(source)
 p.exportStep(f'{side}.step',write_pcurves=False)
 d=Path(f'{side}.step').read_text()
 entities={int(n):a for n,a in re.findall(r'(?ms)^#(\d+)\s*=\s*(.*?);',d)}
 idx=next(k for k,v in entities.items() if v.startswith('MANIFOLD_SOLID_BREP('))
 trans={idx:number};outp=[]
 def expand(k):
  if k not in trans:trans[k]=offset+k
  a=entities[k]
  if a.startswith('CONICAL_SURFACE'):a=a.rsplit(',',1)[0]+',45.)'
  if k==idx:a=a.replace("''",f"'M3x40 SHCS {side}'",1)
  def walk(m):
   j=int(m.group(1))
   if j not in trans:expand(j)
   return '#%d'%trans[j]
  a=re.sub(r'#(\d+)',walk,a)
  outp.append(f'#{trans[k]}={a};')
 expand(idx)
 key=f'#{number}=MANIFOLD_SOLID_BREP'
 orig=[l for l in s.splitlines() if l.startswith(key)][0];assert 'M3x35' in orig
 return s.replace(orig,'\n'.join(outp))
text=xfer(text,bolts[1],39509,8100000,'right')
text=xfer(text,bolts[0],62010,8200000,'left')
dst=kit/'31 DownDraft V15 - hardware.step'
dst.write_text(text.replace('DownDraft V14','DownDraft V15'))
ss=cq.importers.importStep(str(dst)).val().Solids()
print('hardware parts',len(ss),flush=True)
assert len(ss)==90
for i in range(len(ss)):
 g=ss[i].translate((195.004,-153.251,204.809));g.exportBrep('v15hw%d.brep'%i)
 if i in [2,6]:
  err=max(abs(box(g)-box(bolts[1 if i==2 else 0])))
  print(i,box(g),g.Volume(),g.isValid(),err)
  assert err<.005 and g.isValid() and abs(g.Volume()-342.072)<.01
for loc in [kit/'32 DD15 wave cover.step',out/'DD15 - mounting set.step']:
 ps=cq.importers.importStep(str(loc)).val().Solids()
 print(loc,len(ps),[(round(p.Volume(),2),p.isValid()) for p in ps])
 assert all(p.isValid() for p in ps)
