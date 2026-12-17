from http.server import BaseHTTPRequestHandler,HTTPServer
import os,base64
from pathlib import Path
d=Path(os.environ['HC'])/'Views'
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(b'''<title>Y-frame analysis</title><h2>Save result view to project</h2><textarea id="capture"></textarea><button onclick="fetch('/save',{method:'POST',body:document.querySelector('textarea').value}).then(r=>r.text()).then(t=>document.querySelector('output').textContent=t)">Save view</button><output></output>''')
 def do_POST(self):
  if self.path!='/save' or self.headers.get('Origin')!='http://127.0.0.1:8956':return self.send_error(403)
  n=int(self.headers.get('Content-Length',0))
  if n>3000000:return self.send_error(412)
  key,_,content=self.rfile.read(n).partition(b'|')
  if key not in (b'Flat',b'Sides',b'StressA',b'StressB',b'Cases',b'A134',b'B134',b'A48',b'B48'):return self.send_error(404)
  data=base64.b64decode(content)
  if not data.startswith(b'\xff\xd8'):return self.send_error(412)
  file=d/('Onshape '+key.decode()+'.jpg');file.write_bytes(data)
  self.send_response(200);self.end_headers();self.wfile.write(file.name.encode())
HTTPServer(('127.0.0.1',8956),Handler).serve_forever()
