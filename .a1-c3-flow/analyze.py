"""Read a finished case (reconstructed latest time) and write metrics + maps.
usage: analyze.py CASE [CASE...]
Front = -Y (extruder cover side), +X = right seen from the front.
"""
import sys, json, re
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator as RGI
here = Path(__file__).resolve().parent

def latest(path):
    ts = [p for p in path.iterdir() if p.is_dir() and re.fullmatch(r'\d+(\.\d+)?', p.name) and p.name != '0']
    return max(ts, key=lambda p: float(p.name))

def readfield(f, ncomp):
    b = f.read_bytes()
    i = b.index(b'internalField')
    j = b.index(b'\n', i)
    head = b[i:j]
    if b'uniform' in head and b'nonuniform' not in head:
        raise ValueError('uniform field')
    k = b.index(b'(', j)
    n = int(b[j:k].split()[-1])
    a = np.frombuffer(b[k + 1:k + 1 + n * 8 * ncomp], '<f8')
    return a.reshape(n, ncomp) if ncomp > 1 else a

def case_metrics(name):
    path = here / 'run' / name
    d = np.load(path / 'mesh.npz'); x, y, z, fl = d['x'], d['y'], d['z'], d['fluid']
    meta = json.loads((path / 'meta.json').read_text())
    t = latest(path)
    avg = (t / 'UMean').exists()
    U = readfield(t / ('UMean' if avg else 'U'), 3); p = readfield(t / ('pMean' if avg else 'p'), 1) * 1.2
    # probe history: ring 2-4 mm (radii 2.5, 3.5) and 4-8 mm (5, 7), 16 angles each, every 2 iterations
    pr = sorted((path / 'postProcessing/ringProbes').glob('*/U'))
    hist = None
    if pr:
        rows = []
        for f in pr:
            for line in f.read_text().splitlines():
                if line.startswith('#') or not line.strip(): continue
                v = np.array(line.replace('(', ' ').replace(')', ' ').split(), float)
                rows.append(v)
        A = np.array(rows); it = A[:, 0]; V = A[:, 1:].reshape(len(A), -1, 3); S = np.linalg.norm(V, axis=2)
        hist = dict(it=it, r24=S[:, :32].mean(1), r48=S[:, 32:].mean(1), S=S)
    Ug = np.zeros(fl.shape + (3,)); Ug[fl] = U
    pg = np.zeros(fl.shape); pg[fl] = p
    mid = lambda a: .5 * (a[1:] + a[:-1])
    xc, yc, zc = mid(x), mid(y), mid(z)
    gap = meta['gap_mm']
    h = 0.55 - gap  # height above print surface -> z relative to tip
    ui = RGI((xc, yc, zc), Ug, bounds_error=False, fill_value=0)
    # ring 2-4 mm, 8 sectors, equal-area samples
    rr = np.sqrt(np.linspace(4, 16, 24)); th = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    R, T = np.meshgrid(rr, th, indexing='ij')
    pts = np.c_[(R * np.cos(T)).ravel(), (R * np.sin(T)).ravel(), np.full(R.size, h)]
    sp = np.linalg.norm(ui(pts), axis=1).reshape(R.shape)
    # sector names: angle measured from +X, CCW seen from above. front = -Y
    names = ['right', 'rear-right', 'rear', 'rear-left', 'left', 'front-left', 'front', 'front-right']
    sec = ((T + np.pi / 8) // (np.pi / 4)).astype(int) % 8
    sectors = {names[i]: float(sp[sec == i].mean()) for i in range(8)}
    # wider ring 4-8 mm
    rr2 = np.sqrt(np.linspace(16, 64, 24)); R2, T2 = np.meshgrid(rr2, th, indexing='ij')
    pts2 = np.c_[(R2 * np.cos(T2)).ravel(), (R2 * np.sin(T2)).ravel(), np.full(R2.size, h)]
    sp2 = np.linalg.norm(ui(pts2), axis=1)
    # bed pressure: first fluid cell row above the bed
    k0 = 0
    pb = pg[:, :, k0].copy(); X, Y = np.meshgrid(xc, yc, indexing='ij'); rad = np.hypot(X, Y)
    pb[(rad > 22) | ~fl[:, :, k0]] = -1e9
    ipk = np.unravel_index(pb.argmax(), pb.shape)
    # spill through the front-left mouth overhang: outward flux through two planes just outside
    # the C3 skin at the corner (X=-26, Y in [-38,-26]; Y=-34, X in [-30,-17]), Z from 30 to the mouth plane
    dx, dy, dz = np.diff(x), np.diff(y), np.diff(z)
    zsel = (zc > 30) & (zc < 35.56)
    i = np.searchsorted(x, -26.0); ysel = (yc > -38) & (yc < -26)
    ux = .5 * (Ug[i - 1, :, :, 0] + Ug[i, :, :, 0]) * (fl[i - 1] & fl[i])
    sx = -(ux[np.ix_(ysel, zsel)] * np.outer(dy[ysel], dz[zsel])).sum()
    j = np.searchsorted(y, -34.0); xsel = (xc > -30) & (xc < -17)
    uy = .5 * (Ug[:, j - 1, :, 1] + Ug[:, j, :, 1]) * (fl[:, j - 1] & fl[:, j])
    sy = -(uy[np.ix_(xsel, zsel)] * np.outer(dx[xsel], dz[zsel])).sum()
    spill_Lmin = (sx + sy) * 1e-6 * 60000
    # fan operating point from the solver log
    log = (path / 'flow.log').read_text(errors='ignore')
    q = re.findall(r'sum\(inlet\) of phi = (\S+)', log); pin = re.findall(r'areaAverage\(inlet\) of p = (\S+)', log)
    qa = re.findall(r'sum\(ambient\) of phi = (\S+)', log)
    qL = [-float(v) * 60000 for v in q]
    res = dict(case=name, variant=meta['variant'], duty=meta['fan']['duty'], res=meta['res'], cells=meta['cells'], iteration=t.name,
               inlet_Lmin=qL[-1] if qL else None, inlet_change_last100_pct=(100 * (qL[-1] - qL[-11]) / qL[-1]) if len(qL) > 11 else None,
               inlet_static_Pa=float(pin[-1]) * 1.2 if pin else None,
               imbalance_pct=(100 * (float(qa[-1]) + float(q[-1])) / -float(q[-1])) if qa and q else None,
               averaged=bool(avg),
               corner_spill_Lmin=float(spill_Lmin),
               ring2_4_mean=float(sp.mean()), ring4_8_mean=float(sp2.mean()), sectors=sectors,
               bed_peak_Pa=float(pb[ipk]), bed_peak_xy=[float(xc[ipk[0]]), float(yc[ipk[1]])],
               max_speed_below_2mm=float(np.linalg.norm(Ug[:, :, zc < 2 - gap], axis=-1).max()))
    if hist is not None:
        ts = int(re.search(r'timeStart (\d+);', (path / 'system/controlDict').read_text()).group(1))
        w = hist['it'] > ts
        r = hist['r24'][w]
        res.update(probe_iterations=[float(hist['it'][w].min()), float(hist['it'][w].max())], probe_ring2_4_mean=float(r.mean()), probe_ring2_4_std=float(r.std()),
                   probe_ring2_4_min=float(r.min()), probe_ring2_4_max=float(r.max()), probe_ring4_8_mean=float(hist['r48'][w].mean()))
        # sectors from probe speeds: 16 angles k*22.5 deg from +X; sector i centred on k=2i, edges shared (half weight)
        Sw = hist['S'][w][:, :32].reshape(-1, 2, 16).mean(axis=(0, 1))
        res['probe_sectors'] = {names[i]: float((Sw[(2 * i) % 16] + .5 * Sw[(2 * i - 1) % 16] + .5 * Sw[(2 * i + 1) % 16]) / 2) for i in range(8)}
        np.savez_compressed(path / 'probes.npz', **hist)
    np.savez_compressed(path / 'post.npz', Ug=Ug.astype(np.float32), pg=pg.astype(np.float32), x=x, y=y, z=z, fluid=fl)
    return res

if __name__ == '__main__':
    out = []
    for c in sys.argv[1:]:
        r = case_metrics(c); out.append(r); print(json.dumps(r), flush=True)
        (here / 'run' / c / 'metrics.json').write_text(json.dumps(r, indent=1))
