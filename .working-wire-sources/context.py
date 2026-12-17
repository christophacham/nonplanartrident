"""Build a small, indexed CAD backdrop in printer coordinates (millimetres)."""
from pathlib import Path
import struct,json,io,sys,re
from collections import defaultdict
from zipfile import ZipFile
import base64
import numpy as np,trimesh as tr
import cadquery as cq
root=Path(__file__).resolve().parent.parent
base=root/'outputs/R2 250'
dl=Path.home()/'Downloads'
HERE=Path(__file__).resolve().parent
acc=defaultdict(list)
def add(layer,color,m,limit=0):
    if not len(m.faces):return
    if limit and len(m.faces)>limit*1.10:
        import meshoptimizer as mo
        v=np.ascontiguousarray(m.vertices,dtype=np.float32);f=np.ascontiguousarray(m.faces,dtype=np.uint32).reshape(-1)
        dst=np.empty_like(f)
        error=0.00035 if color in ('68757F','73808A') else 0.002 if color in ('C0C9D0','40515D','485867') else .007
        n=mo.simplify(dst,f,v,target_index_count=3*limit,target_error=error)
        if n>=12:
            m=tr.Trimesh(v,dst[:n].reshape(-1,3),process=False)
            m.remove_unreferenced_vertices()
    acc[layer,color].append(m)
def stl(buf):
    return tr.load(io.BytesIO(buf),file_type='stl')
def parts(filename):
    with ZipFile(dl/filename) as z:
        for n in z.namelist():
            if n.endswith('.stl'):
                yield n.split(' - ',1)[1][:-4],stl(z.read(n))
def step(path):
    items=cq.importers.importStep(str(base/path)).val().Solids()
    for i,item in enumerate(items):
        v,f=item.tessellate(.12,.31)
        yield i,tr.Trimesh(np.asarray([p.toTuple() for p in v]),f)
def bottom():
    for i,(tag,m) in enumerate(parts('R2 50B four-panel comparison.zip')):
        add('bay','68757F' if tag[:2] in ('02','03') else '73808A',m,48000)
    for tag,m in parts('R2 direct integral skirts.zip'):
        if 'curved front' in tag:continue
        add('bay','B73232' if 'accent' in tag else '485867',m,14500 if 'grille' in tag or 'Rear IEC' in tag else 1650)
    add('front','40515D',tr.load(dl/'R2 51C front with Pi ties.stl'),15000)
    for name,m in parts('R2 52 Pi and four USB references.zip'):
        if name.startswith('USB '):continue
        typ='display';i=name[:4]
        col=('28495B' if i in ['2727','0031'] else '45736A' if max(m.extents)>48 else '788890' if max(m.extents)>7 else '3B4852')
        add(typ,col,m,1550 if max(m.extents)>14 else 210)
    for name,m in parts('R2 direct 6020 hardware.zip'):
        i=int(name[:4]) if name[:4].isdigit() else -1
        col='6E7D88';n=1350
        if i==2772:col='176065';n=1800
        elif i in [2775,2813,2814,2800,2801]:
            col={2775:'C0C9D0',2813:'909EA8',2814:'B5BDC5',2800:'77848D',2801:'949DA4'}[i]
            n=13000 if i in [2814,2775] else 6300
        elif '6020' in name:
            col='45535F' if i in [2769,2770,2774,2777] else '74818D';n=2900
        elif i in [2780,2782,2783]:col='CD863E'
        elif 'SSR' in name:col='929FA7'
        elif i==2903:col='368A79';n=2800
        elif 'Controller' in name:
            col='46545C' if max(m.extents)>5 else '869395';n=260
        elif 'IEC' in name:col='404E57';n=460
        elif i<0 or max(m.extents)<25:n=170
        add('bay',col,m,n)
    for prefix in ['54','55']:
        add('bay','556472',tr.load(next(base.glob(prefix+' *.stl'))),4500)
    for i,m in step('56 Low profile supports.step'):add('bay','465460',m,600)
    # The three lead screw motors are also visible with the printer upside down.
    for x,y in [(-357.98,36),(-32.01,36),(-195,358)]:
        for z,h,c in [(-533,32,'66747D'),(-555,12,'485867')]:
            b=tr.creation.box((42,42,h));b.apply_translation([x,y,z]);add('bay',c,b)
        add('bay','A3ADB5',tr.creation.cylinder(7.,4,sections=16).apply_translation([x,y,-562]))
    print('bay',sum(len(m.faces) for (layer,c),l in acc.items() for m in l),flush=True)
def upper():
    scene=tr.load_scene(base/'Crossbow C unified/Trident with C.glb')
    for i,(tag,m) in enumerate(scene.geometry.items()):
        # Omit obsolete level bed, cable, skirt and servo paths.
        if 28<=i<=33 or i in (52,53,54,79):continue
        m=tr.Trimesh((m.vertices[:,[0,2,1]]*[1,-1,1])*1000+[-195,195,-300],m.faces.copy())
        if i<28:
            t=m.triangles_center
            m.update_faces((t[:,2]>-520.1)&(t[:,1]<402.8))
            m.remove_unreferenced_vertices()
        if not len(m.faces):continue
        mat=tag[-6:] if re.fullmatch('[0-9a-fA-F]{6}',tag[-6:]) else '4D5A65'
        if mat.lower() in ('df202c','ef3539'):mat='C43535'
        n=11000 if i in [0,4,5,23,26,52] else 4700 if i<54 else 450
        add('upper',mat,m,n)
    for i,m in step('T-frame/T frame - saved tilt.step'):
        if i>47 and i not in [57,60]:continue
        add('upper','9AAFBF' if i<10 else 'B88144' if 33<=i<42 else '55697B',m,1700 if max(m.extents)>100 else 350)
    for i,m in step('Four-wall truss arms/R2 truss lift - 15 degrees.step'):
        if i<16:continue
        add('upper','52677A' if (i-16)%31==0 else '818E9C',m,2800 if (i-16)%31==0 else 180)
    for i,m in step('Inside bed cable cover/Inside cover - saved 15 degrees.step'):
        add('upper','5D6B78',m,1200)
def save():
    info=[];total=0
    def b64(a):return base64.b64encode(a.tobytes()).decode('ascii')
    for (layer,col),parts in acc.items():
        m=tr.util.concatenate(parts)
        v=np.rint(m.vertices*40).astype(np.int32)
        if np.abs(v).max()>32767:raise ValueError((layer,col,m.bounds))
        v=v.astype('<i2')
        k='<u2' if len(v)<65536 else '<u4'
        info.append([layer,'#'+col,b64(v),b64(m.faces.astype(k)),k[-1]])
        total+=len(m.faces)
    data=json.dumps(info,separators=(',',':'))
    stage=HERE/'stage.json';stage.write_text(data);stage.replace(HERE/'context.slim.json')
    print('done',len(info),total,len(data),flush=True)
if __name__=='__main__':
    from hose import hose
    hose(add,root,dl,stl)
    bottom();upper();save()
