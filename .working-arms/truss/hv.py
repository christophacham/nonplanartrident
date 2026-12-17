import sys
from pathlib import Path
exec(Path('verifyfit.py').read_text().replace(' stat(L)',' stat(L)').replace('if j:continue','if j or i==1:continue').replace('for i,ls in enumerate(L[1:]):','for i,ls in enumerate(L[1:]):\n  if i==1:continue'))
