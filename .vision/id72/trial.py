from render import *
rev=sys.argv[1]
im=Image.new('RGB',(1140,1200))
for i,k in enumerate('GGFEGC'):
 s,d=beholder(k);dc=meshes(rev,k,i<2)
 ang=[-s-.55*d+.24*Z,s-.86*d+.4*Z,-s-.5*d+.23*Z,-s-.5*d+.23*Z,-s-.38*d+.14*Z,s-.2*d+.23*Z][i]
 px=snap(dc,ang,570,400,12)
 im.paste(px,(570*(i%2),400*(i//2)));im.save(rev+'/set.png')
