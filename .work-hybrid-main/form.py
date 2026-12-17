from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import base64,html
PAGE="""<!doctype html><meta charset=utf-8><title>R2 document desk</title>
<style>body{font:18px system-ui;margin:30px;color:#18333d}textarea{width:90%;height:135px}button{font-size:18px;padding:10px}article{margin-top:20px}</style>
<h1>Hybrid V2 · Order sheets and installation</h1><label>Capture or project text<br><textarea id="data"></textarea></label><br>
<button id="save">Save to local project</button> <output>Ready</output>
<article>Design text for the new feature<br><textarea id="source" readonly>***</textarea></article>
<script>
document.querySelector('button').onclick=async()=>{const data=document.getElementById('data');const r=await fetch('/save',{method:'POST',body:data.value});document.querySelector('output').textContent=await r.text();if(r.ok)data.value=''}
</script>"""
class H(BaseHTTPRequestHandler):
 def content(self,data,mime):
  self.send_response(200);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  src=Path('hybrid.fs')
  self.content(PAGE.replace('***',html.escape(src.read_text()) if src.exists() else '').encode(),'text/html; charset=utf-8')
 def do_POST(self):
  if self.path!='/save' or self.headers.get('Origin')!='http://127.0.0.1:8803':return self.send_error(403)
  size=int(self.headers['Content-Length'])
  if size>4000000:return self.send_error(400)
  s=self.rfile.read(size).decode(); key,_,v=s.partition('|')
  if key in ['cartA','cartB','cadBed','cadMain','verified','tilt','trial','cartAlt','cadRail']:
   data=base64.b64decode(v);ext='.jpg'
   if data[:2]!=b'\xff\xd8':return self.send_error(422)
  elif key in ('cartdata','sourceid','report','onshape','sourcecheck','afterstage','assembly'):
   ext='.txt';data=v.encode()
  else:return self.send_error(412)
  Path(key+ext).write_bytes(data);self.content(('Saved '+key+' '+str(len(data))).encode(),'text/plain')
ThreadingHTTPServer(('127.0.0.1',8803),H).serve_forever()
