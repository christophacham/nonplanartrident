from film23 import *
def encoder(size,filename):
 return subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',size,'-r','30','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-threads','4','-preset','fast','-crf','15','-movflags','+faststart',str(filename)],stdin=subprocess.PIPE)
if __name__=='__main__':
 p=encoder('1920x1080',tmp/'explained.mp4');q=encoder('1050x908',tmp/'clean.mp4')
 starts=[];ends=[];count=0;meta=[];qstarts=[]
 for n,(i,j,t,s,reps)in enumerate(frames):
  if t==0:starts.append(count)
  if t==1:ends.append(count)
  l=Image.open(tmp/f'L{i}.png').convert('RGB');r=Image.open(tmp/f'R{i}.png').convert('RGB')
  film=compose(l,r,j,t,s)
  if t==1:
   film.thumbnail((944,531));film.save(tmp/f'phase{j}.png')
   film=compose(l,r,j,t,s)
  if i==126 and j==2:film.save(tmp/'poster.png')
  a=film.tobytes();b=l.tobytes()
  for idx in range(reps):
   p.stdin.write(a);q.stdin.write(b)
   meta.append([count,i,j,*s]);count+=1
  if n%50==0:print(n,i,count,flush=True)
 p.stdin.close();q.stdin.close()
 assert p.wait()==0 and q.wait()==0
 print(count,starts,ends)
 (tmp/'meta.json').write_text(json.dumps([starts,ends,meta]))
