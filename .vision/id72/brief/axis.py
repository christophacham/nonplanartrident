import re
from pathlib import Path
for fn in ['side.step','BeltedZ.step']:
 s=Path(fn).read_text().replace('\n','');dat={int(i):v for i,v in re.findall(r'#(\d+)=([^;]+);',s) if any(k in v for k in ['OCCURRENCE','ASSEMBLY_USAGE','PRODUCT_DEFINITION','AXIS2_PLACEMENT_3D','REPRESENTATION_RELATIONSHIP','ITEM_DEFINED_TRANSFORMATION','CONTEXT_DEPENDENT_SHAPE_REPRESENTATION','CARTESIAN_POINT','DIRECTION','PRODUCT('])}
 print(fn,[r for i,r in dat.items()if 'GE5C' in r and 'CATEGORY' not in r][:10])
 print(next((r for i,r in dat.items() if 'ITEM_DEFINED_TRANSFORMATION' in r),0))
