import os,base64
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
base=Path(os.environ['XOUT'])
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path not in ['/','/review','/save']:return self.send_error(404)
  s=(base/'Y-frame wiring in motion.html').read_bytes()
  if self.path=='/save':s=b'''<title>Y-frame review</title><textarea></textarea><button onclick="fetch('/save',{method:'POST',body:document.querySelector('textarea').value}).then(v=>v.text()).then(t=>document.querySelector('output').textContent=t)">Save preview</button><output></output>'''
  self.send_response(200);self.send_header('Content-type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(s)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(s)
 def do_POST(self):
  if self.path!='/save' or self.headers.get('Origin')!='http://127.0.0.1:8937':return self.send_error(403)
  n=int(self.headers['Content-Length'])
  if n>3000000:return self.send_error(422)
  name,_,v=self.rfile.read(n).partition(b'|')
  if name not in (b'Rear',b'Whole',b'Bay',b'Saddle',b'Probe',b'Wired'):return self.send_error(404)
  raw=base64.b64decode(v)
  if not raw.startswith(b'\xff\xd8'):return self.send_error(422)
  f=base/'Views'/(name.decode()+'.jpg');f.write_bytes(raw)
  self.send_response(200);self.end_headers();self.wfile.write(f.name.encode())
ThreadingHTTPServer(('127.0.0.1',8937),H).serve_forever()
