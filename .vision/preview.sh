v=/home/redbull/.codex/visualizations/2026/12/15/01a27b13-ead9-7d10-90ea-21b069065a9f/trident-coverage.html
python /home/redbull/.codex/plugins/cache/openai-curated-remote/visualize/1.1.0/skills/visualize/scripts/render.py "$v" --check
python /home/redbull/.codex/plugins/cache/openai-curated-remote/visualize/1.1.0/skills/visualize/scripts/render.py "$v" "$PWD/wrapper.html" --force
python checkviz.py
