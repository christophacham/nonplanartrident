exec(open('../.daylight/pick.py').read().split('def prep')[0])
ray.D['kit']=mesh([(v,f,col)for nm,v,f,col in read('id72/r7/C')[:7]+camgroup[36:]])
ray.D['lights']=mesh([(v,f,'fa5945' if n.startswith("L") else '344854')for n,(v,f) in old.items()])
ray.scene=ray.static|{'lights':tri(*ray.D['lights']),'kit':tri(*ray.D['kit'])}
p,a,b,fl=cfg['C'];ray.render((*axes(p,a,b),np.degrees(2*np.arctan(2.8/fl))),960,540).save(w/'oldshot.png')
