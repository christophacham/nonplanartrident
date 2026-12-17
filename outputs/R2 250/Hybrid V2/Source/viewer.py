from pathlib import Path
import os,subprocess
src=Path(__file__).resolve().parent
cache=Path(os.environ.get('WORK',src/'cache'))
es=cache/'node_modules/.bin/esbuild'
subprocess.run([str(es),str(src/'view.js'),'--bundle','--minify','--outfile='+str(cache/'view.min.js')],env={**os.environ,'NODE_PATH':str(cache/'node_modules')},check=True)
code=(cache/'view.min.js').read_text().replace('</script>','<\\/script>')
content=(src/'layout.html').read_text().replace('PAYLOAD_HERE',(cache/'parts.txt').read_text()).replace('CODE_HERE',code)
(src.parent/'Explore Hybrid V2.html').write_text(content)
