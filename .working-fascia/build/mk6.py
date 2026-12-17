from pathlib import Path
s=Path('bb5.py').read_text()
s=s.replace('(147,3.24)','(147,3.18)').replace('   cuts.append(plan(-588,-525.06,[(i*x-r*.7071,-r*.7071),(i*x+r*.7071,-r*.7071),(i*x,-r*1.4142)]))','''   # The short flat over the outer access keeps the blind honeycomb intact.
   top=3.28 if x==147 else 4.86
   d=r*1.4142-top
   cuts.append(plan(-588,-525.06,[(i*x-2,-r*1.4142+2),(i*x+2,-r*1.4142+2),(i*x+d,-top),(i*x-d,-top)]))''')
# End the screen brace with a recessed bevel under the accent.
s=s.replace('(-71,-586),(-74,-583),(-75,-580)','(-68.5,-586),(-74,-582.5),(-75,-580)')
Path('bb6.py').write_text(s)
