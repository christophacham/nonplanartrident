from probe import *
from pathlib import Path
import html
d=Path('install120')
code=(r/'T-frame/Source/base.py').read_text()
exec('def bends('+code.split('def bends(')[1].split('def tube(')[0])
routes2=[]
for i in [0,1]:
 pts=[list(pair(i)[0])]
 for e in bends(pair(i),.5):
    div=max(4 if e.geomType()!='LINE' else 1,math.ceil(e.Length()/2.7))
    pts.extend([list(np.round(e.positionAt(j/div).toTuple(),5)) for j in range(1,div+1)])
 routes2.append(pts)
s=next(Path(os.environ['TR']).glob('5N*.fs')).read_text()
s=s.replace('        var found=0;','''        var leadBodies=[];
        const leadPoints=[vector(-211.32048,254.10509,-296.27501),vector(-219.7982,272.03548,-296.89994),vector(-201.6042,265.87512,-289.37449),vector(-206.11176,259.21035,-296.27482)];
        var found=0;''').replace('            var g=0;','''            if (mid[2]>-305 && mid[2]<-280)
                for (var c in leadPoints)
                    if (norm(mid-c)<0.14) leadBodies=append(leadBodies,part);
            var g=0;''').replace('        setVariable(context,"yFrameZ",heights);','''        setVariable(context,"bedWirePose",bed);
        setVariable(context,"yImportedLeads",qUnion(leadBodies));
        setVariable(context,"yFrameZ",heights);''')
s+= (d/'return.fs').read_text().replace('PROBE_XYZ',json.dumps(routes2,separators=(',',':')))
(d/'wired.fs').write_text(s)
(d/'index.html').write_text('<title>Y120 installed routing</title><textarea style="width:95%;height:90vh">'+html.escape(s)+'</textarea>')
print(len(s),flush=True)
