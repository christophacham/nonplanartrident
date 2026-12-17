from pathlib import Path
p=Path('../Dual/twin.py').read_text()
q=Path('../Dual/Flow/flow.py').read_text()
p=p.replace('inner lip radius 6','inner lip radius 8, then 14.5 mm of straight channel').replace('lineTo(33.9,287.2)','lineTo(19.5,287.2)').replace('.threePointArc((29.6573593,285.4426407),(27.9,281.2)).lineTo(27.9,190)', '.threePointArc((13.84314575,284.85685425),(11.5,279.2)).lineTo(11.5,254).lineTo(27.9,213).lineTo(27.9,190)')
p=p.replace('(281.2,1.,1.4,4.6),(288,1.,1.4,0)','(279.2,1.,1.4,4.6),(287.2,1.,1.4,0)').replace('(20.9,0),(27.9,1)','(4.5,0),(11.5,1)')
q=q.replace('V30','V31').replace('270.2+12*pi,last','270.2+12*pi,last').replace('245,256,264','245,254,264')
q=q.replace('[191.8,245,262,270.2,283,296,308,318,last],[191.8,245,265,272,278,283.8,286.8,289,281.2+3*pi+.1]','[191.8,213,245,254,264,270.2,283,296,308,318,last],[191.8,213,245,254,264,270.2,277.2,284.3,291.1,300.,279.2+4*pi+14.5]')
q=q.replace('(t-281.2)/6','(t-279.2)/8').replace('33.9-6*np.cos(a1)+np.maximum(t-281.2-3*pi,0)','19.5-8*np.cos(a1)+np.maximum(t-279.2-4*pi,0)+16.4*np.clip((254-t)/41,0,1)').replace('np.minimum(t,281.2)+6*np.sin(a1)','np.minimum(t,279.2)+8*np.sin(a1)').replace('x-20.9','x-4.5')
q=q.replace('-(6*np.clip','-(6*np.clip').replace('6*np.clip((213-s)/18,0,1))','6*np.clip((213-s)/18,0,1))+u*16.4*(np.clip((254-z)/41,0,1)-np.clip((254-t)/41,0,1))')
q=q.replace('   _,f,th,b=st.T','   _,f,th,b=st.T')
# new vane positions, correction fades out before the slots
offset=[0,0.65,1.65,2.15,2.3,2.17,1.86,1.41,.86,.35,.07,.17,0]
p=p.replace('N=12','N=12\noffset='+str(offset)).replace('*(1.-f))','*(1.-f))+offset[k]*(1-f)')
q=q.replace('def points(j,m):',"""offset=ast.literal_eval(re.search('^offset=(.*)',src,re.M)[1])
def points(j,m):""").replace('*(1.-f))','*(1.-f))+offset[k]*(1-f)')
Path('twin.py').write_text(p)
Path('Flow/flow.py').write_text(q)
