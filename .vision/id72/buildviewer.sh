set -e
../../.work-hybrid/node_modules/.bin/esbuild controls.js --bundle --minify --legal-comments=inline --outfile=controls.min.js
mkdir -p preview
python - <<'PY'
from pathlib import Path
s=Path('page.html').read_text().replace('__JS__',Path('controls.min.js').read_text().replace('</script','<\\/script'))
Path('preview/index.html').write_text(s)
Path('../../outputs/R2 250/Industrial camera mounts/Inspect mounts.html').write_text(s)
PY
