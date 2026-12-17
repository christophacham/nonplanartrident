"""Make the offline viewer. Run context.py only when refreshing CAD assets."""
from pathlib import Path
import subprocess,json,sys,math,gzip,base64
here=Path(__file__).resolve().parent
base=here.parent/'layerbench/web/node_modules'
def build(data,output):
    cad=here/'context.slim.json'
    if not cad.exists():
        subprocess.run([sys.executable,str(here/'context.py')],check=True)
    routes=json.loads(data.read_text())
    assert routes and len(set(r['id']for r in routes))==len(routes)
    for r in routes:
        assert len(r['points'])>1 and r['diameter']>0 and math.isfinite(float(r['length'])),r['id']
    bundle=here/'app.bundle.js'
    if not bundle.exists() or bundle.stat().st_mtime<(here/'inspect.js').stat().st_mtime:
        subprocess.run([str(base/'.bin/rolldown'),'inspect.js','--minify','--format','iife','--platform','browser','--file',str(bundle)],check=True,cwd=here)
    page=(here/'layout.html').read_text()
    page=page.replace('__LICENSE__',(base/'three/LICENSE').read_text()+'\n'+(base/'fflate/LICENSE').read_text()).replace('__BUNDLE__',bundle.read_text().replace('</script','<\\/script'))
    page=page.replace('__ROUTES__',json.dumps(routes,ensure_ascii=False,separators=(',',':'),allow_nan=False).replace('<','\\u003c')).replace('__CAD__',base64.b64encode(gzip.compress(cad.read_bytes(),compresslevel=5,mtime=0)).decode())
    output.write_text(page)
    print(len(routes),'routes',len(set(r['group'] for r in routes)),'groups',output.stat().st_size,'bytes',output)
if __name__=='__main__':
    build(Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'.working-loom/view.json',Path(sys.argv[2]) if len(sys.argv)>2 else here/'Wiring.html')
