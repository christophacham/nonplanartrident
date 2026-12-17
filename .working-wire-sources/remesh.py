from pathlib import Path
p=Path('context.py');s=p.read_text()
s=s[:s.index('    if limit and')] + '''    if limit and len(m.faces)>limit*1.10:
        import meshoptimizer as mo
        v=np.ascontiguousarray(m.vertices,dtype=np.float32);f=np.ascontiguousarray(m.faces,dtype=np.uint32).reshape(-1)
        dst=np.empty_like(f)
        error=0.00035 if color in ('68757F','73808A') else 0.002 if color in ('C0C9D0','40515D','485867') else .007
        n=mo.simplify(dst,f,v,target_index_count=3*limit,target_error=error)
        if n>=12:
            m=tr.Trimesh(v,dst[:n].reshape(-1,3),process=False)
            m.remove_unreferenced_vertices()
''' + s[s.index('    acc[layer,color].append(m)'):]
s=s.replace("HERE/'context.json'","HERE/'context.slim.json'").replace("'68757F' if tag[:2] in ('02','03') else '73808A',m,32000","'68757F' if tag[:2] in ('02','03') else '73808A',m,48000")
p.write_text(s)
