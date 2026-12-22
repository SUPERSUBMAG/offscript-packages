(function(){"use strict";
var A=document.querySelector("article.os004");if(!A||A.__os004)return;A.__os004=1;
var RM=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
/* Wärmebild-Schrift: pro Element eigener Filter (Unschärfe nach Schriftgröße), Hitzepunkt folgt Maus/Finger */
var base=A.querySelector("#os004-thT");
var TH=[];function size(o){var fs=parseFloat(getComputedStyle(o.el).fontSize)||60,k=fs<70?.62:1,f=o.f;
  f.querySelector("[data-k=g1]").setAttribute("stdDeviation",(fs*.10*k).toFixed(1));
  f.querySelector("[data-k=g2]").setAttribute("stdDeviation",(fs*(fs<70?.006:.016)).toFixed(1));
  f.querySelector("[data-k=dm]").setAttribute("scale",(fs*.03*k).toFixed(1));
  f.querySelector("[data-k=cb]").setAttribute("stdDeviation",(fs*.18).toFixed(1));f.querySelector("[data-k=mk]").setAttribute("stdDeviation",(fs*.14).toFixed(1))}
function heat(el,i){var f=base.cloneNode(true);f.id="os004-thT"+i;var o={el:el,f:f};TH.push(o);size(o);
  if(RM)[].forEach.call(f.querySelectorAll("animate"),function(a){a.remove()});
  base.parentNode.appendChild(f);el.style.filter="url(#os004-thT"+i+")";
  /* Hitze als Hintergrund-Verlauf im Element selbst (kein eigenes Kind-Element): iOS Safari verwirft SVG-Filter, sobald ein Kind eine eigene Ebene bekommt */
  var tx=0,ty=0,x=0,y=0,a=0,ta=0,run=false;
  /* Kugel läuft frei im ganzen Hero / Titelbereich / Pull-Quote-Block; sichtbar nur auf der Schrift.
     Stärke und Größe hängen vom Abstand zur Schrift ab: Wer die Schrift verlässt, sieht die Kugel sich zusammenziehen. */
  var Z=el.closest(".os004-hero")||el.closest(".os004-pq")||el.closest(".os004-head")||el;
  function loop(){x+=(tx-x)*.22;y+=(ty-y)*.22;a+=(ta-a)*(ta>a?.16:.08);
    el.style.setProperty("--hx",x.toFixed(1)+"px");el.style.setProperty("--hy",y.toFixed(1)+"px");el.style.setProperty("--ha",a.toFixed(3));el.style.setProperty("--hs",(.3+.7*Math.min(1,a/.95)).toFixed(3));
    if(Math.abs(ta-a)>.004||Math.abs(tx-x)>.5||Math.abs(ty-y)>.5)requestAnimationFrame(loop);else run=false}
  function go(){if(!run){run=true;requestAnimationFrame(loop)}}
  function at(cx,cy,mx){var r=el.getBoundingClientRect(),cs=getComputedStyle(el),fs=parseFloat(cs.fontSize)||60,
      pl=parseFloat(cs.paddingLeft)||0,pr=parseFloat(cs.paddingRight)||0,pt=parseFloat(cs.paddingTop)||0,pb=parseFloat(cs.paddingBottom)||0;
    tx=cx-r.left;ty=cy-r.top;
    var dx=Math.max(r.left+pl-cx,0,cx-(r.right-pr)),dy=Math.max(r.top+pt-cy,0,cy-(r.bottom-pb)),d=Math.sqrt(dx*dx+dy*dy);
    ta=mx*Math.max(0,Math.min(1,1-(d-.15*fs)/(1.1*fs)))}
  function inZ(cx,cy){var r=Z.getBoundingClientRect();return cx>=r.left&&cy>=r.top&&cx<=r.right&&cy<=r.bottom}
  Z.addEventListener("pointerenter",function(e){at(e.clientX,e.clientY,.95);x=tx;y=ty;go()});
  Z.addEventListener("pointermove",function(e){at(e.clientX,e.clientY,.95);if(a<.03){x=tx;y=ty}go()});
  Z.addEventListener("pointerleave",function(){ta=0;go()});
  Z.addEventListener("pointerdown",function(e){at(e.clientX,e.clientY,1);if(a<.03){x=tx;y=ty}go();if(e.pointerType!=="mouse")setTimeout(function(){ta=0;go()},900)});
  /* Daumen: auch beim Wischen (Scrollen bricht Pointer-Events ab, Touch-Events laufen weiter) */
  var tt=0;function hot(e){var t=e.touches&&e.touches[0];if(!t)return;if(!inZ(t.clientX,t.clientY)){ta=0;go();return}at(t.clientX,t.clientY,1);if(a<.03){x=tx;y=ty}go();clearTimeout(tt);tt=setTimeout(function(){ta=0;go()},700)}
  Z.addEventListener("touchstart",hot,{passive:true});Z.addEventListener("touchmove",hot,{passive:true});
  Z.addEventListener("touchend",function(){clearTimeout(tt);tt=setTimeout(function(){ta=0;go()},500)},{passive:true})}
/* Logo scrollt mit und stoppt vor dem Schriftzug (wie OS001–OS003) */
var HERO=A.querySelector(".os004-hero"),LOGO=A.querySelector(".os004-hero__logo"),NM=A.querySelector(".os004-hero__name"),LG=null;
function measureLogo(){if(!LOGO)return;LOGO.style.translate="";var lr=LOGO.getBoundingClientRect(),nt=Infinity;
  [].forEach.call(NM.querySelectorAll(".os004-hero__first,.os004-hero__last"),function(t){var r=t.getBoundingClientRect(),cs=getComputedStyle(t),pt=parseFloat(cs.paddingTop)||0,pl=parseFloat(cs.paddingLeft)||0,ih=r.height-pt-(parseFloat(cs.paddingBottom)||0);if(ih>0&&r.left+pl<lr.right&&r.right-pl>lr.left)nt=Math.min(nt,r.top+pt+ih*.12)});
  if(!isFinite(nt)){LG=null;return}var W=HERO.clientWidth;LG={max:Math.max(0,nt-lr.bottom-Math.max(18,W*.02)),s:Math.max(8,W*.015),last:null}}
function runLogo(){if(RM||!LG)return;var y=Math.max(0,window.pageYOffset||0),m=LG.max,v=0;
  if(y>0&&m>0){v=m-LG.s*Math.log(1+Math.exp((m-1.2*y)/LG.s));v=Math.max(0,Math.min(m,v))}
  var t="0 "+v.toFixed(1)+"px";if(t!==LG.last){LOGO.style.translate=t;LG.last=t}}
/* Absatz-Drift wie OS002/OS003 (k .15, Sicherheitsfaktor .35, kein Überlappen) */
var DR={k:.15,safety:.35,pad:48},drift=[];
function docTop(e){return e.getBoundingClientRect().top+(window.pageYOffset||0)}
function setupDrift(){drift=[].slice.call(A.querySelectorAll(".os004-col > .os004-p[data-os004-drift]")).map(function(e){e.style.transform="";return {el:e,top:docTop(e),h:e.offsetHeight}});
  var vh=innerHeight,k=DR.k;for(var i=0;i<drift.length-1;i++){var a=drift[i],b=drift[i+1];var gp=b.top-(a.top+a.h),d=b.top-a.top,h=Math.max(a.h,b.h);if(gp>0)k=Math.min(k,DR.safety*gp*(vh+h)/(2*h*d))}
  drift.forEach(function(d){d.amp=Math.min(Math.max(0,k)*d.h,DR.pad*.8);var pv=d.el.previousElementSibling;if(pv&&!pv.hasAttribute("data-os004-drift")){var gp=d.top-(docTop(pv)+pv.offsetHeight);if(gp>0)d.amp=Math.min(d.amp,DR.safety*gp)}})}
function runDrift(){if(RM)return;var y=window.pageYOffset||0,vh=innerHeight;drift.forEach(function(d){var top=d.top-y;if(top>vh+50||top+d.h<-50)return;var p=Math.max(0,Math.min(1,(vh-top)/(vh+d.h)));d.el.style.transform="translate3d(0,"+(d.amp*(2*p-1)).toFixed(2)+"px,0)"})}
/* Bildpaare: linkes Bild driftet weich gegen das rechte */
var pairs=[].map.call(A.querySelectorAll(".os004-pair"),function(f){return {f:f,d:f.querySelector(".os004-pair__drift"),b:f.querySelectorAll(".os004-pair__i")[1],s:f.querySelector(".os004-pair__stage"),y:null,mode:""}});
function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}
function runPairs(){if(RM)return;var vh=innerHeight,small=innerWidth<768;pairs.forEach(function(o){var r=o.f.getBoundingClientRect();if(r.bottom<-vh||r.top>vh*2)return;
  if(small){/* Kartenstapel */if(o.mode!=="s"){o.mode="s";o.y=null}
    var sh=o.s.offsetHeight,top=parseFloat(getComputedStyle(o.s).top)||0,p=Math.min(1,Math.max(0,(top-r.top)/Math.max(1,r.height-sh))),q=ease(Math.min(1,Math.max(0,(p-.1)/.7)));
    o.d.style.transform="translate3d(0,"+(-125*q).toFixed(2)+"%,0) rotate("+(-7*q).toFixed(2)+"deg)";
    o.b.style.transform="scale("+(.92+.08*q).toFixed(4)+") translateY("+(14*(1-q)).toFixed(1)+"px)";return}
  if(o.mode!=="d"){o.mode="d";o.b.style.transform=""}
  var p=Math.min(1,Math.max(0,(vh-r.top)/(vh+r.height))),am=o.d.offsetHeight*.24,t=-am+2*am*p;o.y=o.y===null?t:o.y+(t-o.y)*.1;o.d.style.transform="translate3d(0,"+o.y.toFixed(1)+"px,0)"})}
function frame(){runLogo();runDrift();runPairs();requestAnimationFrame(frame)}
var rto;addEventListener("resize",function(){clearTimeout(rto);rto=setTimeout(function(){TH.forEach(size);measureLogo();setupDrift()},120)});
addEventListener("load",function(){measureLogo();setupDrift()});
if(window.ResizeObserver){var lastH=0;new ResizeObserver(function(){var h=A.offsetHeight;if(Math.abs(h-lastH)<2)return;lastH=h;setupDrift()}).observe(A)}
/* Wärmebild sofort anwenden (nicht erst nach dem Laden der Schrift), sonst ist die Schrift kurz rot */
[].forEach.call(A.querySelectorAll(".os004-th"),heat);A.classList.add("os004-th-on");
var started=false;function start(){if(started)return;started=true;TH.forEach(size);measureLogo();setupDrift();A.classList.add("is-ready");requestAnimationFrame(frame)}
(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(start);setTimeout(start,1500);
})();
window.__OSPROG__=window.__OSPROG__||{start:".os004-hero",end:"article.os004"};
(function(){"use strict";var C=window.__OSPROG__;if(!C||window.__osProgBooted)return;window.__osProgBooted=1;var bar=null,ticking=false,ink=null;function nav(){return document.querySelector(".nav-section")}function ensure(n){if(bar&&n.contains(bar))return bar;var w=n.querySelector(".os-progress");if(!w){w=document.createElement("div");w.className="os-progress";w.setAttribute("aria-hidden","true");w.innerHTML='<div class="os-progress__bar"></div>';n.appendChild(w);if(getComputedStyle(n).position==="static")n.style.position="relative"}bar=w.firstChild;return bar}function last(sel){var l=document.querySelectorAll(sel);return l.length?l[l.length-1]:null}function update(){ticking=false;var n=nav(),s=document.querySelector(C.start),e=last(C.end);if(!n||!s||!e)return;var b=ensure(n),y=window.pageYOffset||document.documentElement.scrollTop||0,vh=window.innerHeight||1;var start=s.getBoundingClientRect().top+y,endB=e.getBoundingClientRect().bottom+y,end=endB-vh;if(end<=start+10)end=endB;var p=Math.max(0,Math.min(1,(y-start)/Math.max(1,end-start)));b.style.width=(p*100).toFixed(3)+"%";if(C.fill){var f=C.fill(ink);if(f!==ink){ink=f;b.style.backgroundColor=f}}}function req(){if(!ticking){ticking=true;requestAnimationFrame(update)}}function boot(){update();window.addEventListener("scroll",req,{passive:true});window.addEventListener("resize",req);setTimeout(update,200);setTimeout(update,800);window.addEventListener("load",(function(){setTimeout(update,50);setTimeout(update,300);setTimeout(update,900)}))}if(document.readyState!=="loading")boot();else document.addEventListener("DOMContentLoaded",boot)})();
