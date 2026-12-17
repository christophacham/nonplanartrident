from fast import *
print('Bodies',len(obj),flush=True)
d=json.load(open('ends.json'))
for k,m in obj.items():
 if 'sleeve' in k.lower() or k.startswith('Plug')and ('H06'in k or 'H07'in k) or k.startswith('MOCK  J6'):
  q=m.bounds.mean(0);s=check1(q,m,k,max(m.extents)*.5+2)
  i=k.split()[0]if not k.startswith(('Plug','MOCK'))else k.split()[2] if k.startswith('Plug')else 'A35'
  c=CollisionManager();c.add_object('s',m);g=c.min_distance_single(obj[i])
  print(k,round(g,4),s[:2],flush=True)
  d[k]=s[:4]
Path('lastends.json').write_text(json.dumps(d))
