from pathlib import Path
import os,base64,subprocess,html,shutil
img=Path('img');ref=Path(os.environ['TR'])/'Views'
def plate(f,h,out,marks,notes=(),w=540,off=230,ph=None,top=0):
 if ph is None:ph=h
 path=(ref if f[0].isupper() else Path('Views'))/(f+'.png')
 s=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2000" height="{ph*2}" viewBox="0 0 1000 {ph}"><rect width="1000" height="{ph}" fill="#f1f5f8"/><g font-family="Noto Sans"><image x="{off}" y="{top}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{base64.b64encode(path.read_bytes()).decode()}"/>']
 for side,y,x,ty,code,word in marks:
    ex=off+x;ey=ty+top
    start=205 if side=='l' else 795
    corner=221 if side=='l' else 779
    xx=24 if side=='l' else 809
    s.append(f'<path d="M{start},{y} H{corner} L{ex},{ey}" fill="none" stroke="#ffffff" stroke-width="3.6"/><path d="M{start},{y} H{corner} L{ex},{ey}" fill="none" stroke="#446982" stroke-width="1.6"/><circle cx="{ex}" cy="{ey}" r="4" fill="#17374e" stroke="#fff" stroke-width="1.4"/><rect x="{xx}" y="{y-13}" width="32" height="26" rx="4" fill="#20445e"/><text text-anchor="middle" x="{xx+16}" y="{y+5}" fill="white" font-size="14" font-weight="bold">{code}</text><text x="{xx+40}" y="{y+5}" fill="#16364b" font-size="15" font-weight="bold">{html.escape(word)}</text>')
 for x,y,t in notes:s.append(f'<text x="{x}" y="{y}" fill="#46637a" font-size="14">{html.escape(t)}</text>')
 s.append('</g></svg>');Path(out+'.svg').write_text(''.join(s))
 subprocess.run(['rsvg-convert',out+'.svg','-o',str(img/(out+'.png'))],check=True)
plate('Lift',416,'bed',[
('l',40,266,76,'Z3','Rear fork'),('l',108,230,143,'W1','Accessory bar'),('l',171,241,219,'Y2','120° bracket'),('l',247,204,290,'D','Roll carrier'),('l',319,167,305,'E','Rod end'),('l',378,113,341,'Z2','Front right fork'),
('r',52,295,85,'W4','Rear tie'),('r',119,298,150,'W3','Cable stay'),('r',171,263,214,'R1','100 mm rail'),('r',234,268,223,'R3','Rail stop'),('r',298,315,316,'Y1','2020 arm'),('r',370,403,371,'Z1','Front left fork')],[(24,437,'Underside view. The printer’s front left appears on the right. The original plate and heater remain in place.')],ph=456)
plate('angleexp',312,'angle',[
('l',73,62,70,'Y3','M5 × 12 button'),('l',144,95,115,'Y4','M5 washer'),('l',230,129,220,'Y5','M5 slot nut'),('r',73,485,71,'Y3','M5 × 12 button'),('r',144,446,114,'Y4','M5 washer'),('r',230,414,220,'Y5','M5 slot nut'),('r',297,345,208,'Y2','120° bracket')],[(24,325,'One of three identical brackets. The two nuts slide into the side slots of adjacent arms.')],ph=345)
plate('Junction',411,'centre',[
('l',89,248,70,'Y1','Rear arm'),('l',178,220,183,'Y2','Rear bracket'),('l',268,139,301,'Y1','Front left arm'),('r',96,312,97,'Y3','Side screw'),('r',173,380,212,'Y2','Rear bracket'),('r',275,418,272,'Y1','Front right arm'),('r',348,316,269,'Y2','Front bracket')],[(24,438,'Leave the triangular opening at the centre. The drawing shows the ends of the profiles cut away for clarity.')],ph=455)
plate('railexp',372,'rail',[
('l',24,135,20,'P2','M3 × 32 screw'),('l',83,136,92,'P1','24 mm standoff'),('l',134,139,141,'R5','Bed slot nut'),('l',224,90,241,'R3','Outer stop'),('l',282,89,271,'R4','M3 × 8 button'),('l',322,130,273,'R2','Rail screw'),('l',373,216,337,'R2','Carrier screw'),
('r',150,418,164,'Y1','150 mm arm'),('r',199,327,199,'R5','Rail slot nut'),('r',244,370,236,'R3','Inner stop'),('r',292,328,248,'R1','MGN12 rail'),('r',330,284,263,'R1','Short block'),('r',381,273,318,'D','Roll carrier')],[(24,416,'Front arm shown from the side. Use four socket screws on the rail, four on the carrier and one button screw at each end.')],ph=438,top=9)
plate('wire',303,'cable',[
('l',41,85,64,'P1','Rear standoff'),('l',104,106,104,'W1','Accessory bar'),('l',175,104,175,'Y3','M5 × 12 button'),('l',258,142,241,'W3','Cable stay'),('r',38,268,64,'W2','M5 × 18 button'),('r',139,437,122,'Y1','Rear arm'),('r',229,195,171,'Y3','M5 × 12 button')],[(24,329,'Rear arm seen from the cable side. Both top screws and both side screws use Y5 slot nuts inside the profile.')],ph=348,top=4)
plate('rearfork',301,'fork',[
('l',49,115,58,'Z4','Guide screws'),('l',242,146,222,'P3','Insert seats'),('r',67,319,165,'Z3','Rear fork'),('r',171,466,210,'G','Cross-pin hole'),('r',271,272,206,'W4','Tie passage')],[(24,328,'Fit four inserts around the T8 flange. The cable tie passes through the diagonal slot below the fork.')],ph=348,top=8)
shutil.copy('/tmp/codex-clipboard-c59e0f9d-cf79-42b1-b522-49453df45cf0.png',img/'joint.png')
