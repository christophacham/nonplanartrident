from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import os,html
d=Path(os.environ['TR'])
class S(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path not in ('/','/view'):return self.send_error(404)
  p=(d/'Y120 viewer.html').read_bytes() if self.path=='/view' else ('<title>Y120 motion source</title><textarea style="width:90%;height:85vh">'+html.escape((d/'5N Y120 - pose.fs').read_text())+'</textarea>').encode()
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(p)));self.end_headers();self.wfile.write(p)
HTTPServer(('127.0.0.1',8963),S).serve_forever()
