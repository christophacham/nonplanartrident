from clean import *
s=Path('clean.py').read_text()
with zipfile.ZipFile(backup) as z:
 assert z.testzip()==None and len(z.namelist())>40
 for folder in names[:2]:
  (root/folder/'Source').rmdir();(root/folder).rmdir()
 assert all((root/n).read_bytes()==z.read(n) for n in edited if n!='Read me.md')
exec("if True:\n"+s[s.index(" shutil.copy2('20 R2 magnetic lift.step'"):])
