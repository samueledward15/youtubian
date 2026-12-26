// الجولة: ٩ مشاهد، وماسكوت واحد بيتنقل بينهم، ومسحة عدسة في كل نقلة
{const $=i=>document.getElementById(i),$$=(s,r=document)=>[...r.querySelectorAll(s)],ar=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]),still=matchMedia('(prefers-reduced-motion:reduce)').matches,esc=s=>s.replace(/[&<>"]/g,c=>`&#${c.charCodeAt()};`);
const scs=$$('.sc'),N=scs.length,mas=$('mas9'),ring=$('ring'),now=()=>performance.now()/1000;
let cur=-1,busy=false,auto=false,t0=0,sound=false,rq=['asm',0],timers=[];
const later=(f,ms)=>timers.push(setTimeout(f,ms));
// الخلفيات
scs.forEach(s=>{const f=s.dataset.bg;if(f=='grid')return s.classList.add('grid9');s.style.setProperty('--bgi',`url(/brand/patterns/${f}.svg)`);s.style.setProperty('--bgs',/^(print|rays)/.test(f)?'cover':{c:'620px',t:'300px',w:'1000px',s:'420px'}[f[0]])});
// الصوت: مقفول لحد ما الزائر يفتحه
let ac,bed;const buf={},load=n=>buf[n]??=fetch('/brand/sfx/'+n).then(r=>r.arrayBuffer()).then(b=>ac.decodeAudioData(b));
const hit=async n=>{if(!sound)return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=await load(n+'.wav');g.gain.value=.55;s.connect(g).connect(ac.destination);s.start()};
$('tsnd').onclick=async()=>{sound=!sound;$('tsnd').setAttribute('aria-pressed',sound);ac??=new AudioContext();if(!sound)return ac.suspend();await ac.resume();if(!bed){bed=ac.createBufferSource();const g=ac.createGain();g.gain.value=.28;bed.buffer=await load('music.mp3');bed.loop=true;bed.loopStart=.5;bed.loopEnd=56.9;bed.connect(g).connect(ac.destination);bed.start(0,.5)}};
document.addEventListener('visibilitychange',()=>ac&&sound&&(document.hidden?ac.suspend():ac.resume()));
// الماسكوت
const [ra,rb]=mas.children,rig=ra.firstChild;rigMount(rig,'/brand/rig/');const R=reactMount(rb,'/brand/rig/','/brand/a/');
const act=n=>rq=[n,now()];const REST=['asm','bored','pointr','wow','smart','think','search','smart','win'];
function frame(){requestAnimationFrame(frame);const [n,s]=rq,t=still?99:now()-s,d=n=='asm'?2.8:REACT[n]||0,r=n!='asm'&&t<d;ra.style.visibility=r?'hidden':'';rb.style.visibility=r?'':'hidden';if(r)R(n,t);else if(n=='asm'&&t<d)rigAsm(rig,t);else rigIdle(rig,still?0:Math.max(0,t-d));
 if(auto&&!busy){const p=Math.min(1,(now()-t0)/7.5);$('pins').children[cur].firstChild.style.setProperty('--pg',p*100+'%');if(p>=1)cur<N-1?go(cur+1,1):play(false)}}
function place(jump){const b=scs[cur].querySelector('[data-m]').getBoundingClientRect(),o=scs[cur].getBoundingClientRect();mas.classList.toggle('now',!!jump);mas.style.transform=`translate(${b.left-o.left}px,${b.top-o.top}px) scale(${b.width/1080})`;if(jump){mas.offsetWidth;mas.classList.remove('now')}}
// مسحة العدسة
function wipe(a,b,x,y,done){b.style.zIndex=2;if(a)a.style.zIndex=1;b.hidden=false;if(still||!a)return done();const M=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y))+60,s=performance.now();ring.hidden=false;ring.style.left=x+'px';ring.style.top=y+'px';
 const st=ms=>{const p=Math.min(1,Math.max(0,(ms-s)/620)),q=p<.32?.16*(1-(1-p/.32)**3):.16+.84*((p-.32)/.68)**2.2,r=M*q;b.style.clipPath=`circle(${r}px at ${x}px ${y}px)`;ring.style.width=ring.style.height=2*r+'px';p<1?requestAnimationFrame(st):(b.style.clipPath='',ring.hidden=true,done())};b.style.clipPath=`circle(0 at ${x}px ${y}px)`;requestAnimationFrame(st)}
function go(i,by){i=Math.max(0,Math.min(N-1,i));if(busy||i==cur)return;if(!by&&auto)play(false);timers.forEach(clearTimeout);timers=[];const a=scs[cur],b=scs[i];busy=true;cur=i;b.classList.add('on');hit('swish');
 [...$('pins').children].forEach((p,k)=>{p.classList.toggle('was',k<=i);k==i?p.setAttribute('aria-current','step'):p.removeAttribute('aria-current');p.firstChild.style.removeProperty('--pg');p.classList.toggle('auto',auto&&k==i)});
 $('tprev').disabled=!i;$('tnext').textContent=i==N-1?'ادخل الموقع':'اللي بعده';history.replaceState(0,'',i?'#'+(i+1):location.pathname);
 wipe(a,b,innerWidth*.32,innerHeight*.46,()=>{if(a){a.hidden=true;a.classList.remove('on')}busy=false;t0=now()});place(!a);act(REST[i]);(ENTER[i]||(()=>{}))()}
const play=v=>{auto=v;t0=now();$('tplay').setAttribute('aria-pressed',v);$('pins').children[cur].classList.toggle('auto',v);if(v&&cur==N-1){auto=false;go(0);auto=true;$('tplay').setAttribute('aria-pressed',true)}};
// المشاهد
const mess=$('tmess'),clean=()=>{if(mess.classList.contains('ok'))return;mess.classList.add('ok');act('stamp');hit('thud')};
const dirty=()=>{let r=7;const n=()=>(r=r*16807%2147483647)/2147483647;mess.className='mess';mess.innerHTML=Array.from({length:24},(_,i)=>{const x=6+n()*88,y=6+n()*88;return `<i style="--i:${i};--x:${x};--y:${y};--r9:${n()*50-25}deg;--fx:${(x-50)*18}px;--fy:${(y-50)*18}px"></i>`}).join('')+['kurzgesagt','FilmGamed','veritasium'].map(a=>`<img src="/img/ch/${a}.webp" alt="">`).join('')};
$('tclean').onclick=()=>{play(false);if(mess.classList.contains('ok')){dirty();act('bored');$('tclean').textContent='نضّف الزحمة'}else{clean();$('tclean').textContent='ارجع للزحمة'}};
const hv=$$('#thive button'),say=i=>{const [n,f,w,u]=T9.ch[i];hv.forEach((b,k)=>b.setAttribute('aria-pressed',k==i));$('tsay').innerHTML=`<b><bdi>${esc(n)}</bdi></b><p>يناسبك لو ${esc(f)}.</p><a href="${u}">افتح القناة</a>`};
hv.forEach((b,i)=>b.onclick=()=>{play(false);timers.forEach(clearTimeout);say(i);act('wow');hit('pop')});
const deck=$('tdeck'),P=x=>+x.style.getPropertyValue('--p'),vsay=()=>{const d=$$('img',deck).find(x=>!P(x)).dataset;$('tvsay').innerHTML=`<b><bdi>${esc(d.t)}</bdi></b><p><bdi>${esc(d.c)}</bdi>، ${d.m}</p><a href="${esc(d.u)}">اتفرج</a>`};
const flip=()=>{const l=$$('img',deck),t=l.find(x=>!P(x));if(t.classList.contains('fly'))return;t.classList.add('fly');hit('swish');setTimeout(()=>{l.forEach(x=>x.style.setProperty('--p',(P(x)+l.length-1)%l.length));t.classList.remove('fly');vsay()},still?0:260)};
deck.onclick=()=>{play(false);timers.forEach(clearTimeout);flip()};
const norm=s=>s.toLowerCase().replace(/[\u064B-\u0652\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه'),tq=$('tq');let mine=false;
const find=()=>{const w=norm(tq.value).split(/\s+/).filter(x=>x.length>2).map(x=>x.replace(/^(ال|وال|بال)(?=..)/,'').replace(/(?<=.{4})[يك]$/,'')),r=w.length?T9.all.filter(x=>w.every(y=>norm(x[3]).includes(y))).slice(0,3):[];const h=r.map((x,i)=>`<div style="--i:${i}"><b><bdi>${esc(x[0])}</bdi></b><small>${x[1]} في ${x[2]}</small></div>`).join('')||(w.length?'<div><b>القضية دي لسه مفتوحة</b><small>دوس «دوّر» واطلبها مني</small></div>':'');if($('tfound').innerHTML!=h)$('tfound').innerHTML=h};
tq.oninput=()=>{mine=true;play(false);timers.forEach(clearTimeout);find()};
const type=(w,at)=>{[...w].forEach((_,k)=>later(()=>{if(mine)return;tq.value=w.slice(0,k+1);if(k==w.length-1){find();act('wow');hit('ding')}},at+k*110))};
const ENTER={1:()=>{dirty();$('tclean').textContent='نضّف الزحمة';if(auto)later(()=>{clean();$('tclean').textContent='ارجع للزحمة'},2800)},2:()=>{say(0);[4,8,16].forEach((k,j)=>later(()=>say(k),2600*(j+1)))},3:()=>{vsay();[1,2].forEach(k=>later(flip,2700*k))},6:()=>{mine=false;tq.value='';$('tfound').innerHTML='';type('ألماني',900);later(()=>{if(!mine){tq.value='';$('tfound').innerHTML=''}},4200);type('مرتبي',4400)}};
// التحكم
$('pins').innerHTML=scs.map((_,i)=>`<button aria-label="مشهد ${ar(i+1)}"><i>${ar(i+1)}</i></button>`).join('');[...$('pins').children].forEach((b,i)=>b.onclick=()=>go(i));
$('tnext').onclick=()=>cur==N-1?location.href='/':go(cur+1);$('tprev').onclick=()=>go(cur-1);$('tplay').onclick=()=>play(!auto);$('tstart').onclick=()=>{go(1,1);play(true)};
addEventListener('keydown',e=>{if(e.target.matches('input'))return;if(e.key=='ArrowLeft'&&cur<N-1)go(cur+1);if(e.key=='ArrowRight')go(cur-1);if(e.key=='Escape')location.href='/'});
let sx,sy;$('tour').addEventListener('pointerdown',e=>{sx=e.clientX;sy=e.clientY},{passive:true});$('tour').addEventListener('touchend',e=>{const t=e.changedTouches[0],dx=t.clientX-sx;if(Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(t.clientY-sy)&&!e.target.closest('input'))go(cur+(dx>0?1:-1))},{passive:true});
addEventListener('resize',()=>place(true));
$$('img[src*="maxres"]').forEach(i=>{const f=()=>{if(i.naturalWidth<=120&&/maxres/.test(i.src))i.src=i.src.replace('maxres','hq')};i.onload=i.onerror=f;if(i.complete&&i.naturalWidth)f()});
go(Math.max(0,(parseInt(location.hash.slice(1))||1)-1),1);frame()}
