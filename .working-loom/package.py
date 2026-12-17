from pathlib import Path
import re,sys,shutil,zipfile,json,csv
from urllib.parse import unquote
sys.path.insert(0,'.tools')
import markdown
top=Path('../outputs/R2 250')
kit=Path('kit')
dest=top/'Chainless wiring'
source=kit/'Source'
if (source/'solids').exists():shutil.move(source/'solids',Path('rebuilt-validated-solids'))
for f in ('60 Chainless wiring.step','view.json'):
 if (source/f).exists():shutil.move(source/f,'rebuilt-'+f)
shutil.copy2('test-bay.png',kit/'Bay.png');shutil.copy2('test-all.png',kit/'Whole printer.png')
intro=(kit/'Read me.md').read_text()
notes=(kit/'Sources.md').read_text()
for md in [intro,notes,(kit/'Upper routes.md').read_text()]:
 for href in re.findall(r'\]\(([^)]+)\)',md):
  if not href.startswith('https:'):assert (kit/unquote(href)).is_file(),href
page=markdown.markdown(intro+'\n\n'+notes[notes.index('## Read the colors'):],extensions=['tables','sane_lists'])
page=page.replace('href="Sources.md"','href="#colors"').replace('<h2>Read the colors','<h2 id="colors">Read the colors')
colors=['90542E','B97850','1675CF','37B538','ED292C','242227','FFE12A','EEF3EE','53CC50','353C46']
legend=['L','Switched L','N','PE · yellow bands','+5 V / +24 V','DC return','CAN-H','CAN-L','Sensor','Jacket']
bars='<div class="swatches">'+''.join('<span><i style="background:#'+c+'"></i>'+l+'</span>'for c,l in zip(colors,legend))+'</div>'
page=page.replace('Read the colors</h2>','Read the colors</h2>'+bars)
page=page.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
(kit/'Guide.html').write_text('''<!doctype html><html lang="en"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Chaine​less wiring · Trident R2 250</title>
<style>html{scroll-behavior:smooth}body{margin:auto;background:#f4f7fa;color:#1e3243;font:16px/1.54 system-ui,sans-serif}nav{background:#192635;color:white;font-size:14px;font-weight:600;display:flex;align-items:center;justify-content:space-between;padding:14px 5%}nav b{border-left:7px solid #ed352d;padding-left:14px;letter-spacing:.08em}nav a{border-radius:5px;padding:6px 16px;background:#eef8ff;text-decoration:none}main{max-width:940px;margin:32px auto;background:#fff;border:1px solid #dfe7ed;border-radius:16px;padding:3% 4%}h1{font-size:clamp(25px,4vw,37px);line-height:1.15;margin:0 0 14px}h2{font-size:23px;margin-top:38px;line-height:1.25}a{color:#006d70;text-decoration-thickness:1px;text-underline-offset:2px}table{border-collapse:collapse;display:table;width:100%;font-size:15px}th{text-align:left;background:#e5edf3}td,th{padding:12px;vertical-align:top;border-bottom:1px solid #dce5ed}td:first-child{font-weight:600;width:23%}li{padding:5px 0}.scroll{overflow-x:auto}.swatches{display:flex;flex-wrap:wrap;gap:13px;padding:10px 0 20px;font-size:14px}.swatches i{display:inline-block;height:15px;width:21px;box-shadow:inset 0 0 0 1px #1112;margin-right:6px;border-radius:3px;vertical-align:middle}p strong{color:#1d3952}main>p:nth-of-type(2){border-left:4px solid #ea453b;padding:10px 16px;background:#fff4ee}@media(max-width:620px){body{font-size:15px}main{padding:22px 15px;margin:0}nav{padding:12px;font-size:11px}td,th{padding:8px;font-size:13px}}@media print{nav{display:none}body,main{margin:0;padding:0;border:none}tr{break-inside:avoid}}</style>
<nav><b>TRIDENT R2 250</b><a href="Wiring.html">Explore wiring in 3D →</a></nav><main>'''.replace('\u200b','')+page+'</main></html>')
assert len(list(csv.DictReader((kit/'Route schedule.csv').open(encoding='utf-8-sig'))))==98
assert len(list(csv.DictReader((kit/'Tie positions.csv').open(encoding='utf-8-sig'))))==39
assert len(json.loads((source/'Inspection paths.json').read_text()))==160
assert len(json.loads((source/'Controls.json').read_text())['routes'])==80
assert 'pair conflicts 0' in Path('test3.log').read_text()
shutil.copytree(kit,dest,dirs_exist_ok=True)
archive=top/'R2 250 - Chainless wiring.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for f in sorted(kit.rglob('*')):
  if f.is_file():z.write(f,'Chainless wiring/'+str(f.relative_to(kit)))
with zipfile.ZipFile(archive) as z:
 assert z.testzip()==None
 for item in z.namelist():
  assert z.read(item)==(top/item).read_bytes()==(kit/Path(item).relative_to('Chainless wiring')).read_bytes()
 print('Verified',len(z.namelist()),archive.resolve(),archive.stat().st_size)
index=top/'Read me.md'
g=index.read_text()
block='''## Chainless wiring in Main

[3D inspection](Chainless%20wiring/Wiring.html) · [Routing guide and sources](Chainless%20wiring/Guide.html) · [60 Chainless wiring](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/8d002c0dd85d51976ced0e54) · [Wiring package](R2%20250%20-%20Chainless%20wiring.zip)

In **00 Trident R2 250**, open **Display states**. Choose **01 - Wiring on** for the one-USB CAN bridge arrangement, **02 - Wiring off** for mechanical work, or **03 - Wiring and all four USB fit models** for skirt clearance. Tab 27 now colors the bed leads by circuit. The group in 60 provides the fixed continuation routes, seven toolhead leads and restraint references at the parked pose. The 230 V installation, controller interfaces, cable bends and motion still need physical verification.

'''
if '## Chainless wiring in Main' not in g:
 key='## Curved front and USB routing';assert key in g
 index.write_text(g.replace(key,block+key,1))
