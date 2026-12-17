from pathlib import Path
import sys
source=Path('../cells')
tag=sys.argv[1]
Path('kit/Source').mkdir(parents=True,exist_ok=True)
p=(source/'deliver0.py').read_text().replace('R2 cellular lift','R2 truss lift').replace('V{k}.brep',tag+'{k}.brep').replace("inputs('V')",f"inputs('{tag}')")
Path('parts.py').write_text(p)
p=(source/'sample0.py').read_text().replace('from deliver0','from parts').replace("'V2.brep'",f"'{tag}2.brep'").replace('edit(d,9,10,0)','edit(d,4,5,0)')
Path('samples.py').write_text(p)
p=(source/'thumb.py').read_text().split("if sys.argv[1].startswith('V_')")[0].replace('three black arms','four-wall truss arms').replace('Scale(152)','Scale(156)')+'exec(src)\n'
Path('thumb.py').write_text(p)
p=(source/'plates.sh').read_text().replace('python finaltools.py','').replace(' V_Max) plate="Reinforced arms";;',f' {tag}) plate="four-wall truss arms";;')
Path('plates.sh').write_text(p)
