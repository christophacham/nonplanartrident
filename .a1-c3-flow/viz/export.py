"""Export the A1 mini C3 study for the 3D viewer (viz/site).

geometry.bin : decimated toolhead parts, tip-centred mm, Z up
paths_<case>.bin : streamlines traced from the 5015 mouth through the iteration-averaged field
slice_<case>_<cut>.png : speed maps on three cuts (print plane, X=0, Y=0)
data.json : index of parts, cases, metrics
"""
import json, sys
from pathlib import Path
import numpy as np, trimesh as tm
from scipy.interpolate import RegularGridInterpolator as RGI
from scipy.stats.qmc import Halton
import matplotlib
matplotlib.use('Agg')
from matplotlib import cm
from PIL import Image

here = Path(__file__).resolve().parent; root = here.parent
site = here / 'site'; site.mkdir(exist_ok=True)
G = root / 'geometry/cones/A1 mini - Clearance cones parts - '
TIP = np.array([30.624, 99.799, 263.2])
ZCUT = 62.0  # show the toolhead up to this height above the tip

parts = [  # name, file, group, target faces
    ('C3 v3', 'C3 sock - Purple C3 v3', 'shroud', 60000),
    ('5015 blower', 'C3 sock - 5015 housing', 'fan', 6000),
    ('Impeller', 'C3 sock - Impeller', 'fan', 6000),
    ('Silicone sock', 'Stock - Silicone_Sock', 'sock', 6000),
    ('Nozzle', 'Stock - Nozzle', 'hot', 4000),
    ('Heater', 'Stock - Heater', 'hot', 200),
    ('Nozzle holder', 'Stock - Nozzleholder', 'hot', 6000),
    ('Hotend holder', 'Stock - Hotendholder', 'hot', 4000),
    ('Heatsink', 'Stock - Heatsink', 'hot', 3000),
    ('Rubber piece', 'Stock - Rubber_Piece', 'hot', 700),
    ('Clip', 'Stock - Clip', 'hot', 1500),
    ('Toolhead block', 'Stock - Toolhead Block', 'body', 12000),
    ('Hotend fan housing', 'Stock - Hotend Fan Housing', 'body', 1200),
    ('Extruder module', 'Stock - Extruder Module', 'body', 3000),
    ('Extruder front cover', 'Stock - Extruder Front Cover', 'body', 8000),
]
Q = 64.0
blob = bytearray(); index = []
for name, f, group, target in parts:
    m = tm.load(str(G) + f + '.stl'); m.apply_translation(-TIP - ([120, 0, 0] if f.startswith('Stock') else 0))
    if m.bounds[1][2] > ZCUT:
        m = m.slice_plane([0, 0, ZCUT], [0, 0, -1], cap=True)
    if len(m.faces) > target:
        m = m.simplify_quadric_decimation(face_count=target)
    v = np.round(m.vertices * Q).astype('<i2'); fcs = m.faces.astype('<u4')
    while len(blob) % 4: blob += b'\0'
    off = len(blob); blob += v.tobytes()
    while len(blob) % 4: blob += b'\0'
    foff = len(blob); blob += fcs.tobytes()
    index.append(dict(name=name, group=group, v=[off, len(v)], f=[foff, len(fcs)]))
    print(name, len(v), len(fcs), flush=True)
(site / 'geometry.bin').write_bytes(bytes(blob))

cases = [('bare_80', 'c3_bare_80_fine', 'Bare C3', 80, 'fine'), ('sock_80', 'c3_sock_80_fine', 'C3 with stock sock', 80, 'fine'),
         ('bare_100', 'c3_bare_100_base', 'Bare C3', 100, 'base'), ('sock_100', 'c3_sock_100_base', 'C3 with stock sock', 100, 'base')]
mid = lambda a: .5 * (a[1:] + a[:-1])
out = []
for key, c, label, duty, res in cases:
    run = root / 'run' / c
    d = np.load(run / 'post.npz'); x, y, z, U, fl = d['x'], d['y'], d['z'], d['Ug'].astype(float), d['fluid']
    met = json.loads((run / 'metrics.json').read_text())
    xc, yc, zc = mid(x), mid(y), mid(z)
    vel = RGI((xc, yc, zc), U, bounds_error=False, fill_value=0)
    def fluid(p):
        i = [np.searchsorted(e, q, side='right') - 1 for e, q in zip((x, y, z), p.T)]
        ok = np.logical_and.reduce([(a >= 0) & (a < n) for a, n in zip(i, fl.shape)])
        r = np.zeros(len(p), bool); ii = [np.clip(a, 0, n - 1) for a, n in zip(i, fl.shape)]
        r[ok] = fl[ii[0][ok], ii[1][ok], ii[2][ok]]; return r
    u, w = Halton(2, seed=11).random(900).T
    p = np.c_[-23.3 + 17.4 * u, -30.7 + 12.6 * w, np.full_like(u, 35.0)]
    ds = 0.12; nstep = 2600
    pts = np.full((len(p), nstep // 3 + 1, 4), np.nan)  # x y z t(ms)
    t = np.zeros(len(p)); act = np.arange(len(p))
    for i in range(nstep):
        v = vel(p); s = np.linalg.norm(v, axis=1)
        live = (s > 0.15) & fluid(p) & (p[:, 2] > -0.2)
        p, t, act, v, s = p[live], t[live], act[live], v[live], s[live]
        if not len(p): break
        if i % 3 == 0: pts[act, i // 3] = np.c_[p, t]
        pm = p + .5 * ds * v / s[:, None]
        vm = vel(pm); sm = np.linalg.norm(vm, axis=1)
        okm = sm > 0.15
        p, t, act = p[okm], t[okm], act[okm]; vm, sm = vm[okm], sm[okm]
        p = p + ds * vm / sm[:, None]; t = t + ds / sm
    keep = []; src = []
    for line in pts:
        L = line[np.isfinite(line[:, 0])]
        L = L[L[:, 3] < 600]
        if len(L) < 20: continue
        below = np.flatnonzero(L[:, 2] < 12.5)
        if not len(below): continue  # never left the shroud
        e = L[below[0]]
        sid = 0 if abs(e[1]) > abs(e[0]) and e[1] < 0 else (1 if e[0] < 0 else 2)  # front, left, right
        keep.append(L); src.append(sid)
    bin_ = bytearray()
    for L, sid in zip(keep, src):
        q = np.round(L[:, :3] * Q).astype('<i2'); tt = np.round(L[:, 3] * 100).astype('<u2')  # 0.01 ms
        bin_ += np.array([sid, len(L)], '<u2').tobytes() + q.tobytes()
        if len(q) % 2: bin_ += b'\0\0'
        bin_ += tt.tobytes()
        if len(tt) % 2: bin_ += b'\0\0'
    (site / f'paths_{key}.bin').write_bytes(bytes(bin_))
    # slices: speed of the averaged velocity, solid = transparent
    S = np.linalg.norm(U, axis=-1)
    cmap = matplotlib.colormaps['viridis']
    def img(arr, mask, vmax, fn):
        rgba = (cmap(np.clip(arr / vmax, 0, 1)) * 255).astype(np.uint8); rgba[..., 3] = np.where(mask, 235, 0)
        Image.fromarray(rgba[::-1]).save(site / fn, optimize=True)
    # resample on uniform grids so textures map linearly
    def plane(axis, val, ext_a, ext_b, res=0.1):
        a = np.arange(ext_a[0], ext_a[1], res) + res / 2; b = np.arange(ext_b[0], ext_b[1], res) + res / 2
        A, B = np.meshgrid(a, b, indexing='xy')
        P = [None] * 3; others = [k for k in range(3) if k != axis]
        P[axis] = np.full(A.size, val); P[others[0]] = A.ravel(); P[others[1]] = B.ravel()
        P = np.c_[P[0], P[1], P[2]]
        return np.linalg.norm(vel(P), axis=1).reshape(A.shape), fluid(P).reshape(A.shape)
    sl = {}
    s0, m0 = plane(2, 0.35, (-16, 16), (-16, 16)); img(s0, m0, 8, f'slice_{key}_print.png'); sl['print'] = dict(axis=2, val=0.35, a=[-16, 16], b=[-16, 16])
    s1, m1 = plane(0, 0.0, (-40, 32), (-0.2, 38)); img(s1, m1, 12, f'slice_{key}_x0.png'); sl['x0'] = dict(axis=0, val=0, a=[-40, 32], b=[-0.2, 38])
    s2, m2 = plane(1, 0.0, (-36, 36), (-0.2, 38)); img(s2, m2, 12, f'slice_{key}_y0.png'); sl['y0'] = dict(axis=1, val=0, a=[-36, 36], b=[-0.2, 38])
    n_src = np.bincount(src, minlength=3).tolist()
    out.append(dict(key=key, label=label, duty=duty, mesh=res, paths=len(keep), bySource=n_src, slices=sl,
                    flow=met['inlet_Lmin'], pressure=met['inlet_static_Pa'], ring=met['probe_ring2_4_mean'],
                    ringMin=met['probe_ring2_4_min'], ringMax=met['probe_ring2_4_max'], ring48=met['probe_ring4_8_mean'],
                    sectors=met['probe_sectors'], bedPeak=met['bed_peak_Pa'], bedPeakXY=met['bed_peak_xy']))
    print(key, 'paths', len(keep), n_src, flush=True)
(site / 'data.json').write_text(json.dumps(dict(parts=index, quant=Q, cases=out), indent=0))
