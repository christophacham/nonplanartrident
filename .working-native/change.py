from pathlib import Path
s=Path('tune4.py').read_text()
s=s.replace(' mass[k]=m',''' if k not in "D10 D11 D12 V01 V02 E00 E01 K04 K05 F00 F01 F02 F10 F11 F12 S01 S10 S11 S12 A02 A03 A04 A10 A11 A12 A20 A21 A22 A33 A34 A35 A36 A31".split():m*=0
 if k.startswith(('FL','FR')):m*=0.
 if k in ['F00','F01','F02','K04','K05','S01']:m[:-3]=0.
 if k in ['A20','A21','A22']:m[4:]=0.
 if k in ['V01','V02']:m[3:]=0.
 if k in ['S10','S11']:m[2:-4]=0.
 if k=='D12':m[6:-2]=0
 if k in ['A31']:m[4:]=0.
 if k in ['A02','A03','A04']:m[:-4]=0.
 if k in ['A33','A34']:m[1:3]=0.
 mass[k]=m''')
s=s.replace(' for k,p in zip(ids,points):',''' for k,p in zip(ids,points):
  if mass[k].max()==0:continue
  for obj,(name,mn,mx) in boxes.items():
   delta=np.maximum(p-vec(mx),vec(mn)-p)
   idx=delta.argmax(axis=1);dist=delta.max(axis=1)-radi[k]
   if k+'-0' in ports and ports[k+'-0'][0]==obj:dist[:int(6/ds)+2]=100
   if k+'-1' in ports and ports[k+'-1'][0]==obj:dist[-int(6/ds)-2:]=100
   if k=='A35' and obj=='J6' or k=='A36' and obj=='J7':continue
   if dist.min()<.4:
    j=dist.argmin();a=idx[j];n=np.eye(3)[a]*(1 if p[j,a]>(mx[a]+mn[a])/2 else -1)
    x,v=grad(k,p[j],n);constraint(x,v,min(3,.36-dist[j]),2.)
    if dist[j]<.08:obs.append((k,obj,round(dist[j],2),p[j].round(1).tolist()))
''').replace("make()\ndef newpath", """make()
boxes=json.load(open('../.working-native/mock.json'));ports=json.load(open('../.working-native/port.json'))
def newpath""")
s=s.replace('range(29)','range(36)').replace('for k in ids:\n  q=R','for k in ids:\n  q=R')
Path('adjustNative.py').write_text(s)
