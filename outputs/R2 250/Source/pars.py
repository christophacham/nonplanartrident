import re, numpy as np, cadquery as cq
from pathlib import Path
from collections import defaultdict
base=Path(__file__).resolve().parents[3]
f=(base/'outputs/Simple/ref/trident_assembly.step').read_bytes().split(b'\nDATA;\n')
lines=re.split(rb'\n(?=#\d+=)',f[1].split(b'ENDSEC;')[0])
def line(n):
 i=n-10
 while not lines[i].startswith(b'#%d='%n):
  i+=n-int(lines[i].split(b'=')[0][1:])
 return lines[i]
def refs(n):return [int(x) for x in re.findall(rb'#(\d+)',line(n).split(b'=',1)[1])]
def ids(kind):
 return [int(x.split(b'=')[0][1:]) for x in lines if x.split(b'=',1)[-1].startswith(kind+b'(')]
instances=ids(b'NEXT_ASSEMBLY_USAGE_OCCURRENCE')
pds={refs(n)[-1]:n for n in ids(b'PRODUCT_DEFINITION_SHAPE')}
sdr={refs(n)[0]:n for n in ids(b'SHAPE_DEFINITION_REPRESENTATION')}
sr={refs(n)[0]:n for n in ids(b'SHAPE_REPRESENTATION_RELATIONSHIP')}
ctx={refs(n)[-1]:n for n in ids(b'CONTEXT_DEPENDENT_SHAPE_REPRESENTATION')}
edges={n:refs(n)[-2:] for n in instances}
