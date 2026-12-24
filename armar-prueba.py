# Arma prueba/ (la app real para que un compañero la use una semana) a partir de index.html y sw.js.
# Correr de nuevo cada vez que se mejore la app: python3 armar-prueba.py
import json,re,pathlib
R=pathlib.Path(__file__).parent;P=R/'prueba'
PORTON=(R/'prueba-porton.html').read_text()
s=(R/'index.html').read_text()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
# 1) portón: código de prueba con vencimiento, en vez del código privado de Mauricio
s=re.sub(r"<script>\{let ok=false;try\{ok=localStorage\.getItem\('ran-llave'\).*?</script>",
 "<script>{let ok=false;try{const a=JSON.parse(localStorage.getItem('prueba-acceso')||'{}');ok=!!(a.id&&a.nom&&a.fin>Date.now())}catch(e){}if(!ok)document.documentElement.classList.add('cerrado')}</script>",s,count=1,flags=re.S)
i=s.index('<form id="llave">');j=s.index('</script>',s.index("document.getElementById('llave')"))+9
s=s[:i]+PORTON+s[j:]
# 2) datos propios en el celular, sin tocar los de Mauricio
rep("const KEY='portfolio-mauri-v2';","const KEY='portfolio-prueba-v1';")
s=re.sub(r"try\{const o=JSON\.parse\(localStorage\.getItem\('portfolio-mauri-v1'\)\).*?catch\(e\)\{\}\n","",s,count=1)
rep("const RN={24:'Luju',25:'Mavi',26:'Misa'},rn=r=>RN[r]||'Ruta '+r;","// sus rutas por número, de menor a mayor: Luju (lunes y jueves), Mavi (martes y viernes), Misa (miércoles y sábado)\nconst NR=['Luju','Mavi','Misa'],rn=r=>{const k=Object.keys(S.port||{}).filter(x=>/^\\d+$/.test(x)).sort((a,b)=>a-b),i=k.indexOf(String(r));return i>=0&&i<3?NR[i]:'Ruta '+r};")
rep("const SEED={};","const SEED={};const NOM=(()=>{try{return JSON.parse(localStorage.getItem('prueba-acceso')).nom||''}catch(e){return ''}})()||'Preventista';")
# el avance oficial de Mauricio no va en la app del compañero
s,n=re.subn(r"const TIOF=\{.*?\}\};","const TIOF=null;",s);assert n==1
# 3) su nombre en lugar del de Mauricio
rep('Herramienta personal<br>de Mauricio Cadenas<br>','<span id="pNom"></span><br><span id="pDias" style="font-weight:600"></span><br>')
rep("$('sub').textContent='Mauricio Cadenas · '","$('sub').textContent=NOM+' · '")
rep('<div class="sub" id="sub" style="margin-top:10px">Mauricio Cadenas</div>','<div class="sub" id="sub" style="margin-top:10px"></div><a id="pErr" class="sub" style="display:inline-block;margin-top:6px;color:var(--ink);font-weight:600">¿Encontraste un error o tenés una idea? Contale a Mauricio</a>')
rep("CIERRE ${DDMM} - MAURICIO CADENAS","CIERRE ${DDMM} - ${NOM.toUpperCase()}")
assert 'Mauricio Cadenas' not in s.replace('hablá con Mauricio Cadenas','').replace('te pasó Mauricio Cadenas','').replace('Contale a Mauricio',''), 'queda el nombre'
# 4) archivos compartidos de la carpeta de arriba, y caché propia
rep("'./pdf.min.mjs'","'../pdf.min.mjs'");rep("'./pdf.worker.min.mjs'","'../pdf.worker.min.mjs'")
for f in ['logo-portfolio.png','icon-192.png','apple-touch-icon.png']:
    s=s.replace('"'+f+'"','"../'+f+'"')
rep("caches.open('compartido')","caches.open('compartido-prueba')")
rep('<title>Portfolio RAN</title>','<title>Portfolio RAN · Prueba</title>')
(P/'index.html').write_text(s)
w=(R/'sw.js').read_text()
w=w.replace("const V='portfolio-ran-v21';","const V='portfolio-prueba-v1';")
w=re.sub(r"const V='[^']+';","const V='portfolio-prueba-v1';",w)
w=w.replace("'logo-portfolio.png','icon-192.png','icon-512.png','apple-touch-icon.png','pdf.min.mjs','pdf.worker.min.mjs'","'../logo-portfolio.png','../icon-192.png','../icon-512.png','../apple-touch-icon.png','../pdf.min.mjs','../pdf.worker.min.mjs'")
w=w.replace("ks.filter(k=>k.startsWith('portfolio-ran-')&&k!==V)","ks.filter(k=>k.startsWith('portfolio-prueba-')&&k!==V)")
w=w.replace(" // la prueba para terceros va siempre por la red y no toca la copia guardada de la app\n if(/\\/(demo|supervisor|prueba)\\//.test(u.pathname))return;"," // el permiso de la prueba siempre se pregunta a internet\n if(u.pathname.endsWith('/acceso.json'))return;")
w=w.replace("caches.open('compartido')","caches.open('compartido-prueba')")
assert "'../pdf.min.mjs'" in w and 'acceso.json' in w and 'compartido-prueba' in w and "startsWith('portfolio-prueba-')" in w
(P/'sw.js').write_text(w)
m=json.loads((R/'manifest.json').read_text())
m['name']='Portfolio RAN · Prueba';m['id']='./';m['start_url']='./';m['scope']='./'
for ic in m['icons']:ic['src']='../'+ic['src'].lstrip('./')
(P/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2))
print('prueba armada')
