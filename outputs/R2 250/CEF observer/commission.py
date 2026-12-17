#!/usr/bin/env python3
"""V4L2 capture test and local go2rtc configuration builder for the Trident."""
from pathlib import Path
import argparse, subprocess as sp, re, concurrent.futures, time, sys, json, shutil
from urllib.parse import urlencode

def read_map(path):
    rows = {}
    seen = set()
    for line in Path(path).read_text().splitlines():
        s = line.split('#',1)[0].strip()
        if not s: continue
        name,dev,size,fps = s.split()
        if name not in list("ABCDEF") or name in rows:
            raise ValueError("Use unique station names A to F")
        if not re.fullmatch(r'/dev/(v4l/by-path/[a-zA-Z0-9.:_+-]+|video[0-9]+)', dev):
            raise ValueError('Use /dev/v4l/by-path/... or /dev/videoN')
        if not re.fullmatch(r'[1-9]\d*x[1-9]\d*',size) or not 1<=int(fps)<=120:
            raise ValueError("Invalid size or frame rate")
        real=Path(dev).resolve()
        if real in seen: raise ValueError('Two stations point to the same capture node')
        seen.add(real)
        rows[name]=(dev,size,int(fps))
    if not rows: raise ValueError("No stations in map")
    return rows

def list_cams():
    paths=sorted(Path('/dev/v4l/by-path').glob('*-video-index0')) or sorted(Path('/dev').glob('video[0-9]*'))
    if shutil.which('lsusb'):sp.run(['lsusb','-t'])
    if not paths: print('No local V4L2 nodes found.')
    for p in paths:
        print(str(p), '->',p.resolve(),flush=True)
        sp.run(['v4l2-ctl','-d',str(p),'--list-formats-ext'])

def gen(rows):
    print('api:\n  listen: "127.0.0.1:1984"\nrtsp:\n  listen: "127.0.0.1:8554"\nwebrtc:\n  listen: "127.0.0.1:8555"\nstreams:')
    for name,(dev,size,fps) in rows.items():
        url='v4l2:device?'+urlencode(dict(video=dev,input_format='mjpeg',video_size=size,framerate=fps),safe='/:')
        print('  cam_'+name.lower()+': '+json.dumps(url))
        print('  # http://127.0.0.1:1984/api/stream.mjpeg?src=cam_'+name.lower())

def test(item,seconds):
    name,(dev,size,fps)=item
    args=['ffmpeg','-nostdin','-v','warning','-progress','pipe:1','-nostats','-f','v4l2',
          '-input_format','mjpeg','-video_size',size,'-framerate',str(fps),'-i',dev,
          '-t',str(seconds),'-map','0:v:0','-c:v','copy','-f','null','-']
    start=time.monotonic()
    try: r=sp.run(args,capture_output=True,text=True,timeout=seconds+20)
    except sp.TimeoutExpired:return False,name+' timed out'
    elapsed=time.monotonic()-start
    count=int((re.findall(r'^frame=\s*(\d+)',r.stdout,re.M) or [0])[-1])
    ratio=count/(fps*seconds)
    ok=r.returncode==0 and ratio>=.97 and elapsed<seconds*1.05+5
    return ok,f"{name}  {count} frames, {ratio:.1%} of target, {elapsed:.1f}s wall time  "+('OK' if ok else 'CHECK')+('\n'+r.stderr[-900:] if r.stderr else '')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['list','test','config'])
    p.add_argument('map',nargs='?',default='ports.txt')
    p.add_argument('--seconds',type=int,default=60)
    a=p.parse_args()
    if a.action=='list':return list_cams()
    rows=read_map(a.map)
    if a.action=='config':return gen(rows)
    if a.seconds<5:p.error('Choose at least 5 seconds')
    if not shutil.which('ffmpeg'):p.error('Install FFmpeg')
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(rows)) as pool:
        results=list(pool.map(lambda i:test(i,a.seconds),rows.items()))
    for _,s in results:print(s)
    return 0 if all(ok for ok,_ in results) else 1
if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,OSError) as err:sys.exit(str(err))
