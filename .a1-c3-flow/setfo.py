"""set endTime and add iteration-averaging + ring probes to a case controlDict. usage: setfo.py CASE END AVGSTART"""
import sys, re, numpy as np
from pathlib import Path
c, end, start = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
f = Path(__file__).resolve().parent / 'run' / c / 'system/controlDict'
s = f.read_text()
s = re.sub(r'endTime \d+;', f'endTime {end};', s)
s = re.sub(r'\n fieldAverage1 \{.*?\n \}\n ringProbes \{.*?\n \}\n', '\n', s, flags=re.S)
pts = []
for r in (2.5, 3.5, 5.0, 7.0):
    for a in np.arange(16) * np.pi / 8:
        pts.append('(%.6e %.6e %.6e)' % (r * np.cos(a) * 1e-3, r * np.sin(a) * 1e-3, 0.35e-3))
fo = ''' fieldAverage1 { type fieldAverage; libs ("libfieldFunctionObjects.so"); timeStart %d; writeControl writeTime;
   fields ( U { mean on; prime2Mean off; base iteration; } p { mean on; prime2Mean off; base iteration; } ); }
 ringProbes { type probes; libs ("libsampling.so"); writeControl timeStep; writeInterval 2; fields (U);
   probeLocations ( %s ); }
''' % (start, ' '.join(pts))
i = s.rindex('}')
s = s[:i] + fo + s[i:]
f.write_text(s)
print(c, 'endTime', end, 'avg from', start)
