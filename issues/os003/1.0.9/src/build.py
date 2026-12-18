import json,html,base64,os
E=lambda s:html.escape(s,quote=False); EA=lambda s:html.escape(s,quote=True)
T=json.load(open('../text.json'));
# Redaktion 08.12.: Setting-/Stellwand-Absaetze (15,16) gestrichen; Musik-Einstieg ohne doppeltes „zu sprechen kommen“ (DE) / „conversation turns“ (EN)
SKIP={15,16}
T['de']['body'][17]=T['de']['body'][17].replace('Als wir auf Musik zu sprechen kommen, muss Guirassy nicht lange überlegen.','Beim Thema Musik muss Guirassy nicht lange überlegen.',1)
T['en']['body'][17]=T['en']['body'][17].replace('When the conversation turns to music, he doesn’t need long to think.','When it comes to music, he doesn’t need long to think.',1)
R0={'de':[('Als Serhou Guirassy am Donnerstagmittag die Produktionshalle betritt','Als Serhou Guirassy an einem Donnerstagmittag im Dezember die Produktionshalle in Neuss betritt'),('adidas produziert an diesem Dezembertag mit mehreren seiner Fußballprofis','Sein Ausrüster adidas produziert an diesem Tag mit mehreren seiner Fußballprofis')],
 'en':[('walks into the production hall around midday on Thursday,','walks into the production hall in Neuss around midday on a Thursday in December,'),('adidas is shooting with several of its footballers on this December day,','His sponsor adidas is shooting with several of its footballers that day,')],
 'es':[('llega al estudio el jueves a mediodía,','llega al estudio en Neuss un jueves de diciembre a mediodía,'),('adidas trabaja ese día de diciembre con varios de sus futbolistas','Su patrocinador, adidas, trabaja ese día con varios de sus futbolistas')]}
for _l,_rs in R0.items():
    for _a,_b in _rs:
        assert _a in T[_l]['body'][0],(_l,_a); T[_l]['body'][0]=T[_l]['body'][0].replace(_a,_b,1)
R1={'de':[(0,'Sein Ausrüster adidas produziert an diesem Tag mit mehreren seiner Fußballprofis, der Zeitplan ist eng getaktet.','Sein Ausrüster adidas produziert an diesem Tag mit mehreren Profis, die beim Sportartikelhersteller unter Vertrag stehen. Der Zeitplan ist eng getaktet.'),(1,'Wir begrüßen uns und gehen eine Etage höher,','Für unser Gespräch gehen wir eine Etage höher,')],
 'en':[(0,'His sponsor adidas is shooting with several of its footballers that day, and the schedule is tight.','His sponsor adidas is shooting with several players under contract to the sportswear company that day. The schedule is tight.'),(1,'We greet each other and head upstairs,','For our interview, we head upstairs,')],
 'es':[(0,'Su patrocinador, adidas, trabaja ese día con varios de sus futbolistas y la agenda está muy apretada.','Su patrocinador, adidas, trabaja ese día con varios futbolistas que tienen contrato con la marca deportiva. La agenda está muy apretada.'),(1,'Nos saludamos y subimos una planta,','Para nuestra conversación subimos una planta,')]}
for _l,_rs in R1.items():
    for _i,_a,_b in _rs:
        assert _a in T[_l]['body'][_i],(_l,_a); T[_l]['body'][_i]=T[_l]['body'][_i].replace(_a,_b,1)
R2={'de':('Die beiden klatschen ein, Guirassy grinst.','Guirassy grinst, die beiden klatschen ein.'),
    'en':('They high-five, and Guirassy grins.','Guirassy grins, and they high-five.'),
    'es':('Chocan los cinco y Guirassy sonríe.','Guirassy sonríe y chocan los cinco.')}
for _l,(_a,_b) in R2.items():
    assert _a in T[_l]['body'][0],(_l,_a); T[_l]['body'][0]=T[_l]['body'][0].replace(_a,_b,1)
assert T['de']['body'][17].startswith('Beim Thema Musik') and T['en']['body'][17].startswith('When it comes to music')
# R3 (09.12.2026): Absatz 2 und Musikpassage neu, vom Nutzer freigegeben (DE), EN/ES adaptiert
R3={
 'de':{1:'Für unser Gespräch gehen wir eine Etage höher, wo wir uns abseits des Produktionsbetriebs an einem Konferenztisch niederlassen. Von der Hektik des Tages ist in Guirassys Gegenwart wenig zu spüren. Er hört aufmerksam zu, hält Blickkontakt und antwortet mit einer Selbstsicherheit, die keine langen Denkpausen erfordert.',
       17:'Während amerikanischer Hip-Hop durch die Produktionshalle schallt, fragen wir Guirassy nach seiner Beziehung zur Musik. Er muss grinsen. „Das ist die schlimmste Frage, weil ich keine Musik höre und sie mir nicht wichtig ist.“',
       18:'„Auch im Auto nicht?“', 19:'„Nein.“',
       20:'Warum er darauf verzichtet? „Das ist meine persönliche Überzeugung. Musik tut mir nicht gut, deshalb höre ich keine.“',
       21:('Nun interessiert Guirassy, was wir so hören.','Obwohl der nächste Termin wartet, scheint Guirassy keine Eile zu haben. Nun interessiert ihn, was wir so hören.')},
 'en':{1:'For our interview, we head upstairs, away from the bustle of the production, to a conference table. In Guirassy’s company, there is little sense of the day’s rush. He listens closely, maintains eye contact and answers confidently, without much hesitation.',
       17:'As American hip-hop booms through the production hall, we ask Guirassy about his relationship with music. He breaks into a grin. “This is the worst question, because I don’t listen to music and it’s not important to me.”',
       18:'“Not even in the car?”', 19:'“No.”',
       20:'So why go without it? “This is my personal conviction and music is not good for me, so I don’t listen to music.”',
       21:('Now Guirassy wants to know what we listen to.','Despite having another appointment to get to, Guirassy seems in no hurry. Now he wants to know what we listen to.')},
 'es':{1:'Para nuestra conversación subimos una planta, lejos del ajetreo de la producción, hasta una mesa de reuniones. En presencia de Guirassy apenas se notan las prisas de la jornada. Escucha con atención, mantiene el contacto visual y responde con seguridad, sin apenas detenerse a pensar.',
       17:'Mientras el hip-hop estadounidense retumba en el estudio, le preguntamos a Guirassy por su relación con la música. Se le escapa una sonrisa. «Es la peor pregunta, porque no escucho música y no es importante para mí».',
       18:'«¿Ni siquiera en el coche?»', 19:'«No».',
       20:'¿Por qué prescinde de ella? «Es una convicción personal y la música no me sienta bien, así que no escucho música».',
       21:('Ahora es Guirassy quien quiere saber qué escuchamos nosotros.','Aunque le espera el siguiente compromiso, Guirassy no parece tener prisa. Ahora es él quien quiere saber qué escuchamos nosotros.')}}
for _l,_d in R3.items():
    for _i,_v in _d.items():
        if isinstance(_v,tuple):
            assert T[_l]['body'][_i].startswith(_v[0]),(_l,_i); T[_l]['body'][_i]=T[_l]['body'][_i].replace(_v[0],_v[1],1)
        else: T[_l]['body'][_i]=_v
# R5 (09.12.2026): Zitate sprachredaktionell optimiert, Fassungen vom Nutzer vorgegeben
R5={'de':[(2,'dass ich nicht reden oder jemandem einen Rat geben kann.“','dass ich nicht auch mal das Wort ergreife oder jemandem einen Rat gebe.“'),
 (3,'„Ich habe schon in der Schule als Anführer Fußball gespielt. Diesen Stil habe ich beibehalten, er passt gut zu mir. Deshalb versuche ich, diese Rolle in jeder Mannschaft einzunehmen, in der ich spiele.“','„Schon in der Schule habe ich beim Fußball eine Führungsrolle übernommen. Diesen Stil habe ich beibehalten, weil er zu mir passt. Deshalb versuche ich auch heute, diese Rolle in meiner Mannschaft einzunehmen.“'),
 (4,'„Als Spieler, aber auch','„Als Fußballer, aber auch'),
 (10,'„Zuallererst mein Zuhause.“','„In erster Linie mein Zuhause.“'),
 (11,'„Man führt sein eigenes Leben, aber jemand anderes macht vielleicht gerade etwas durch, aus dem man lernen kann. Auch','„Man führt sein eigenes Leben, kann aber auch aus dem lernen, was andere Menschen durchmachen. Auch'),
 (13,'Natürlich bin ich nicht der Beste, aber','Ich bin natürlich nicht der Beste, aber')],
'en':[(2,'“On the pitch, I would say crazy,” says Guirassy. “Beside the pitch, I’m someone calm.”','“On the pitch, I’d describe myself as crazy,” says Guirassy. “Off the pitch, I’m a calm person.”'),
 (2,'“But it doesn’t mean I can’t talk or give someone advice.”','“But that doesn’t mean I can’t speak up or give someone advice.”'),
 (3,'“I started to play football as a leader, even at school, and I kept this style. It fit me well, so I try to have this kind of role in the team I play for.”','“Even back at school, I took on a leadership role when I played football. I’ve kept that approach because it suits me. That’s the role I try to play in my team today.”'),
 (4,'“As a player, or even outside football, it doesn’t work every time the way you want, so you have to keep fighting.”','“In football, just as in life, things don’t always go the way you want them to. You have to keep fighting.”'),
 (9,'“Dortmund is a small city, you don’t have a lot to do. Dortmund is a city for football, everyone lives for BVB.”','“Dortmund is a small city. There’s not much to do. It’s a football city. Everyone lives for BVB.”'),
 (10,'“First of all, my house.”','“First of all, my home.”'),
 (11,'“You have your own life, but someone else can go through something. You can learn from this, or even from your friends or your closest ones.”','“You have your own life, but you can also learn from what other people are going through. From your friends or the people closest to you.”'),
 (13,'“Not so bad, to be honest. I’m not the best, of course, but I like to play.”','“Not bad, to be honest. I’m not the best, of course, but I enjoy playing.”'),
 (14,'“I have a good style,” Guirassy says.','“I’ve got good style,” Guirassy says.'),
 (14,'“When I look back at some pictures from five, ten years ago, I would say: is that me?”','“When I look at some photos from five or ten years ago, I think: is that really me?”'),
 (17,'“This is the worst question, because I','“This is the worst question because I'),
 (20,'“This is my personal conviction and music is not good for me, so I don’t listen to music.”','“It’s a personal conviction. Music isn’t good for me, so I don’t listen to it.”')],
'es':[(2,'«En el campo, me definiría como loco», dice Guirassy. «Fuera del campo, soy alguien tranquilo».','«En el campo diría que estoy loco», dice Guirassy. «Fuera del campo soy una persona tranquila».'),
 (2,'«Pero eso no significa que no pueda hablar o dar un consejo a alguien».','«Pero eso no significa que no pueda tomar la palabra o dar algún consejo».'),
 (3,'«Empecé a jugar al fútbol como líder, ya en el colegio, y mantuve ese estilo. Encajaba bien conmigo, así que intento tener ese papel en el equipo en el que juego».','«Ya en el colegio asumía un papel de líder cuando jugaba al fútbol. He mantenido esa forma de jugar porque encaja conmigo. Es el papel que intento asumir hoy en mi equipo».'),
 (4,'«Como jugador, o incluso fuera del fútbol, las cosas no siempre salen como uno quiere, así que hay que seguir luchando».','«Tanto en el fútbol como en la vida, las cosas no siempre salen como uno quiere. Hay que seguir luchando».'),
 (9,'«Dortmund es una ciudad pequeña, no hay mucho que hacer. Dortmund es una ciudad de fútbol, todo el mundo vive para el BVB».','«Dortmund es una ciudad pequeña, no hay mucho que hacer. Es una ciudad de fútbol, todo el mundo vive por el BVB».'),
 (10,'«Ante todo, mi casa».','«Sobre todo, mi casa».'),
 (11,'«Tienes tu propia vida, pero otra persona puede estar pasando por algo. Puedes aprender de ello, igual que de tus amigos o de las personas más cercanas a ti».','«Cada uno tiene su propia vida, pero también puede aprender de lo que están viviendo los demás. De sus amigos o de las personas más cercanas».'),
 (13,'«No tan mal, la verdad. No soy el mejor, claro, pero me gusta jugar».','«No se me da nada mal, la verdad. No soy el mejor, claro, pero me gusta jugar».'),
 (14,'«Cuando miro algunas fotos de hace cinco o diez años, me pregunto: ¿ese soy yo?».','«Cuando veo algunas fotos de hace cinco o diez años, me pregunto: ¿De verdad soy yo?».'),
 (20,'«Es una convicción personal y la música no me sienta bien, así que no escucho música».','«Es una convicción personal. La música no me hace bien, por eso no la escucho».')]}
for _l,_L in R5.items():
    for _i,_a,_b in _L:
        assert _a in T[_l]['body'][_i],(_l,_i,_a); T[_l]['body'][_i]=T[_l]['body'][_i].replace(_a,_b,1)
# R6 (09.12.2026): abschliessende Zitat- und Begleitsatz-Feinschliffe, vom Nutzer freigegeben
R6={'de':[(2,'dass ich nicht auch mal das Wort ergreife oder','dass ich mich nicht auch mal zu Wort melde oder'),
 (11,'Er spricht mit großer Wertschätzung über die Menschen in seinem unmittelbaren Umfeld und darüber, was er aus ihren Erfahrungen für sich selbst mitnehmen kann. ','Er spricht mit großer Wertschätzung über sie. ')],
'en':[(7,'Guirassy sums it up with a saying: “Like we say, after the rain comes sunshine.”','Guirassy sums it up simply: “As the saying goes, after the rain comes sunshine.”'),
 (11,'He speaks warmly about the people around him and about what he can take from their experiences. ','He speaks of them with great warmth. ')],
'es':[(2,'«En el campo diría que estoy loco», dice Guirassy.','«En el campo diría que estoy loco», cuenta Guirassy.'),
 (2,'«Pero eso no significa que no pueda tomar la palabra o dar algún consejo».','«Pero eso no significa que no pueda hablar o dar algún consejo».'),
 (3,'tiene mucho que ver con el papel que descubrió muy pronto en el fútbol.','tiene mucho que ver con algo que descubrió muy pronto.'),
 (3,'He mantenido esa forma de jugar porque encaja conmigo. Es el papel que intento asumir hoy en mi equipo».','He mantenido ese estilo porque encaja conmigo. Es el papel que intento desempeñar hoy en mi equipo».'),
 (7,'Guirassy se queda con un refrán: «Como decimos, después de la lluvia sale el sol».','Guirassy lo resume así: «Como dice el refrán, después de la lluvia sale el sol».'),
 (9,'todo el mundo vive por el BVB».','todo el mundo vive para el BVB».'),
 (11,'Habla con mucho aprecio de las personas de su entorno más cercano y de lo que puede aprender de sus experiencias. ','Habla de ella con mucho aprecio. ')]}
for _l,_L in R6.items():
    for _i,_a,_b in _L:
        assert _a in T[_l]['body'][_i],(_l,_i,_a); T[_l]['body'][_i]=T[_l]['body'][_i].replace(_a,_b,1)
# R7 (09.12.2026): Begleitsatz Fuehrungsrolle, vom Nutzer vorgegeben
R7={'de':(3,'Für Guirassy hat das viel mit der Rolle zu tun, die er im Fußball schon früh für sich entdeckt hat.','Für Guirassy hat das viel mit seinem Selbstverständnis als Anführer zu tun.'),
'en':(3,'For Guirassy, it has a lot to do with a role he found for himself early on.','For Guirassy, it has a lot to do with how he sees himself as a leader.'),
'es':(3,'Para Guirassy, tiene mucho que ver con algo que descubrió muy pronto.','Para Guirassy, tiene mucho que ver con cómo se ve a sí mismo como líder.')}
for _l,(_i,_a,_b) in R7.items():
    assert _a in T[_l]['body'][_i],(_l,_a); T[_l]['body'][_i]=T[_l]['body'][_i].replace(_a,_b,1)
# R8 (09.12.2026): Zeitangabe im Inspirations-Absatz gestrichen
R8={'de':(11,'Auch als wir später darüber sprechen,','Auch als wir darüber sprechen,'),'en':(11,'When we later talk about','When we talk about'),'es':(11,'Cuando más tarde hablamos de','Cuando hablamos de')}
for _l,(_i,_a,_b) in R8.items():
    assert _a in T[_l]['body'][_i],(_l,_a); T[_l]['body'][_i]=T[_l]['body'][_i].replace(_a,_b,1)
# R9 (09.12.2026): DE-Nachfrage
assert T['de']['body'][18]=='„Auch im Auto nicht?“'; T['de']['body'][18]='„Nicht mal im Auto?“'
U=json.load(open('../up/urls.json')); U.update({'os003-serhou-guirassy-'+k:v for k,v in json.load(open('../up2/urls2.json')).items()}); U.update({'os003-serhou-guirassy-'+k:v for k,v in json.load(open('../up2/urls3.json')).items()}); U.update({'os003-serhou-guirassy-'+k:v for k,v in json.load(open('../up2/urls4.json')).items()}); U.update({'os003-serhou-guirassy-'+k:v for k,v in json.load(open('../up2/urls5.json')).items()})
def u(n): return U['os003-serhou-guirassy-%s'%n]
LOGO='https://cdn.prod.website-files.com/695fbd84a9d487b3531dc88b/6b1866d84efeea966de366d0_os003-off-script-logo-pink.svg'
GIF='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='
PORT='(max-aspect-ratio: 1/1), (max-width: 767px)'; LAND='(min-aspect-ratio: 1001/1000) and (min-width: 768px)'
L={
'de':dict(tagbase='/de/tags/',author='/de/autor/adrian-kuehnel',cr=['Credits','Text & digitales Storytelling:','Produktion & Konzept:','Fotografie:','Styling:','Hair & Makeup:','Brand:'],
  pq=['„Schon in der Schule habe ich beim Fußball eine Führungsrolle übernommen“','„Auf Regen folgt Sonnenschein“'],
  hero='Serhou Guirassy in schwarzer Jacke vor schwarzem Hintergrund',
  alt=['Serhou Guirassy blickt zur Seite, vor einer schwarzen Wand','Serhou Guirassy lehnt seitlich an einer schwarzen Wand','Serhou Guirassy mit geschlossenen Augen vor schwarzem Hintergrund','Serhou Guirassy in schwarzer Jacke und weißem Shirt, Ganzkörperaufnahme','Serhou Guirassy im Profil vor schwarzem Hintergrund','Serhou Guirassy frontal mit geschlossenen Augen vor schwarzem Hintergrund','Serhou Guirassy in Ganzkörperaufnahme vor einer schwarzen Wand im Fotostudio','Serhou Guirassy lächelt vor schwarzem Hintergrund','Serhou Guirassy mit den Händen in den Jackentaschen vor schwarzem Hintergrund','Serhou Guirassy steht seitlich an einer schwarzen Wand und blickt in die Kamera'],
  film=['Bildfolge','Fotos von Semi Djebbi','Vorheriges Bild','Nächstes Bild']),
'en':dict(tagbase='/en/tags/',author='/en/author/adrian-kuehnel',cr=['Credits','Words & Digital Storytelling:','Production & Concept:','Photography:','Styling:','Hair & Makeup:','Brand:'],
  pq=['“Even back at school, I took on a leadership role when I played football”','“After the rain comes sunshine”'],
  hero='Serhou Guirassy in a black jacket against a black background',
  alt=['Serhou Guirassy looking to the side in front of a black wall','Serhou Guirassy leaning sideways against a black wall','Serhou Guirassy with his eyes closed against a black background','Serhou Guirassy in a black jacket and white top, full-length shot','Serhou Guirassy in profile against a black background','Serhou Guirassy facing the camera with his eyes closed against a black background','Full-length shot of Serhou Guirassy in front of a black wall in the photo studio','Serhou Guirassy smiling against a black background','Serhou Guirassy with his hands in his jacket pockets against a black background','Serhou Guirassy standing side-on against a black wall, looking at the camera'],
  film=['image carousel','Photos by Semi Djebbi','Previous image','Next image']),
'es':dict(tagbase='/es/tags/',author='/es/autor/adrian-kuehnel',cr=['Créditos','Texto y narrativa digital:','Producción y concepto:','Fotografía:','Estilismo:','Peluquería y maquillaje:','Marca:'],
  pq=['«Ya en el colegio asumía un papel de líder cuando jugaba al fútbol»','«Después de la lluvia sale el sol»'],
  hero='Serhou Guirassy con chaqueta negra sobre fondo negro',
  alt=['Serhou Guirassy mira hacia un lado delante de una pared negra','Serhou Guirassy apoyado de lado en una pared negra','Serhou Guirassy con los ojos cerrados sobre fondo negro','Serhou Guirassy con chaqueta negra y camiseta blanca, plano de cuerpo entero','Serhou Guirassy de perfil sobre fondo negro','Serhou Guirassy de frente, con los ojos cerrados, sobre fondo negro','Serhou Guirassy de cuerpo entero delante de una pared negra en el estudio fotográfico','Serhou Guirassy sonríe sobre fondo negro','Serhou Guirassy con las manos en los bolsillos de la chaqueta sobre fondo negro','Serhou Guirassy de pie, de lado junto a una pared negra, mira a la cámara'],
  film=['carrusel de imágenes','Fotos de Semi Djebbi','Imagen anterior','Imagen siguiente']),
}
TAGS=[('Bundesliga','bundesliga'),('Borussia Dortmund','borussia-dortmund')]
FILM=[('film-blick-seite',1000,1500,0),('film-augen-zu',1000,1500,2),('film-wand-seitlich',1000,1500,1),('film-laecheln',1000,1500,7),('film-frontal',1000,1500,8),('film-profil',1000,1500,4),('film-wand-ganzkoerper',1000,1500,9)]
def para(t,i,l):
    h=E(t)
    if i==6:
        for name,slug in TAGS:
            k=h.find(name); assert k>=0
            h=h[:k]+'<a class="os003-tag" href="%s%s">%s</a>'%(L[l]['tagbase'],slug,name)+h[k+len(name):]
    return '<p class="os003-p"%s>%s</p>'%('' if i==0 else ' data-os003-drift',h)
def col(a,b,l): return '<div class="os003-col">\n'+'\n'.join(para(T[l]['body'][i],i,l) for i in range(a,b+1) if i not in SKIP)+'\n</div>\n'
def pq(t): return '<figure class="os003-pq" aria-hidden="true"><p>%s</p></figure>\n'%E(t)
def build(l):
    c=L[l]; h1=T[l]['h1']; ti=h1.split(': ',1)[1]; ti=ti[0].upper()+ti[1:]
    o='<article class="os003" data-os003 data-theme="dark" lang="%s">\n'%l
    o+='<section class="os003-hero" aria-label="OFF SCRIPT 003 · Serhou Guirassy">\n<div class="os003-hero__stage">\n'
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__w" src="%s" width="2212" height="1472" alt="%s" fetchpriority="high" decoding="async"></picture>\n'%(PORT,GIF,u('hero-desktop-v5'),EA(c['hero']))
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__w os003-hero__wcut" src="%s" width="2212" height="1472" alt="" aria-hidden="true" decoding="async"></picture>\n'%(PORT,GIF,u('hero-desktop-kopf-v10'))
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__photo" src="%s" width="976" height="1468" alt="%s" fetchpriority="high" decoding="async"></picture>\n'%(LAND,GIF,u('hero-mobil-v5'),EA(c['hero']))
    o+='<picture><source media="%s" srcset="%s"><img class="os003-hero__photo os003-hero__cut" src="%s" width="976" height="1468" alt="" aria-hidden="true" decoding="async"></picture>\n'%(LAND,GIF,u('hero-mobil-kopf-v6'))
    o+='<img class="os003-hero__logo os003-fx" src="%s" width="5537" height="1243" alt="" aria-hidden="true">\n'%LOGO
    o+='<p class="os003-hero__name os003-fx" aria-label="Serhou Guirassy"><span class="os003-hero__first" aria-hidden="true">Serhou</span><span class="os003-hero__last" aria-hidden="true">Guirassy</span></p>\n'
    o+='</div>\n</section>\n'
    o+='<header class="os003-head"><h1 class="os003-title">%s</h1>\n<p class="os003-teaser">%s</p></header>\n'%(E(ti),E(T[l]['teaser']))
    o+=col(0,2,l)+pq(c['pq'][0])+col(3,4,l)
    f=c['film']
    o+='<div class="os003-film" role="region" aria-roledescription="%s" aria-label="%s"><div class="os003-film__track">'%(EA(f[0]),EA(f[1]))
    o+=''.join('<img src="%s" width="%d" height="%d" alt="%s" draggable="false" decoding="async">'%(u(n),w,h,EA(c['alt'][a])) for n,w,h,a in FILM)
    o+='</div><button class="os003-film__btn os003-film__btn--prev" type="button" aria-label="%s"><svg viewBox="0 0 10 10" aria-hidden="true" focusable="false"><path d="M8 0v10L1 5z"/></svg></button><button class="os003-film__btn os003-film__btn--next" type="button" aria-label="%s"><svg viewBox="0 0 10 10" aria-hidden="true" focusable="false"><path d="M2 0v10l7-5z"/></svg></button></div>\n'%(EA(f[2]),EA(f[3]))
    o+=col(5,5,l)+pq(c['pq'][1])+col(6,21,l)
    cr=c['cr']
    it=lambda r,n,h,ext:'<li class="os003-credits__item"><span class="os003-credits__role">%s</span> <a class="os003-credits__link" href="%s"%s>%s</a></li>'%(E(r),h,' target="_blank" rel="noopener noreferrer"' if ext else '',n)
    o+='<footer class="os003-credits" aria-labelledby="os003-credits-h">\n<hr class="os003-credits__rule">\n<h2 class="os003-credits__h" id="os003-credits-h">%s</h2>\n<div class="os003-credits__list">\n'%cr[0]
    o+='<ul class="os003-credits__line">'+it(cr[1],'Adrian Kühnel',c['author'],0)+it(cr[2],'Marco Michalzik','https://www.instagram.com/easypeasy/',1)+'</ul>\n'
    o+='<ul class="os003-credits__line">'+it(cr[3],'Semi Djebbi','https://www.instagram.com/semidje/',1)+it(cr[4],'Furkan Göktekin','https://www.instagram.com/fffurky/',1)+'</ul>\n'
    o+='<ul class="os003-credits__line">'+it(cr[5],'Katja Ametsin','https://www.instagram.com/kaetsin/',1)+'<li class="os003-credits__item"><span class="os003-credits__role">%s</span> adidas</li>'%E(cr[6])+'</ul>\n</div>\n</footer>\n'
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
