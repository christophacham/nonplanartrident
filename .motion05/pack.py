from geom import *
import collections
d=json.load(open(H/'star120.json'));g=json.load(open(H/'sim120/static.json'));all= g+json.load(open('installed.json'))
for r in all:
 r[4]=classify(r)
 if r[4]=='belt':continue
 if r[4]=='drives' and r[5] in (926,957,991):r[3]='abc1d0'
 if r[4] in ('beam','head') and 'xy_' in r[0]:r[3]='cc4226'
 if r[4] not in ['head','beam','stop','fixedkit'] and len(r[2])>6000 and max(np.ptp(de(r[1],'f'),axis=0))<19:continue
 d.append(r)
print(collections.Counter(r[4] for r in d))
P('data.b64').write_bytes(base64.b64encode(gzip.compress(json.dumps(d,separators=(',',':')).encode(),compresslevel=3)))
