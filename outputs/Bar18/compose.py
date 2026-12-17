s=open('../Stock/pivot.py').read()
s=s.replace("P,D=geo(76,85,103,0)","P,D=geo(162.9964-np.sqrt(95**2-38.7985**2),85,194.302-np.sqrt(95**2-.1**2),0)").replace("ZB=10.","ZB=15.")
s=s[:s.index("BOTTOM=")]+open('base.in').read()+s[s.index("def ball():"):]
s=s.replace('10<=i<20 and 10<=n<20','"Z guide" in label and "Z guide" in s')
s=s.replace("if v>.05:", "if v>.05:")
s=s.replace("if __name__=='__main__':","if __name__=='__main__':")
open('pivot.py','w').write(s)
