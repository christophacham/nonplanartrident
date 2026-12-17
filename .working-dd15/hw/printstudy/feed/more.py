src=src.replace(" if '16 R2 spool' in name:continue",""" if 669<=i<=674: continue
 if '16 R2 spool' in name:
  add(m,'static',black if i in (675,676,686) else silver,5100);continue""")
src=src.replace("'40',","").replace("if i==0:continue","if i!=1:continue")
src=src.replace("os.chdir(dir);export('trident',gr)", """
def records(k):return pickle.load(open(dir/(k+'.pkl'),'rb'))
for i,n,c,b,m in records('pair'):
 add(m,'cooling',accent if c=='f00000' else main if 'duct' in n else black if 'GDSTIME' in n else silver,11000)
for i,n,c,b,m in records('skirt'):
 add(m,'static',main,22000)
for i,n,c,b,m in records('bay'):
 if i not in [0,1,2,3,5,6,8,9]:continue
 if i>=5:m.apply_translation([-.36,0,0])
 add(m,'static',black if i in (1,2,6,8) else '475363',2500)
os.chdir(dir);export('trident',gr)
""")
exec(src)
gr=defaultdict(list)
def local(m,c,g):
 m.apply_translation([195, -153.251,204.809])
 m.vertices=np.stack([m.vertices[:,0],m.vertices[:,2],-m.vertices[:,1]],axis=1)
 gr[g,c].append(mesh(m,9800))
for i,n,c,b,m in records('cpap'):
 local(m,'353d48' if i<4 else c,'shell' if i<4 else 'board')
for i,n,c,b,m in records('line'):
 if i in (4,5):local(m,c,'shell')
 if i in (2,3,10,11):add(m,'fixed',c,2000)
export('cpap',gr)
