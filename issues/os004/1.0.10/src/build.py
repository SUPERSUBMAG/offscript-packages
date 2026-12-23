import json,html,re,os,sys
LANG=sys.argv[1] if len(sys.argv)>1 else 'de'
E=lambda s:html.escape(s,quote=False); EA=lambda s:html.escape(s,quote=True)
H=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(H+'/../text_%s.json'%LANG)); U=json.load(open('/home/claude/os4/up/urls.json'))
u=lambda n:U['os004-rosa-rueckert-%s'%n]
LOGO=open(H+'/logo.svg').read().replace('<svg ','<svg aria-hidden="true" focusable="false" ',1)
FIL=re.search(r'<filter id="thT".*?</filter>',open('/home/claude/os4/page/index.html').read(),re.S).group(0)
FIL=FIL.replace('id="thT"','id="os004-thT"').replace('id="tg1"','data-k="g1"').replace('id="tg2"','data-k="g2"').replace('id="tdm"','data-k="dm"').replace('id="tcb"','data-k="cb"').replace(' class="anim2"','').replace('values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0" result="C"/>','values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0" result="C0"/><feComponentTransfer in="C0" result="C"><feFuncA type="linear" slope="1.3" intercept="-0.3"/></feComponentTransfer>').replace('x="-8%" y="-25%" width="116%" height="150%"','x="-12%" y="-30%" width="124%" height="160%"').replace('</feComponentTransfer>\n</filter>','</feComponentTransfer><feMerge result="col"><feMergeNode/></feMerge><feGaussianBlur in="T" data-k="mk" stdDeviation="12" result="mk0"/><feComponentTransfer in="mk0" result="mk"><feFuncA type="linear" slope="5"/></feComponentTransfer><feComposite in="col" in2="mk" operator="in"/>\n</filter>')
MQ={'m':'(max-width: 767px)','th':'(min-width: 768px) and (max-aspect-ratio: 4/5)','tq':'(min-width: 768px) and (min-aspect-ratio: 801/1000) and (max-width: 1279px)'}
PORT='(max-width: 767px), (max-aspect-ratio: 4/5)'
DIM={'mobil':(786,2791),'tablet-hoch':(1230,3377),'tablet-quer':(1770,2242),'desktop':(2160,2596)}
KEY={'m':'mobil','th':'tablet-hoch','tq':'tablet-quer'}
HERO_ALT={'de':'Rosa Rückert in weißer adidas-Jacke mit Kapuze vor dunkelgrauem Hintergrund','en':'Rosa Rückert in a white adidas jacket with the hood up against a dark grey background','es':'Rosa Rückert con chaqueta blanca de adidas y capucha sobre fondo gris oscuro'}[LANG]
def pic(cut):
    suf='-person' if cut else ''; ext='webp' if cut else 'jpg'
    s='<source media="%s" srcset="%s" width="2000" height="3000">'%(PORT,u('hero-hochformat%s.%s'%(suf,ext)))+'<source media="%s" srcset="%s" width="%d" height="%d">'%(MQ['tq'],u('hero-tablet-quer%s.%s'%(suf,ext)),*DIM['tablet-quer'])
    w,h=DIM['desktop']
    img='<img class="os004-hero__%s" src="%s" width="%d" height="%d" alt="%s"%s%s>'%('cut' if cut else 'bg',u('hero-desktop%s.%s'%(suf,ext)),w,h,'' if cut else EA(HERO_ALT),' aria-hidden="true"' if cut else '',' decoding="async"' if cut else ' fetchpriority="high" decoding="async"')
    return '<picture>'+s+img+'</picture>\n'
PAIRS_ALL={'de':[(('paar1-ball','Rosa Rückert hält einen Fußball vor einem weißen Vorhang'),('paar1-treppenhaus','Rosa Rückert steht in einem Treppenhaus, von oben fotografiert')),
       (('paar2-treppenhaus','Rosa Rückert im Treppenhaus, Schwarz-Weiß-Aufnahme von oben'),('paar2-kabine','Rosa Rückert in einer Kabine mit schwarzem Vorhang, ein Arm nach oben gestreckt')),
       (('paar3-sitzend','Rosa Rückert sitzt in weißer adidas-Jacke vor einem dunklen Vorhang'),('paar3-ruecken','Rosa Rückert von hinten mit der Rückennummer 18'))],
 'en':[(('paar1-ball','Rosa Rückert holding a football in front of a white curtain'),('paar1-treppenhaus','Rosa Rückert standing in a stairwell, photographed from above')),
       (('paar2-treppenhaus','Rosa Rückert in a stairwell, black-and-white shot from above'),('paar2-kabine','Rosa Rückert in a booth with a black curtain, one arm stretched upwards')),
       (('paar3-sitzend','Rosa Rückert sitting in a white adidas jacket in front of a dark curtain'),('paar3-ruecken','Rosa Rückert from behind, wearing the number 18'))],
 'es':[(('paar1-ball','Rosa Rückert sostiene un balón delante de una cortina blanca'),('paar1-treppenhaus','Rosa Rückert de pie en una escalera, fotografiada desde arriba')),
       (('paar2-treppenhaus','Rosa Rückert en una escalera, imagen en blanco y negro tomada desde arriba'),('paar2-kabine','Rosa Rückert en una cabina con cortina negra, con un brazo estirado hacia arriba')),
       (('paar3-sitzend','Rosa Rückert sentada con chaqueta blanca de adidas delante de una cortina oscura'),('paar3-ruecken','Rosa Rückert de espaldas con el dorsal 18'))]}
PAIRS=PAIRS_ALL[LANG]
LBL={'de':['Credits','Text & digitales Storytelling:','Produktion & Konzept:','Fotografie:','Styling:','Brand:','/de/autor/adrian-kuehnel'],
     'en':['Credits','Words & Digital Storytelling:','Production & Concept:','Photography:','Styling:','Brand:','/en/author/adrian-kuehnel'],
     'es':['Créditos','Texto y narrativa digital:','Producción y concepto:','Fotografía:','Estilismo:','Marca:','/es/autor/adrian-kuehnel']}[LANG]
def build():
    o='<article class="os004" data-os004 data-theme="dark" lang="%s">\n'%LANG
    o+='<svg class="os004-defs" aria-hidden="true" focusable="false"><defs>'+FIL+'</defs></svg>\n'
    o+='<section class="os004-hero" aria-label="OFF SCRIPT 004 · Rosa Rückert">\n'+pic(False)
    o+='<div class="os004-hero__logo">'+LOGO+'</div>\n'+pic(True)
    o+='<p class="os004-hero__name" aria-label="Rosa Rückert"><span class="os004-hero__first os004-th" aria-hidden="true">Rosa</span><span class="os004-hero__last os004-th" aria-hidden="true">Rückert</span></p>\n</section>\n'
    o+='<header class="os004-head"><h1 class="os004-title os004-th">%s</h1>\n<p class="os004-teaser">%s</p></header>\n'%(T['title'],T['teaser'])
    pi=0; ai=0; col=[]; first=True
    def flush():
        nonlocal col
        s=('<div class="os004-col">\n'+'\n'.join(col)+'\n</div>\n') if col else ''; col=[]; return s
    for s in T['seq']:
        if s=='p':
            col.append('<p class="os004-p"%s>%s</p>'%('' if pi==0 else ' data-os004-drift',T['body'][pi])); pi+=1
        elif s=='pair':
            o+=flush(); (a,aa),(b,bb)=PAIRS[ai]; ai+=1
            o+='<figure class="os004-pair"><div class="os004-pair__stage"><div class="os004-pair__i os004-pair__drift"><img src="%s" width="1200" height="1500" alt="%s" loading="lazy" decoding="async"></div><div class="os004-pair__i"><img src="%s" width="1200" height="1500" alt="%s" loading="lazy" decoding="async"></div></div></figure>\n'%(u(a+'.jpg'),EA(aa),u(b+'.jpg'),EA(bb))
        else:
            o+=flush(); o+='<figure class="os004-pq" aria-hidden="true"><p class="os004-th">%s</p></figure>\n'%s[1]
    o+=flush(); assert pi==len(T['body']) and ai==3
    it=lambda r,n,h,ext:'<li class="os004-credits__item"><span class="os004-credits__role">%s</span> <a class="os004-credits__link" href="%s"%s>%s</a></li>'%(E(r),h,' target="_blank" rel="noopener noreferrer"' if ext else '',n)
    o+='<footer class="os004-credits" aria-labelledby="os004-credits-h">\n<hr class="os004-credits__rule">\n<h2 class="os004-credits__h" id="os004-credits-h">'+LBL[0]+'</h2>\n<div class="os004-credits__list">\n'
    o+='<ul class="os004-credits__line">'+it(LBL[1],'Adrian Kühnel',LBL[6],0)+it(LBL[2],'Marco Michalzik','https://www.instagram.com/easypeasy/',1)+'</ul>\n'
    o+='<ul class="os004-credits__line">'+it(LBL[3],'Semi Djebbi','https://www.instagram.com/semidje/',1)+it(LBL[4],'Furkan Göktekin','https://www.instagram.com/fffurky/',1)+'</ul>\n'
    o+='<ul class="os004-credits__line"><li class="os004-credits__item"><span class="os004-credits__role">'+LBL[5]+'</span> adidas</li></ul>\n</div>\n</footer>\n'
    o+='<script>\n'+open(H+'/os004.js').read()+'</script>\n</article>'
    return o
body=build()
open(H+'/lab_%s.html'%LANG,'w').write('<!doctype html><html lang="'+LANG+'"><head><meta charset="utf-8"></head><body>\n%s\n</body></html>'%body)
open(H+'/head.html','w').write('<style>\n'+open(H+'/os004.css').read()+'</style>\n'); open(H+'/footer.html','w').write('')
print('ok',len(body))
