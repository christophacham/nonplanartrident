r=open('revvis.py').read().replace("exec(r)","exec(r.replace('(-.84,-.39,-.78)','(-.84,-.39,-.78)'))")
exec(r)
