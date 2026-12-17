from output import *
p=parts2();m={k:Group(g) for k,g in p.items()}
print('built',[(n,len(g)) for n,g in p.items()],flush=True)
for name,val in [('groups',m),('alps',merged(m))]:
 pickle.dump(val,open(cwd/(name+'.tmp'),'wb'));(cwd/(name+'.tmp')).replace(cwd/(name+'.pkl'))
export(p,'C2 - HC4 ALPS cartridge')
sub={};components=['ALPS mounting plate','Spine','Guide above flexure','Fan yoke','Scarlet fascia','Drive case','Upper trim']
for k,a in p.items():
 if k not in ('Mount','Feed drive','Heatsink cooling','Loom'): continue
 g=Group()
 for n,c,b in a.cad:
  if n in components or k=='Loom':g.cad.append((n,c,b))
 if g.cad:sub[k]=g
export(sub,'C2 - Carrier and lead routes')
for a,b in [(p['Heatsink cooling'].cad[8],p['Loom'].cad[4]),(p['Heatsink cooling'].cad[1],p['Loom'].cad[4])]:
 print('fit',a[0],b[0],a[-1].intersect(b[-1]).Volume(),a[-1].distance(b[-1]),flush=True)
