set -e
node_modules/.bin/esbuild view.js --bundle --minify --outfile=client.js
python - <<'PY'
from pathlib import Path
import os
dest=Path(os.environ['XOUT'])/'Y-frame wiring in motion.html'
s=Path('index.html').read_text().replace('###MODEL###',Path('b64').read_text()).replace('###BUNDLE###','/*'+Path('node_modules/three/LICENSE').read_text()+'*/\n'+Path('client.js').read_text().replace('</script','<\\/script'))
dest.write_text(s)
print(dest,dest.stat().st_size)
PY
