# A1 mini C3 airflow viewer

Interactive 3D view of the C3 study: streamlines from the 5015 mouth, colored by the C3 exit they leave through, with speed cuts and readouts for bare/sock at 80% and 100% fan.

Open `index.html` through any local web server, for example `python3 -m http.server` in this folder, then go to http://127.0.0.1:8000. A file:// URL cannot fetch the data files. `export.py` regenerates the data from the solved cases in `.a1-c3-flow/run`. Mesh and path data ship as base64 `.txt`, because the hosted copy cannot serve `.bin` files.

Hosted copy: https://claude.ai/artifact/LRGd8cJybjToDMYYJDDX8E
