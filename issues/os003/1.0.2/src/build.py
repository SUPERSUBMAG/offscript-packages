import json,html,base64,os
E=lambda s:html.escape(s,quote=False); EA=lambda s:html.escape(s,quote=True)
T=json.load(open('../text.json')); U=json.load(open('../up/urls.json'))
def u(n): return U['os003-serhou-guirassy-%s'%n]
LOGO='https://cdn.prod.website-files.com/695fbd84a9d487b3531dc88b/6b1866d84efeea966de366d0_os003-off-script-logo-pink.svg'
GIF='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='
PORT='(max-aspect-ratio: 1/1), (max-width: 767px)'; LAND='(min-aspect-ratio: 1001/1000) and (min-width: 768px)'
L={
'de':dict(tagbase='/de/tags/',author='/de/autor/adrian-kuehnel',cr=['Credits','Text & digitales Storytelling:','Produktion & Konzept:','Fotografie:'],
  pq=['„Ich habe schon in der Schule als Anführer Fußball gespielt“','„Auf Regen folgt Sonnenschein“'],
  hero='Serhou Guirassy in schwarzer Jacke vor schwarzem Hintergrund',
  alt=['Serhou Guirassy blickt zur Seite, vor einer schwarzen Wand','Serhou Guirassy lehnt seitlich an einer schwarzen Wand','Serhou Guirassy mit geschlossenen Augen vor schwarzem Hintergrund','Serhou Guirassy in schwarzer Jacke und weißem Shirt, Ganzkörperaufnahme'],
  film=['Bildfolge','Fotos von Semi Djebbi','Vorheriges Bild','Nächstes Bild']),
'en':dict(tagbase='/en/tags/',author='/en/author/adrian-kuehnel',cr=['Credits','Words & Digital Storytelling:','Production & Concept:','Photography:'],
  pq=['“I started to play football as a leader, even at school”','“Like we say, after the rain comes sunshine”'],
  hero='Serhou Guirassy in a black jacket against a black background',
  alt=['Serhou Guirassy looking to the side in front of a black wall','Serhou Guirassy leaning sideways against a black wall','Serhou Guirassy with his eyes closed against a black background','Serhou Guirassy in a black jacket and white top, full-length shot'],
  film=['image carousel','Photos by Semi Djebbi','Previous image','Next image']),
'es':dict(tagbase='/es/tags/',author='/es/autor/adrian-kuehnel',cr=['Créditos','Texto y narrativa digital:','Producción y concepto:','Fotografía:'],
  pq=['«Empecé a jugar al fútbol como líder, ya en el colegio»','«Como decimos, después de la lluvia sale el sol»'],
  hero='Serhou Guirassy con chaqueta negra sobre fondo negro',
  alt=['Serhou Guirassy mira hacia un lado delante de una pared negra','Serhou Guirassy apoyado de lado en una pared negra','Serhou Guirassy con los ojos cerrados sobre fondo negro','Serhou Guirassy con chaqueta negra y camiseta blanca, plano de cuerpo entero'],
  film=['carrusel de imágenes','Fotos de Semi Djebbi','Imagen anterior','Imagen siguiente']),
}
TAGS=[('Bundesliga','bundesliga'),('Borussia Dortmund','borussia-dortmund')]
FILM=[('blick-seite.jpg',978,1468,0),('wand-seitlich.jpg',978,1472,1),('augen-zu.jpg',978,1470,2),('ganzkoerper.jpg',984,1472,3)]
def para(t,i,l):
    h=E(t)
    if i==6:
        for name,slug in TAGS:
            k=h.find(name); assert k>=0
            h=h[:k]+'<a class="os003-tag" href="%s%s">%s</a>'%(L[l]['tagbase'],slug,name)+h[k+len(name):]
    return '<p class="os003-p"%s>%s</p>'%('' if i==0 else ' data-os003-drift',h)
def col(a,b,l): return '<div class="os003-col">\n'+'\n'.join(para(T[l]['body'][i],i,l) for i in range(a,b+1))+'\n</div>\n'
def pq(t): return '<figure class="os003-pq" aria-hidden="true"><p>%s</p></figure>\n'%E(t)
def build(l):
    c=L[l]; h1=T[l]['h1']; ti=h1.split(': ',1)[1]; ti=ti[0].upper()+ti[1:]
    o='<article class="os003" data-os003 data-theme="dark" lang="%s">\n'%l
    o+='<section class="os003-hero" aria-label="OFF SCRIPT 003 · Serhou Guirassy">\n<div class="os003-hero__stage">\n'
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__w" src="%s" width="2212" height="1472" alt="%s" fetchpriority="high" decoding="async"></picture>\n'%(PORT,GIF,u('hero-desktop.jpg'),EA(c['hero']))
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__w os003-hero__wcut" src="%s" width="2212" height="1472" alt="" aria-hidden="true" decoding="async"></picture>\n'%(PORT,GIF,u('hero-desktop-kopf.webp'))
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__photo" src="%s" width="976" height="1468" alt="%s" fetchpriority="high" decoding="async"></picture>\n'%(LAND,GIF,u('hero-mobil.jpg'),EA(c['hero']))
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__photo os003-hero__cut" src="%s" width="976" height="1468" alt="" aria-hidden="true" decoding="async"></picture>\n'%(LAND,GIF,u('hero-mobil-kopf.webp'))
    o+='<img class="os003-hero__logo os003-fx" src="%s" width="5537" height="1243" alt="" aria-hidden="true">\n'%LOGO
    o+='<p class="os003-hero__name os003-fx" aria-label="Serhou Guirassy"><span class="os003-hero__first" aria-hidden="true">Serhou</span><span class="os003-hero__last" aria-hidden="true">Guirassy</span></p>\n'
    o+='</div>\n</section>\n'
    o+='<header class="os003-head"><h1 class="os003-title">%s</h1>\n<p class="os003-teaser">%s</p></header>\n'%(E(ti),E(T[l]['teaser']))
    o+=col(0,2,l)+pq(c['pq'][0])+col(3,4,l)
    f=c['film']
    o+='<div class="os003-film" role="region" aria-roledescription="%s" aria-label="%s"><div class="os003-film__track">'%(EA(f[0]),EA(f[1]))
    o+=''.join('<img src="%s" width="%d" height="%d" alt="%s" draggable="false" decoding="async">'%(u(n),w,h,EA(c['alt'][a])) for n,w,h,a in FILM)
    o+='</div><button class="os003-film__btn os003-film__btn--prev" type="button" aria-label="%s"><svg viewBox="0 0 10 10" aria-hidden="true" focusable="false"><path d="M8 0v10L1 5z"/></svg></button><button class="os003-film__btn os003-film__btn--next" type="button" aria-label="%s"><svg viewBox="0 0 10 10" aria-hidden="true" focusable="false"><path d="M2 0v10l7-5z"/></svg></button></div>\n'%(EA(f[2]),EA(f[3]))
    o+=col(5,7,l)+pq(c['pq'][1])+col(8,16,l)
    o+='<figure class="os003-solo"><img src="%s" width="984" height="1472" alt="%s" loading="lazy" decoding="async"></figure>\n'%(u('ganzkoerper.jpg'),EA(c['alt'][3]))
    o+=col(17,21,l)
    cr=c['cr']
    it=lambda r,n,h,ext:'<li class="os003-credits__item"><span class="os003-credits__role">%s</span> <a class="os003-credits__link" href="%s"%s>%s</a></li>'%(E(r),h,' target="_blank" rel="noopener noreferrer"' if ext else '',n)
    o+='<footer class="os003-credits" aria-labelledby="os003-credits-h">\n<hr class="os003-credits__rule">\n<h2 class="os003-credits__h" id="os003-credits-h">%s</h2>\n<div class="os003-credits__list">\n'%cr[0]
    o+='<ul class="os003-credits__line">'+it(cr[1],'Adrian Kühnel',c['author'],0)+it(cr[2],'Marco Michalzik','https://www.instagram.com/easypeasy/',1)+'</ul>\n'
    o+='<ul class="os003-credits__line">'+it(cr[3],'Semi Djebbi','https://www.instagram.com/semidje/',1)+'</ul>\n</div>\n</footer>\n'
    o+='<script>\n'+open('os003.js').read()+'</script>\n'
    o+='</article>'
    return o
os.makedirs('src',exist_ok=True)
for l in L:
    body=build(l)
    open('src/lab_%s.html'%l,'w').write('<!doctype html><html lang="%s"><head><meta charset="utf-8"></head><body>\n%s\n</body></html>'%(l,body))
open('src/head.html','w').write('<style>\n'+open('os003.css').read()+'</style>\n')
open('src/footer.html','w').write('')
print('ok')
