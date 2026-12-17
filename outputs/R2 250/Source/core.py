from pars import *
# Remove the stock tool, chains, Z bed and carriages, replacement panels, skirts, DIN assembly and jigs. Keep the R2 carriage on the X rail.
exclude={7152,7157,7397,7443,7444,7445,7446,7447,7448,7449,7454,6850,6851,6852,6853,7486,7350,6952,7109,7110,7111,7112,7113,7477,7478,7490}
roots={2547916}
nodes=set(roots);keep=set()
while True:
 prev=len(keep)
 for n,(u,v) in edges.items():
  if n not in exclude and u in nodes:keep.add(n);nodes.add(v)
 if len(keep)==prev:break
todo=[ctx[pds[n]] for n in keep]
for n in nodes:
 s=sdr[pds[n]];todo.append(s);t=refs(s)[1]
 if t in sr:todo.append(sr[t])
picked=set()
def complete():
 while todo:
  n=todo.pop()
  if n in picked:continue
  picked.add(n);todo.extend(refs(n))
complete()
print('closure',len(picked),len(keep),len(nodes),len(set(instances)&picked),flush=True)
assert set(instances)&picked==keep
md=refs(10);styles=[]
for n in md[:-1]:
 r=refs(n)
 if b'=STYLED_ITEM(' in line(n) and r[-1] in picked:styles.append(n)
 elif b'OVER_RIDING_STYLED_ITEM' in line(n) and r[1] in picked and all(rr in picked for rr in r[3:]):styles.append(n)
todo.extend(styles+[md[-1]])
complete()
assert set(instances)&picked==keep
ren={b'Trident_Assembly':b'10 R2 chassis',b'Gantry':b'11 R2 gantry',b'Frame':b'12 R2 frame',b'Z Assembly':b'13 R2 Z drives and rails',b'Skirt':b'14 R2 feet',b'Panels':b'15 R2 rear and undershield',b'Filament_Path':b'16 R2 spool'}
def pretty(n):
 b=line(n)
 if b'=PRODUCT(' in b or b'=PRODUCT_DEFINITION(' in b or n in range(7483,7490):
  for x,y in ren.items():
   for suf in (b'',b':1'):b=b.replace(b"'"+x+suf+b"'",b"'"+y+b"'")
 return b
with open(Path(__file__).resolve().parents[1]/'10 R2 chassis.step','wb') as out:
 out.write(f[0]+b'\nDATA;\n#10=MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION(\'\',('+b',\n'.join(b'#%d'%n for n in styles)+b'),#%d);\n'%md[-1])
 for n in sorted(picked):out.write(pretty(n)+b'\n')
 out.write(b'ENDSEC;\nEND-ISO-10303-21;\n')
print('styles',len(styles),len(md),len(picked))
