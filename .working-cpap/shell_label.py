from pathlib import Path
from setup import *
import re
for k in (35,42):
 p=next(out.glob(str(k)+'*.step'))
 print(k,re.findall(" = PRODUCT\\('([^']+)'",p.read_text())[:4])
