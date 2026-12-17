from pathlib import Path
import http.server, threading, socket, sys, subprocess as sp, time, os, re,json
base=Path('../../outputs/R2 250/CEF observer').resolve()
def port():
 with socket.socket() as s:
  s.bind(('127.0.0.1',0));return s.getsockname()[1]
api,rtsp,web=port(),port(),port()
pic=base.parent/'70 CEF/C E F views.jpg'
for j,k in enumerate('cef'):
 sp.run(['ffmpeg','-y','-loglevel','error','-i',str(pic),'-vf',f'crop=708:398:{28+j*730}:75,scale=1280:720','-frames:v','1','-q:v','3',k+'.jpg'],check=True)
class Fake(http.server.BaseHTTPRequestHandler):
 def log_message(self,*a): pass
 def do_GET(self):
  if self.path.startswith('/printer/objects/query?'):
   assert self.headers.get('X-Api-Key')=='TEST_KEY'
   b=json.dumps({'result':{'eventtime':123.0,'status':{'print_stats':{'state':'printing'},'motion_report':{'live_position':[125,125,0.3,42]}}}}).encode()
   self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(b);return
  if self.path=='/api/frame.jpeg?src=cam_e':
   self.send_error(503);return
  k=self.path[-1];b=Path(k+'.jpg').read_bytes()
  self.send_response(200)
  if self.path.startswith('/api/frame.jpeg'):
   self.send_header('Content-Type','image/jpeg');self.end_headers();self.wfile.write(b);return
  self.send_header('Content-Type','multipart/x-mixed-replace; boundary=frame');self.end_headers()
  for _ in range(600):
   try:self.wfile.write(b'--frame\r\nContent-Type: image/jpeg\r\nContent-Length: %d\r\n\r\n'%len(b)+b+b'\r\n');self.wfile.flush()
   except (ConnectionResetError,BrokenPipeError):break
   time.sleep(.066)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Fake)
threading.Thread(target=srv.serve_forever,daemon=True).start()
mock=srv.server_port
cfg=(base/'go2rtc.example.yaml').read_text().replace('127.0.0.1:1984',f'127.0.0.1:{api}').replace('127.0.0.1:8554',f'127.0.0.1:{rtsp}').replace('127.0.0.1:8555',f'127.0.0.1:{web}')
cfg=re.sub(r'cam_([cef]): "v4l2:.*?"',lambda m:f'cam_{m[1]}: "http://127.0.0.1:{mock}/test/{m[1]}"',cfg)
Path('local.yaml').write_text(cfg)
def collect(p,expect,telemetry=True):
 a=[sys.executable,'-B',str(base/'observe.py'),'--go2rtc-port',str(p),'--count','3','--interval','0.4']
 if telemetry:a+=['--moonraker-port',str(mock)]
 r=sp.run(a,capture_output=True,text=True,env={**os.environ,'MOONRAKER_API_KEY':'TEST_KEY'},timeout=24)
 print(r.stdout,r.stderr,flush=True);assert r.returncode==expect
 v=Path(r.stdout.strip());obj=json.loads(v.read_text());assert obj['complete']==(expect==0)
 assert len(list(v.parent.glob('*.jpg')))==(9 if expect==0 else 6)
 if telemetry:assert obj['samples'][1]['printer']['telemetry']['eventtime']==123
 if not expect:assert len({item['sha256']for key,item in obj['samples'][0].items() if key!='printer'})==3
p=sp.Popen(['./go2rtc','-config','local.yaml'],stdout=open('go.log','w'),stderr=sp.STDOUT,start_new_session=True)
try:
 for _ in range(50):
  try:socket.create_connection(('127.0.0.1',api),.1).close();break
  except OSError:time.sleep(.1)
 collect(api,0)
 ps=[sp.Popen(['ffprobe','-loglevel','error','-rtsp_transport','tcp','-select_streams','v:0','-show_entries','stream=codec_name,width,height','-of','csv=p=0',f'rtsp://127.0.0.1:{rtsp}/cam_{n}_web'],stdout=sp.PIPE,stderr=sp.PIPE,text=True) for n in 'cef']
 try:
  collect(api,0,False)
  for pr in ps:
   out,err=pr.communicate(timeout=15);print(out,err,flush=True);assert out.startswith('h264,1280,720')
 finally:
  for pr in ps:
   if pr.poll() is None:pr.kill();pr.wait()
 collect(mock,1,False)
 print('PASS',flush=True)
finally:
 import signal
 if p.poll() is None:os.killpg(p.pid,signal.SIGTERM);p.wait(timeout=6)
 srv.shutdown()
