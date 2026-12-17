../node_modules/.bin/esbuild viewer.js --bundle --minify --outfile=app.js
"$PY" - <<'PY'
import os
from pathlib import Path as P
(P(os.environ['TR'])/'Installed motion'/'Y120 in Trident.html').write_text(P('shell.html').read_text().replace('__DATA__',P('archive2').read_text()).replace('__JS__',P('app.js').read_text()))
PY
