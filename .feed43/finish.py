from pathlib import Path
import os,zipfile,re
base=Path(os.environ['R2']);folder=base/'Bambu feed';read=base/'Read me.md';txt=read.read_text()
entry="""## Bambu spool and clipped PTFE feed · V32

[Installed feed and print pair](Bambu%20feed/Read%20me.md) · [Saved V32](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/b61abb5644124f9acc877b36/e/e1fc7d536dc0dd2fdafa8b66) · [Explore the fitted loop](Bambu%20feed/Travel.html)

In **00**, use named view **43 - PTFE and CPAP clips**. Part Studio 43 adds the Bambu 1 kg spool reference, filament, 910 mm PTFE route and two sliding clips on the CPAP hose. Check the real tube and lid before trimming.

"""
if '## Bambu spool and clipped PTFE feed' not in txt:
 k=txt.index('## ');read.write_text(txt[:k]+entry+txt[k:])
file=base/'V32 - Bambu feed and PTFE clips.zip'
with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for f in sorted(folder.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(base))
with zipfile.ZipFile(file)as z:
 print(len(z.namelist()),'check',z.testzip(),'MB',file.stat().st_size/1e6)
for item in re.findall(r'\]\(([^)]*)\)',(folder/'Read me.md').read_text()):
 if not item.startswith('http'):assert (folder/item.replace('%20',' ')).exists(),item
