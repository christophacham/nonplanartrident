from pathlib import Path
dst=Path('../../../outputs/R2 250/Four-wall truss arms')
s=Path('motion.html').read_text().replace('LICENSE_TEXT',Path('../node_modules/three/LICENSE').read_text()).replace('PAYLOAD',Path('geometry.txt').read_text()).replace('JS_TEXT',Path('app.js').read_text().replace('</script>','<\\/script>'))
(dst/'Bed travel.html').write_text(s)
