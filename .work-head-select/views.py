from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.send_header('Content-type','text/html');self.end_headers();self.wfile.write(b'<form method=post><textarea name=images></textarea><button>Save CAD views</button></form>')
 def do_POST(self):
  import urllib.parse,base64
  a,b=urllib.parse.parse_qs(self.rfile.read(int(self.headers['Content-Length'])).decode())['images'][0].split('|')
  for k,v in zip(['printer','head'],[a,b]):
   buf=base64.b64decode(v);assert buf[:2]==b'\xff\xd8';Path(k+'.jpg').write_bytes(buf)
  self.send_response(200);self.end_headers();self.wfile.write(b'Saved both CAD views')
  self.server.done=True
s=HTTPServer(('127.0.0.1',8643),H);s.timeout=150
while not getattr(s,'done',False):s.handle_request()
