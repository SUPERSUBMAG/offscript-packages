(function(){"use strict";
var A=document.querySelector("article.os003[data-os003]");if(!A||A.__os003)return;A.__os003=1;
var RM=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
var STAGE=A.querySelector(".os003-hero__stage"),NAME=A.querySelector(".os003-hero__name"),LOGO=A.querySelector(".os003-hero__logo");
/* SVG-Filter für die Einblendung (nur Hero: Name + Logo) */
var NS="http://www.w3.org/2000/svg",svg=document.createElementNS(NS,"svg");svg.setAttribute("class","os003-defs");svg.setAttribute("width","0");svg.setAttribute("height","0");svg.setAttribute("aria-hidden","true");svg.setAttribute("focusable","false");svg.style.position="absolute";
var defs=document.createElementNS(NS,"defs");svg.appendChild(defs);A.appendChild(svg);var uid=0;
function mkFilter(){var id="os003-f"+(uid++),f=document.createElementNS(NS,"filter");f.setAttribute("id",id);f.setAttribute("x","-20%");f.setAttribute("y","-40%");f.setAttribute("width","140%");f.setAttribute("height","180%");
  var t=document.createElementNS(NS,"feTurbulence");t.setAttribute("type","fractalNoise");t.setAttribute("baseFrequency","0.012 0.02");t.setAttribute("numOctaves","2");t.setAttribute("seed",String(3+uid));t.setAttribute("result","n");
  var d=document.createElementNS(NS,"feDisplacementMap");d.setAttribute("in","SourceGraphic");d.setAttribute("in2","n");d.setAttribute("scale","0");d.setAttribute("xChannelSelector","R");d.setAttribute("yChannelSelector","G");
  f.appendChild(t);f.appendChild(d);defs.appendChild(f);return {id:id,t:t,d:d}}
var P={dur:1100,blur:.16,disp:.3};
function ease(x){return 1-Math.pow(1-x,3)}
function apply(o,p,time){var e=o.el,fs=o.img?e.getBoundingClientRect().height*.75:parseFloat(getComputedStyle(e).fontSize);
  if(p>=1||RM){e.style.filter="";e.style.textShadow="";e.style.color="";o.done=true;return}
  o.done=false;var r=1-ease(p);
  var wob=Math.sin(time/140)*.0025;o.f.t.setAttribute("baseFrequency",(0.012+wob)+" "+(0.02-wob));
  o.f.d.setAttribute("scale",(P.disp*fs*r).toFixed(2));
  var g=(0.35*fs*r);
  if(o.img){e.style.filter="url(#"+o.f.id+") blur("+(P.blur*fs*r*r).toFixed(2)+"px) drop-shadow(0 0 "+g.toFixed(1)+"px rgba(234,140,160,"+(0.9*r).toFixed(2)+")) brightness("+(1+0.25*r).toFixed(2)+")";return}
  e.style.filter="url(#"+o.f.id+") blur("+(P.blur*fs*r*r).toFixed(2)+"px)";
  e.style.textShadow="0 0 "+(g*.5).toFixed(1)+"px rgba(255,240,243,"+Math.min(1,1.3*r).toFixed(2)+"), 0 0 "+g.toFixed(1)+"px rgba(240,120,150,"+Math.min(1,1.2*r).toFixed(2)+"), 0 0 "+(g*2.4).toFixed(1)+"px rgba(234,150,170,"+(0.7*r).toFixed(2)+")";
  e.style.color=r>.35?"var(--os003-hot)":""}
/* Logo scrollt mit nach unten (wie OS001/OS002) und stoppt vor dem Schriftzug */
var LG=null;
function measureLogo(){LOGO.style.translate="";var lr=LOGO.getBoundingClientRect(),nt=Infinity;[].forEach.call(NAME.querySelectorAll(".l"),function(l){var r=l.getBoundingClientRect();if(r.height)nt=Math.min(nt,r.top)});
  if(!isFinite(nt)){LG=null;return}var W=STAGE.clientWidth;LG={max:Math.max(0,nt-lr.bottom-Math.max(18,W*.02)),s:Math.max(8,W*.015),last:null}}
function runLogo(){if(RM||!LG)return;var y=Math.max(0,window.pageYOffset||0),m=LG.max,v=0;
  if(y>0&&m>0){v=m-LG.s*Math.log(1+Math.exp((m-1.2*y)/LG.s));v=Math.max(0,Math.min(m,v))}
  var t="0 "+v.toFixed(1)+"px";if(t!==LG.last){LOGO.style.translate=t;LG.last=t}}
var hero={el:NAME,f:mkFilter(),t0:0,done:false},logo={el:LOGO,f:mkFilter(),img:true,done:false};

/* Schriftzug: Desktop seitlich um die Person (Silhouette), sonst zentriert zweizeilig */
var JIT=[[-.06,-5],[.05,4],[-.03,-3],[.07,6],[-.05,-4],[.04,3],[-.07,-6],[.03,5]];
var SIL={"w": 2212, "h": 1472, "step": 8, "l": [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1092, 1075, 1061, 1045, 1032, 1025, 1018, 1013, 1008, 1006, 1003, 1002, 1002, 1002, 1003, 1004, 988, 986, 986, 987, 987, 990, 992, 995, 998, 1008, 1014, 1014, 1015, 1016, 1017, 999, 1001, 1007, 989, 974, 966, 959, 950, 936, 908, 892, 876, 861, 849, 838, 831, 824, 817, 810, 805, 801, 797, 795, 793, 790, 788, 786, 784, 783, 782, 780, 779, 779, 778, 777, 776, 773, 771, 770, 770, 769, 768, 768, 766, 766, 764, 763, 763, 763, 762, 762, 761, 761, 761, 760, 759, 758, 758, 756, 754, 751, 750, 749, 749, 748, 749, 748, 748, 748, 749, 750, 750, 750, 751, 752, 753, 754, 756, 756, 758, 759, 761, 762, 764, 765, 767, 769, 771, 772, 774, 776, 778, 780, 781, 784, 785, 787, 789, 790, 791, 792, 793, 792], "r": [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1129, 1144, 1155, 1164, 1170, 1175, 1179, 1181, 1182, 1183, 1185, 1185, 1185, 1185, 1185, 1185, 1186, 1190, 1191, 1191, 1191, 1190, 1189, 1187, 1186, 1185, 1183, 1182, 1179, 1174, 1171, 1166, 1161, 1158, 1157, 1155, 1155, 1165, 1170, 1173, 1175, 1180, 1194, 1212, 1230, 1246, 1258, 1267, 1277, 1286, 1294, 1300, 1305, 1310, 1315, 1319, 1322, 1323, 1324, 1325, 1325, 1325, 1326, 1326, 1326, 1326, 1326, 1326, 1326, 1326, 1325, 1325, 1324, 1323, 1322, 1321, 1321, 1320, 1319, 1319, 1318, 1318, 1317, 1317, 1317, 1316, 1316, 1317, 1317, 1318, 1318, 1318, 1318, 1318, 1319, 1319, 1319, 1319, 1320, 1320, 1319, 1320, 1320, 1321, 1321, 1321, 1321, 1322, 1322, 1323, 1323, 1324, 1325, 1327, 1328, 1330, 1332, 1335, 1337, 1340, 1341, 1343, 1344, 1345, 1346, 1347, 1348, 1349, 1349, 1348, 1348, 1347, 1347, 1347]};
function splitLetters(){NAME.querySelectorAll("span.os003-hero__first,span.os003-hero__last").forEach(function(w,wi){if(w.querySelector(".l"))return;var t=w.textContent;w.innerHTML=t.split("").map(function(c,i){var j=JIT[(i+wi*3)%JIT.length];return '<span class="l" style="--dy:'+j[0]+'em;--r:'+j[1]+'deg">'+c+'</span>'}).join("")})}
function layoutName(){LOGO.style.translate="";if(LG)LG.last=null;splitLetters();var H=STAGE.clientHeight,W=STAGE.clientWidth;
  var f=NAME.querySelector(".os003-hero__first"),g=NAME.querySelector(".os003-hero__last");
  var ls=[].slice.call(NAME.querySelectorAll(".l"));
  ls.forEach(function(l){l.style.removeProperty("--lx");l.style.removeProperty("--ly");l.style.transform="none"});
  NAME.classList.remove("is-scatter","is-center");NAME.style.fontSize="";
  var wideImg=STAGE.querySelector(".os003-hero__w:not(.os003-hero__wcut)");var wideOn=wideImg&&getComputedStyle(wideImg).display!=="none";
  var hr=STAGE.getBoundingClientRect(),lr=LOGO.getBoundingClientRect(),lb=lr.bottom-hr.top;
  var margin=Math.max(24,W*.03),gap=Math.max(14,W*.012);
  NAME.style.fontSize="100px";
  function wsOf(word){return [].slice.call(word.querySelectorAll(".l")).map(function(l){return l.getBoundingClientRect().width/100})}
  var wf=wsOf(f),wg=wsOf(g),capH=.74,track=.03;
  function sum(a){return a.reduce(function(x,y){return x+y},0)}
  var placed=null;
  if(wideOn&&W>=1200&&W/H>=1.45&&wideImg.naturalWidth){
    var ir=wideImg.getBoundingClientRect(),k=ir.width/SIL.w,it=ir.top-hr.top;
    var ext=function(y0,y1){var lo=1e9,hi=-1e9;for(var y=y0;y<=y1;y+=4){var iy=Math.floor((y-it)/k/SIL.step);if(iy<0||iy>=SIL.l.length)continue;if(SIL.l[iy]<0)continue;lo=Math.min(lo,SIL.l[iy]*k);hi=Math.max(hi,SIL.r[iy]*k)}return lo>hi?null:[lo,hi]};
    var fitLeft=function(fs,y){var bot=y+fs*capH*1.18;if(bot>H-margin)return null;var e=ext(y,bot);var edge=e?e[0]-gap:W/2;var tw=sum(wf)*fs+track*fs*(wf.length-1);return edge-tw>=margin?{x:edge-tw}:null};
    var fitRight=function(fs,y){var bot=y+fs*capH*1.18;if(bot>H-margin)return null;var e=ext(y,bot);var edge=e?e[1]+gap:W/2;var tw=sum(wg)*fs+track*fs*(wg.length-1);return edge+tw<=W-margin?{x:edge}:null};
    var maxFs=Math.min(H*.17,W*.11),minFs=Math.max(48,H*.06);
    for(var fs=maxFs;fs>=minFs&&!placed;fs-=2){var best=null,minY=lb+Math.max(H*.12,70);
      for(var yl=minY;yl<H*.8;yl+=6){var A1=fitLeft(fs,yl);if(!A1)continue;
        for(var yr=yl+H*.06;yr<Math.min(H-margin,H*.66);yr+=6){var B1=fitRight(fs,yr);if(!B1)continue;
          var score=Math.abs(yl-H*.5)+Math.abs(yr-H*.6);if(!best||score<best.s)best={s:score,fs:fs,yl:yl,yr:yr,xl:A1.x,xr:B1.x}}}
      if(best)placed=best}}
  if(placed){NAME.classList.add("is-scatter");var fz=placed.fs;NAME.style.fontSize=fz+"px";
    var put=function(word,ws,x,y){[].slice.call(word.querySelectorAll(".l")).forEach(function(l,i){l.style.setProperty("--lx",x+"px");l.style.setProperty("--ly",(y-fz*.12)+"px");x+=ws[i]*fz+track*fz})};
    put(f,wf,placed.xl,placed.yl);put(g,wg,placed.xr,placed.yr)}
  else{NAME.classList.add("is-center");NAME.style.fontSize=Math.min(W*.86/(sum(wg)+track*(wg.length-1)),H*.13)+"px"}
  ls.forEach(function(l){l.style.transform=""})}

/* Drift wie OS002 (k .15, Sicherheitsfaktor .35, kein Überlappen) */
var DR={k:.15,safety:.35,pad:48},drift=[];
function docTop(e){return e.getBoundingClientRect().top+(window.pageYOffset||0)}
function setupDrift(){drift=[].slice.call(A.querySelectorAll(".os003-col > .os003-p[data-os003-drift]")).map(function(e){e.style.transform="";return {el:e,top:docTop(e),h:e.offsetHeight}});
  var vh=innerHeight,k=DR.k;for(var i=0;i<drift.length-1;i++){var a=drift[i],b=drift[i+1];var gp=b.top-(a.top+a.h),d=b.top-a.top,h=Math.max(a.h,b.h);if(gp>0)k=Math.min(k,DR.safety*gp*(vh+h)/(2*h*d))}
  drift.forEach(function(d){d.amp=Math.min(Math.max(0,k)*d.h,DR.pad*.8);
    var pv=d.el.previousElementSibling;if(pv&&!pv.hasAttribute("data-os003-drift")){var gp=d.top-(docTop(pv)+pv.offsetHeight);if(gp>0)d.amp=Math.min(d.amp,DR.safety*gp)}})}
function runDrift(){if(RM)return;var y=window.pageYOffset||0,vh=innerHeight;drift.forEach(function(d){var top=d.top-y;if(top>vh+50||top+d.h<-50)return;var p=Math.max(0,Math.min(1,(vh-top)/(vh+d.h)));d.el.style.transform="translate3d(0,"+(d.amp*(2*p-1)).toFixed(2)+"px,0)"})}

/* Filmstreifen: Auto-Lauf 22 px/s, ziehen mit Schwung, Pfeile springen ein Bild */
var FILM={speed:22},films=[].map.call(A.querySelectorAll(".os003-film"),function(el){var tr=el.querySelector(".os003-film__track"),base=[].slice.call(tr.children);
  var f={el:el,tr:tr,x:0,set:0,drag:null,jump:null,fling:0,base:base};
  f.measure=function(){f.set=base.reduce(function(a,i){return a+i.getBoundingClientRect().width+8},0);var n=0;
    while(tr.scrollWidth<f.set+el.clientWidth*2&&f.set>0&&n++<8){base.forEach(function(i){var c=i.cloneNode(true);c.alt="";c.setAttribute("aria-hidden","true");c.removeAttribute("loading");tr.appendChild(c)})}};
  el.addEventListener("pointerdown",function(e){if(e.target.closest("button"))return;f.drag={x0:e.clientX,p:f.x,v:0,t:performance.now()};f.jump=null;el.classList.add("is-drag");try{el.setPointerCapture(e.pointerId)}catch(_){}});
  el.addEventListener("pointermove",function(e){if(!f.drag)return;var nx=f.drag.p+(e.clientX-f.drag.x0),now=performance.now();f.drag.v=(nx-f.x)/Math.max(1,now-f.drag.t)*1000;f.drag.t=now;f.x=nx});
  function up(){if(!f.drag)return;f.fling=f.drag.v;f.drag=null;el.classList.remove("is-drag")}
  el.addEventListener("pointerup",up);el.addEventListener("pointercancel",up);
  function step(dir){var w=base[0].getBoundingClientRect().width+8;f.jump={from:f.x,to:f.x-dir*w,t0:performance.now(),d:520}}
  el.querySelector(".os003-film__btn--prev").addEventListener("click",function(){step(-1)});el.querySelector(".os003-film__btn--next").addEventListener("click",function(){step(1)});
  base.forEach(function(i){if(!i.complete)i.addEventListener("load",f.measure,{once:true})});f.measure();return f});
var lastT=0;
function runFilm(now){var dt=lastT?Math.min(.05,(now-lastT)/1000):0;lastT=now;
  films.forEach(function(f){if(!f.set)return;var r=f.el.getBoundingClientRect();if(r.bottom<-50||r.top>innerHeight+50)return;
    if(f.jump){var p=Math.min(1,(now-f.jump.t0)/f.jump.d),e=1-Math.pow(1-p,3);f.x=f.jump.from+(f.jump.to-f.jump.from)*e;if(p>=1)f.jump=null}
    else if(!f.drag){if(f.fling){f.x+=f.fling*dt;f.fling*=Math.pow(.04,dt);if(Math.abs(f.fling)<5)f.fling=0}if(!RM)f.x-=FILM.speed*dt}
    if(f.x<=-f.set){f.x+=f.set;if(f.jump){f.jump.from+=f.set;f.jump.to+=f.set}if(f.drag)f.drag.p+=f.set}
    if(f.x>0){f.x-=f.set;if(f.jump){f.jump.from-=f.set;f.jump.to-=f.set}if(f.drag)f.drag.p-=f.set}
    f.tr.style.transform="translate3d("+f.x.toFixed(2)+"px,0,0)"})}

/* Pull-Quotes: Buchstabe für Buchstabe, scrollgekoppelt ab Bildschirmmitte */
function esc(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;")}
var pqs=[].map.call(A.querySelectorAll(".os003-pq p"),function(p,qi){var t=p.textContent,ci=0;
  p.innerHTML=t.split(" ").map(function(w){return '<span class="mk"><span class="w">'+Array.from(w).map(function(ch){var j=JIT[(ci++ +qi*3)%JIT.length];return '<span class="c" style="--jy:'+j[0]+'em;--jr:'+j[1]+'deg">'+esc(ch)+'</span>'}).join("")+'</span></span>'}).join(" ");
  return {el:p.parentNode,cs:[].slice.call(p.querySelectorAll(".c"))}});
function runPQ(){var vh=innerHeight;pqs.forEach(function(q){var r=q.el.getBoundingClientRect();if(r.bottom<-vh||r.top>vh*1.2)return;
  var c=r.top+r.height/2,p=Math.max(0,Math.min(1,(vh*.92-c)/(vh*.42)));if(RM)p=1;var k=q.cs.length;
  q.cs.forEach(function(ch,i){ch.style.setProperty("--o",Math.max(0,Math.min(1,p*(k+1.5)-i)).toFixed(3))})})}

function frame(now){if(!hero.done||!logo.done){var p=Math.min(1,(now-hero.t0)/P.dur);if((window.pageYOffset||0)>innerHeight*.3)p=1;apply(hero,p,now);apply(logo,Math.min(1,p*1.15),now)}
  runLogo();runDrift();runFilm(now);runPQ();requestAnimationFrame(frame)}
var rto;addEventListener("resize",function(){clearTimeout(rto);rto=setTimeout(function(){layoutName();measureLogo();setupDrift();films.forEach(function(f){f.measure()})},80)});
addEventListener("load",function(){setupDrift();films.forEach(function(f){f.measure()})});
if(window.ResizeObserver){var lastH=0;new ResizeObserver(function(){var h=A.offsetHeight;if(Math.abs(h-lastH)<2)return;lastH=h;setupDrift()}).observe(A)}
hero.done=logo.done=true;
var wimg=STAGE.querySelector(".os003-hero__w:not(.os003-hero__wcut)");if(wimg&&!wimg.complete)wimg.addEventListener("load",function(){layoutName();measureLogo()},{once:true});
var started=false;function start(){if(started)return;started=true;layoutName();measureLogo();setupDrift();A.classList.add("is-ready");hero.t0=performance.now();requestAnimationFrame(frame)}
(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(start);setTimeout(start,1500);
})();
window.__OSPROG__=window.__OSPROG__||{start:".os003-hero",end:"article.os003"};
(function(){"use strict";var C=window.__OSPROG__;if(!C||window.__osProgBooted)return;window.__osProgBooted=1;var bar=null,ticking=false,ink=null;function nav(){return document.querySelector(".nav-section")}function ensure(n){if(bar&&n.contains(bar))return bar;var w=n.querySelector(".os-progress");if(!w){w=document.createElement("div");w.className="os-progress";w.setAttribute("aria-hidden","true");w.innerHTML='<div class="os-progress__bar"></div>';n.appendChild(w);if(getComputedStyle(n).position==="static")n.style.position="relative"}bar=w.firstChild;return bar}function last(sel){var l=document.querySelectorAll(sel);return l.length?l[l.length-1]:null}function update(){ticking=false;var n=nav(),s=document.querySelector(C.start),e=last(C.end);if(!n||!s||!e)return;var b=ensure(n),y=window.pageYOffset||document.documentElement.scrollTop||0,vh=window.innerHeight||1;var start=s.getBoundingClientRect().top+y,endB=e.getBoundingClientRect().bottom+y,end=endB-vh;if(end<=start+10)end=endB;var p=Math.max(0,Math.min(1,(y-start)/Math.max(1,end-start)));b.style.width=(p*100).toFixed(3)+"%";if(C.fill){var f=C.fill(ink);if(f!==ink){ink=f;b.style.backgroundColor=f}}}function req(){if(!ticking){ticking=true;requestAnimationFrame(update)}}function boot(){update();window.addEventListener("scroll",req,{passive:true});window.addEventListener("resize",req);setTimeout(update,200);setTimeout(update,800);window.addEventListener("load",(function(){setTimeout(update,50);setTimeout(update,300);setTimeout(update,900)}))}if(document.readyState!=="loading")boot();else document.addEventListener("DOMContentLoaded",boot)})();
