from analyze import *
import subprocess
import sys
for n in sys.argv[1:]:
 p=Path(n)
 print(n,flush=True)
 for k in sorted(v for v in p.glob('[1-9]*') if (v/'phi').exists()):
  f=k/'stats.txt'
  if not f.exists():
   t,u=calc(n,int(k.name))
   f.write_text('%s  Q %.2f  pressure %.1f  mean %.2f   weak %.2f    F %.2f   R %.2f'%(k.name,t['net'],t['Ptotal'],t['mean'],t['weakest'],t['Front'],t['Rear']))
  print(f.read_text(),flush=True)
