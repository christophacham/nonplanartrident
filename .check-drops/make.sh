set -e
T="/home/redbull/.codex/visualizations/2026/12/15/01a27aad-a8e2-7843-b534-16cb0d665c0d/trident-cable-drops.html"
python - "$T" <<'PY'
import sys,pathlib
from pathlib import Path
Path(sys.argv[1]).write_text(Path('deck.tpl').read_text().replace('DECK_DATA',Path('top.json').read_text()))
PY
/usr/bin/python3 /home/redbull/.codex/plugins/cache/openai-curated-remote/visualize/1.1.0/skills/visualize/scripts/render.py "$T" --check
/usr/bin/python3 /home/redbull/.codex/plugins/cache/openai-curated-remote/visualize/1.1.0/skills/visualize/scripts/render.py "$T" "$PWD/test.html" --force
node qa.cjs
