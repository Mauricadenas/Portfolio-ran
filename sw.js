const V='portfolio-ran-v21';
const APP=['./','index.html','manifest.json','logo-portfolio.png','icon-192.png','icon-512.png','apple-touch-icon.png','pdf.min.mjs','pdf.worker.min.mjs'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(APP)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('portfolio-ran-')&&k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);
 // la prueba para terceros va siempre por la red y no toca la copia guardada de la app
 if(/\/(demo|supervisor|prueba)\//.test(u.pathname))return;
 // PDF compartidos desde WhatsApp u otra app
 if(e.request.method==='POST'&&u.origin===location.origin&&u.pathname.endsWith('/compartir')){e.respondWith((async()=>{
  try{const fs=(await e.request.formData()).getAll('archivos').filter(f=>f&&f.size),ca=await caches.open('compartido');for(const k of await ca.keys())await ca.delete(k);
   let i=0;for(const f of fs)await ca.put('compartido-'+(i++),new Response(f,{headers:{'x-nombre':encodeURIComponent(f.name||'archivo')}}))}catch(x){}
  return Response.redirect(new URL('./?compartido=1',self.registration.scope).href,303)})());return}
 if(e.request.method!=='GET')return;
 if(u.origin===location.origin&&(e.request.mode==='navigate'||u.pathname.endsWith('/')||u.pathname.endsWith('index.html'))){
  // red primero para recibir mejoras, y si no hay señal, la copia guardada
  e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(V).then(ca=>ca.put('index.html',c));return r}).catch(()=>caches.match('index.html')));return}
 e.respondWith(caches.match(e.request).then(m=>m||fetch(e.request).then(r=>{if(r.ok||r.type==='opaque'){const c=r.clone();caches.open(V).then(ca=>ca.put(e.request,c))}return r})))});
