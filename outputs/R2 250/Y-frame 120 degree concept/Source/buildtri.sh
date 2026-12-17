node_modules/.bin/esbuild star.js --bundle --minify --outfile=triview.js
"$PY" - <<'PY'
from pathlib import Path as P
import os,json
p=P(os.environ['TR'])
print('meshes',len(json.loads(P('star120.json').read_text())))
(p/'Y120 viewer.html').write_text(P('starshell.html').read_text().replace('__DATA__',P('star120.json').read_text()).replace('__JS__',P('triview.js').read_text()))
PY
cp star.js build_view.py starshell.html buildtri.sh keycheck.py "$TR/Source/"
