from pathlib import Path
s=Path('gen9.py').read_text()
s=s.replace("wall=gridmask('out'+key,True)","wall=gridmask('skin'+key,True)")
s=s.replace('fluid &= ~wall & ~oldlip','fluid &= ~wall')
s=s.replace('lip=wall[:,:,k0-1]|oldlip[:,:,k0-1]','lip=wall[:,:,k0-1]')
s=s.replace('flow=gridmask(key,True)|gridmask(\'upper9\',False)','''flow=gridmask(key,True)|gridmask('upper9',False)
# Mesh below the selection plane comes from actual solids. Only add the upper airway.
flow[:,:,:k0]=False
lip|=flow[:,:,k0]''')
s=s.replace('res=.165','res=.13')
# The through bolt axis is occupied by the screw shank
s=s.replace('fluid &= ~wall','fluid &= ~wall & ~((abs(abs(X)-16.135)**2+(Z-19.445)**2<1.74**2)&(Y>-19)&(Y<15))')
Path('real.py').write_text(s)
