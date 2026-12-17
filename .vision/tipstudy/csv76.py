from wirecheck76 import *
p,r=profile()
for file in ['67 R2 from-to.csv','68 R2 channels.csv']:
 old=(Path.home()/'Downloads'/file).read_bytes()
 assert b'NC76,' not in old
 target=out/file
 target.write_bytes(old.rstrip(b'\r\n')+b'\r\n')
 with target.open('a',newline='')as f:
  z=csv.writer(f)
  if file.startswith('67'):
   z.writerow(['NC76','EZON76','LEAD','USB76','HOST',1.6,'#0AB6BB'])
  else:
   for j,(a,h) in enumerate(zip(p,r)):
    z.writerow(['Toolhead local','NC76','Free',1.6,'#0AB6BB',j,*np.round(a,5),round(h,5),0,0])
 print(file,len(old.splitlines()),len(target.read_bytes().splitlines()))
