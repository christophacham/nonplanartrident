from guide import *
from pypdf import PdfReader
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Voron Trident • Illustrated hotend guide</title>
<style>
:root{--ink:#112e38;--green:#087969;--light:#e2f1ed;--muted:#39535e}
*{box-sizing:border-box}body{margin:0;background:#edf3f2;color:var(--ink);font:16px/1.5 system-ui,sans-serif}main{max-width:1370px;margin:auto;padding:24px 3vw 52px}
h1{font-size:clamp(2rem,4vw,3.4rem);letter-spacing:-.045em;line-height:1.1;margin:20px 0 10px}
h2{line-height:1.1;letter-spacing:-.02em;margin:10px 0;font-size:1.34rem}p{margin:6px 0 14px;color:var(--muted)}a{color:var(--green);text-underline-offset:4px}
.meta,.kind,.mount{font-size:12px;font-weight:750;color:var(--green);letter-spacing:.065em;text-transform:uppercase}
.tip{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin:22px 0 16px;padding:20px 24px;background:#112e38;color:white;border-radius:14px;font-size:.91rem}.tip strong{display:block;color:#7de3d0;margin-bottom:5px}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,274px),1fr))}
article{background:white;padding:19px 20px 17px;border-radius:14px;display:flex;flex-direction:column}
.kind{display:flex;justify-content:space-between;align-items:center;font-size:.72rem;color:var(--muted)}
.kind i{font-style:normal;color:var(--green);background:var(--light);padding:4px 8px;border-radius:6px}
.mount{font-size:.75rem;letter-spacing:.03em}.check{color:#a64929}article p{font-size:.925rem}
article footer{display:flex;justify-content:space-between;margin-top:auto;border-top:1px solid var(--light);padding-top:14px;font-size:.84rem;font-weight:650}
figure{margin:10px 0 0}button{font:inherit;cursor:pointer;color:var(--ink);border:none;background:none}
figure button{display:block;width:100%;padding:0;position:relative;cursor:zoom-in}
figure button:after{content:'⤢';border-radius:5px;font-size:21px;position:absolute;bottom:4px;right:0;background:#edf3f2;color:var(--green);width:28px}
figure img{width:100%;height:192px;object-fit:contain;display:block}nav{display:flex;flex-wrap:wrap;gap:7px;margin:18px 0}
nav button{font-size:14px;border-radius:9px;padding:7px 15px;border:1px solid #b1cdca}nav button[aria-pressed=true],nav button:hover{background:var(--green);color:white;border-color:transparent}
[hidden]{display:none!important}dialog{width:min(780px,95vw);padding:22px;border:none;border-radius:16px;color:var(--ink)}dialog::backdrop{background:#112e38cb}dialog img{width:100%;height:min(61vh,540px);object-fit:contain}
dialog button{float:right;font-size:20px;background:var(--light);padding:6px 10px;border-radius:8px}dialog h2{padding-right:50px}
.more{font-size:.87rem;padding:15px 0}.more a{margin-right:18px;white-space:nowrap;line-height:2.2}
@media(max-width:760px){.tip{grid-template-columns:1fr;gap:12px}article{padding:21px}}
</style>
<main><div class="meta">Nonplanar &nbsp; / &nbsp; Trident &nbsp; / &nbsp; DownDraft 4010 &nbsp; • &nbsp; 13 Dec 2026</div>
<h1>Which hotend fits the Trident?</h1><p>11 hotends, one combined drive kit and two nozzles. Select any image for a larger view.</p>
<section class="tip"><div><strong>Keep the low fan</strong>Model Revo Voron with its HF nozzle. Try the separate Belt nozzle for extra clearance, then check the ducts against its new tip height.</div>
<div><strong>Prioritise high flow</strong>Compare Rapido X and Goliath V2 Air with the high fan. Start with the RAP X and GOLIATH mounts and check the exact versions.</div>
<div><strong>Estimate the real demand</strong>A 0.45 mm line × 0.20 mm layer at 300 mm/s needs about 27 mm³/s. At 500 mm/s that becomes 45 mm³/s. Verify sustained flow for your material.</div></section>
<nav aria-label="Filter the list"></nav><section class="grid">'''
for idx,(k,m,n,mt,blurb,tag,category) in enumerate(entries):
 f=Path('product_'+photo(k));fmt=Image.open(f).get_format_mimetype();a='data:'+fmt+';base64,'+b64encode(f.read_bytes()).decode()
 title,key=ref(k);t=' '.join(v for v,ok in [('All',True),('Established',category=='Established'),('Mid','MID' in mt),('Bondtech',k in ['cht','slice']),('Low',mt.startswith('LOW')),('High','HIGH' in mt),('Check',mt.startswith(('CHECK','CUSTOM'))),('Nozzles',category=='Nozzle'),('Mellow',m.startswith('Mellow')),('Phaetus',m.startswith('Phaetus'))] if ok)
 html+=f'''<article data-filter="{t}" data-src="{links[src(k)]}" data-brand="{escape(m)}"><div class="kind"><i>{idx+1:02}</i>{escape(m)}</div>
 <figure><button aria-label="Enlarge {escape(n)}"><img alt="{escape(m)} {escape(n)}" src="{a}"></button></figure>
 <h2>{escape(n)}</h2><div class="mount {'check' if 'Check' in t else ''}">{escape(mt)}</div><p>{escape(blurb)}</p>
 <footer><a href="{links[k]}">{'Model files' if k=='dhf' else 'Product page'}</a><a href="{links[key]}">{title}</a></footer></article>'''
html+='''</section><section class="more"><p>Low, mid and high refer to the heatsink fan position on the stock DownDraft front. Check all variants against the shortened custom cover. Images show different scales. Dragon HF uses the project CAD render. Other images come from the linked suppliers. Peak flow figures use different test conditions. Familiar families reflect kit support and community reports, without a verified sales ranking.</p>'''
html+=''.join(f'<a href="{links[b]}">{a}</a>' for a,b in nav)
html+='''</section></main><dialog id="zoom"><button aria-label="Close">×</button><h2></h2><img alt=""><p></p><a>Image source</a></dialog>
<script>
const cards=[...document.querySelectorAll('article')],nav=document.querySelector('nav'),zoom=document.querySelector('dialog');
for(const [key,title] of Object.entries({All:'All 14',Established:'Established families',Low:'Low fan',Mid:'Middle fan',High:'High fan',Check:'Check fit',Nozzles:'Nozzles',Phaetus:'Phaetus',Mellow:'Mellow',Bondtech:'Via Bondtech'})){
 const b=document.createElement('button');b.textContent=title;b.setAttribute('aria-pressed',key==='All');b.onclick=()=>{for(const t of nav.children)t.setAttribute('aria-pressed',t===b);for(const c of cards)c.hidden=!c.dataset.filter.split(' ').includes(key)};nav.append(b)
}
for(const card of cards){card.querySelector('button').onclick=()=>{let img=card.querySelector('img');zoom.querySelector('h2').textContent=img.alt;zoom.querySelector('img').src=img.src;zoom.querySelector('img').alt=img.alt;zoom.querySelector('p').textContent=card.querySelector('p').textContent;zoom.querySelector('a').href=card.dataset.src;zoom.showModal()}}
zoom.querySelector('button').onclick=()=>zoom.close();zoom.addEventListener('click',e=>{if(e.target===zoom&&e.offsetX<0)zoom.close()})
</script></html>'''
(out/'Voron-hotends.html').write_text(html)
pr=PdfReader(str(out/'Voron-hotends.pdf'));print([(len(page.images),len(page['/Annots'])) for page in pr.pages]);assert html.count('data:image/')==14
W,H=1260,570
import guide
p=Canvas('mini.pdf',pagesize=(W,H));guide.H=H;guide.W=W;guide.p=p;rect(0,0,W,H,back)
text(27,36,'NONPLANAR   /   VORON TRIDENT   /   DOWNDRAFT 4010',14,'B',teal)
text(W-27,36,'SIX OPTIONS TO COMPARE   /   DIFFERENT SCALES',12,'B',slate,True)
for j,(k,short,mt) in enumerate([('revo','Revo Voron','LOW FAN   /   LDO VERSION SHOWN'),('rapido','Rapido 2 Plus HF','MIDDLE FAN   /   CHECK GEN 2'),('rx','Rapido X','HIGH FAN   /   RAP X'),('flux','NF FluxHeat','CUSTOM FIT   /   P1 STYLE'),('goliath','Goliath V2','HIGH FAN   /   CHECK V2'),('cht','CHT BiMetal','NOZZLE ONLY   /   REPRAP M6')]):
 x=25+j%3*408;y=57+j//3*251;rect(x,y,394,237,white,11);p.drawImage(ImageReader('product_'+photo(k)),x+10,H-y-157,374,147,mask='auto',preserveAspectRatio=True)
 brand=next(v[1] for v in entries if v[0]==k)
 text(x+197-pm.stringWidth(brand+'  /  '+short,'B',19)/2,y+188,brand+'  /  '+short,19,'B')
 text(x+197-pm.stringWidth(mt,'M',14)/2,y+214,mt,14,'M',teal)
p.showPage();p.save()
