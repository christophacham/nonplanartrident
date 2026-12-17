from d16 import *
import re
kit=out/'R2 250'
orig=next(kit.glob('31 DownDraft V15*step'))
text=orig.read_text()
exec(open('r2copy.py').read().split('def local(g):')[1].split('# Preserve')[0].strip().replace('return g.', 'def local(g):return g.'))
exec('def xfer('+open('r2copy.py').read().split('def xfer(')[1].split('text=xfer(')[0].replace('M3x35','M3x25').replace('M3x40','M3x25'))
uppers=[cq.Shape.importBrep(f'upper{i}.brep') for i in [0,3]]
text=xfer(text,uppers[0],61587,8300000,'leftupper')
text=xfer(text,uppers[1],78246,8400000,'rightupper')
dst=kit/'31 DownDraft V16 - hardware.step'
dst.write_text(text.replace('DownDraft V15','DownDraft V16'))
ss=cq.importers.importStep(str(dst)).val().Solids()
print('parts',len(ss),flush=True)
assert len(ss)==90
for i,j in enumerate([5,8]):
 g=ss[j].translate((195.004,-153.251,204.809))
 err=max(abs(box(g)-box(uppers[i])))
 print(i,box(g),g.Volume(),g.isValid(),err)
 assert err<.005 and g.isValid() and abs(g.Volume()-uppers[i].Volume())<.05
orig.rename(Path('r2copy15-previous.step'))
