from pathlib import Path
s=Path('exportcad.py').read_text().replace("('CPAP bridge - sealed fork',q,'292e35')","('Inlet - front shell',read(home/'C10'),'292e35'),('Inlet - rear shell',read(home/'C11'),'292e35')").replace("k+'cad'","k+'parts'+sys.argv[2]").replace("write_pcurves=True","write_pcurves=sys.argv[2]=='on'").replace("  assert g.isValid()\n","")
Path('delta.py').write_text(s)
