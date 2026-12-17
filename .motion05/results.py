import csv,glob,collections
for f in sorted(glob.glob('out/*.csv')):
 d=list(csv.reader(open(f)))[1:]
 print(f,len(d))
 for j in range(22,28):
  h=[r for r in d if r[j]]
  if h:print(j,len(h),collections.Counter(sum([r[j].split(' | ')for r in h],[])).most_common(4),h[0][:5])
