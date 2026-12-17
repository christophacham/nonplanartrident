from pathlib import Path
s=Path('wrap.py').read_text().replace('np.where(x>=148,0,np.where(x>128,(148-x)**2/40.,138-x))','np.where(x>=152,0,np.where(x>136,(152-x)**2/32.,144-x))').replace(' depth += 5.*np.exp(-((x-120.)/15.)**2)',' depth *= 1.01 - .08*np.clip((115-x)/38,0,1)**2')
s=s.replace('z*0.996-.004*553','np.clip(z,-586,-520)*0.996-.004*553').replace('[[', '[[').replace('x-.25,Y','x-.25,Y')
s=s.replace('2.35)','1.72)').replace('fine.npz','refine.npz').replace('height=np.minimum(1,(-520-z)/50.5)','height=np.clip((-520-z)/51,0,1)').replace('1-0.09*np.maximum(0,1-( -z-566)/9)**2','1-0.098*np.maximum(0,1-( -z-566)/10)**2').replace('liner.stl','closed.stl').replace('grille.stl','sweep.stl')
s=s.replace("b=tr.Trimesh(bend(b.vertices),b.faces,process=False)","b=tr.Trimesh(bend(b.vertices),b.faces,process=False)")
s=s.replace('if __name__==\'__main__\':wing();centre()',"""if __name__=='__main__':wing()""")
Path('v2.py').write_text(s)
t=Path('studio.py').read_text().replace("place('grille'","place('sweep'").replace("place('liner'","place('closed'")
t=t.replace("def sweep(name):", """def joint(name):
 render(name+'joint',(-.94,-1,.17),(-1.77,.165,.47),1.85,(sz,int(sz*.665)))
def zoomR(name):
 render(name+'zoomR',(.42,-1,.15),(1.53,-.15,.50),1.36,(sz,int(sz*.87)))
def sweep(name):""")
t=t.replace('(-.265,-1,.29),(-.17,.24,.60),4.78','(-.245,-1,.269),(-.14,.23,.60),4.95').replace('(-.42,-1,.15),(-1.53,-.15,.50),1.36','(-.42,-1,.15),(-1.57,-.15,.50),1.43').replace("(.42,-1,.15),(1.53,-.15,.50),1.36","(.42,-1,.15),(1.57,-.15,.50),1.43")
t=t.replace('(0,-.12,.53),4.35','(0,-.12,.563),4.52').replace("(-.9,-1,.32),(-.33,.15,.6),4.85","(-.73,-1,.32),(-.38,.22,.55),4.91").replace("(i,-.09,.11),(i*1.93,.68,.51),1.72","(i,-.011,.09),(i*1.93,.62,.508),1.49")
Path('showcase.py').write_text(t)
