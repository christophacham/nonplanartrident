s=open('../Pivot/pivot.py').read()
s=s.replace('geo(110,80,122,52)','geo(94,85,103,0)').replace('BED=48.', 'BED=64.').replace('ZB=-18.', 'ZB=10.').replace('ENDS=[(-26.,54.),(-26.,54.),(-42.5,52.5)]','ENDS=[(-44.,56.),(-44.,56.),(-26.,54.)]').replace('capXY=12*unit','capXY=13*unit').replace('n=4 if i!=2 else 5','n=5 if i!=2 else 4')
s=s[:s.index('def stud():')]+s[s.index('def pin('):s.index('def studparts():')]+open('mods.txt').read()+s[s.index("if __name__=='__main__':"):]
s=s.replace('7<=i<17 and 7<=n<17','10<=i<20 and 10<=n<20').replace('if v>0.001','if v>.05')
open('pivot.py','w').write(s)
