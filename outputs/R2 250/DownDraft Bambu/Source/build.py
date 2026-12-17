"""Prepare the Bambu variant in the existing R2 frame coordinates using CadQuery 2.8.
The Onshape Part Studios in Trident Main are the source for subsequent changes.
"""
import math
from pathlib import Path
import re
import tempfile
import cadquery as cq
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib

dest=Path(__file__).resolve().parents[1]
outputs=dest.parents[1]
r2=outputs/'DownDraft17'/'R2 250'
org=(-195.004,153.251,-204.809)
def read(p):
    return cq.importers.importStep(str(p)).val().Solids()
def bounds(part):
    b=Bnd_Box()
    BRepBndLib.AddOptimal_s(part.wrapped,b,False,False)
    return b.Get()
def compare(a,b):
    return max(abs(j-k) for j,k in zip(bounds(a),bounds(b)))
def build_front():
    parts=read(next(r2.glob('32*.step')))+read(next(r2.glob('35*.step')))
    names=['Bambu - rounded wave cover','Left M3x6 top BHCS','Left M3 top heat-set','Right M3x6 top BHCS','Right M3 top heat-set']
    assembly=cq.Assembly(name='DownDraft Bambu - cover and hardware')
    for p,n in zip(parts,names,strict=True):
        col='f00000' if p is parts[0] else ('c89a46' if 'heat-set' in n else 'a9b6c2')
        assembly.add(p,name=n,color=cq.Color(*(x/255 for x in bytes.fromhex(col))))
    out=dest/'32 DownDraft Bambu - wave cover.step'
    assembly.export(str(out))
    solids=read(out)
    assert len(solids)==len(parts)==5
    for p,n in zip(parts,names):
        match=min(solids,key=lambda x:compare(x,p))
        print(n,match.isValid(),round(match.Volume(),3),round(compare(match,p),5))
        assert match.isValid() and compare(p,match)<0.004 and abs(match.Volume()-p.Volume())<0.04
    return solids

def build_hardware():
    # Preserve the original AP242 assembly, placement, FYSETC and imported part IDs.
    # The V16 hardware already carries V20's M3x40 pair and aligned upper pair.
    pilot=read(next((outputs/'DownDraft20'/'Prototype parts').glob('01*.step')))[0]
    assert pilot.isValid()
    source=next(r2.glob('31*.step')).read_text()
    # Invert the assembly translation and orientation for the child representation.
    child=pilot.translate((126.699,120.751,66.647)).rotate((0,0,0),(1,0,0),90)
    with tempfile.TemporaryDirectory() as td:
        f=Path(td)/'mount.step'
        child.exportStep(str(f),write_pcurves=False)
        d=f.read_text()
    entities={int(n):a for n,a in re.findall(r'(?ms)^#(\d+)\s*=\s*(.*?);',d)}
    idx,=[k for k,v in entities.items() if v.startswith('MANIFOLD_SOLID_BREP(')]
    trans={idx:61155}
    lines=[]
    def expand(k):
        if k not in trans:trans[k]=9000000+k
        a=entities[k]
        if a.startswith('CONICAL_SURFACE'):
            s,rad=a.rsplit(',',1)
            a=s+','+format(math.degrees(float(rad.rstrip(')'))),'.12f')+')'
        if k==idx:a=a.replace("''","'Bambu upper mount - 5.10 x 3.40 pilot relief'",1)
        def walk(m):
            j=int(m.group(1))
            if j not in trans:expand(j)
            return '#%d'%trans[j]
        a=re.sub(r'#(\d+)',walk,a)
        lines.append(f'#{trans[k]}={a};')
    expand(idx)
    assert not re.search(r'(?m)^#9\d{6}=',source)
    original="#61155=MANIFOLD_SOLID_BREP('Dragon_Mount 24',#61154);"
    assert source.count(original)==1
    source=source.replace(original,'\n'.join(lines)).replace('DownDraft V16','DownDraft Bambu')
    out=dest/'31 DownDraft Bambu - hardware.step'
    out.write_text(source)
    solids=read(out)
    assert len(solids)==90
    mount=solids[4]
    err=compare(mount,pilot.translate(org))
    print('Mount',mount.isValid(),mount.Volume(),pilot.Volume(),err)
    assert mount.isValid() and err<0.003 and abs(mount.Volume()-pilot.Volume())<0.1
    for j in [2,5,6,8]:
        print('Front screw',j,round(solids[j].Volume(),4),solids[j].isValid())
        assert solids[j].isValid()
    return solids
if __name__=='__main__':
    front=build_front()
    hardware=build_hardware()
    for j in [2,5,6,8]:
        assert front[0].intersect(hardware[j]).Volume()<0.01
    print('Verified.')
