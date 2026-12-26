{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],ar=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const norm=s=>s.toLowerCase().replace(/[\u064B-\u0652\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه');
const cards=$$('.pick'),no=$('#no');
// الغلاف: لو يوتيوب معندوش نسخة كبيرة بيرجّع صورة رمادي صغيرة
$$('img[src*="i.ytimg"]').forEach(i=>{const f=()=>{if(i.naturalWidth<=120&&/maxres/.test(i.src))i.src=i.src.replace('maxres','hq')};i.onload=i.onerror=f;if(i.complete&&i.naturalWidth)f()});
// الماسكوت المتحرك: بيشتغل وهو باين بس
const io=new IntersectionObserver(es=>es.forEach(x=>{const v=x.target;if(still)return;x.isIntersecting?v.play().catch(()=>{}):v.pause()}),{threshold:.2});
$$('video').forEach(v=>io.observe(v));
$$('.faces button').forEach(b=>b.onclick=()=>{$$('.faces button').forEach(x=>x.setAttribute('aria-pressed',x===b));const v=$('.stage video'),s=v.querySelectorAll('source');v.poster=`/img/pose/${b.dataset.p}.webp`;s[0].src=`/brand/media/zy-react-${b.dataset.a}.mov`;s[1].src=`/brand/media/zy-react-${b.dataset.a}.webm`;v.load();if(!still)v.play().catch(()=>{})});
// الفلاتر: المجال واللغة مع بعض، والمجال بيتحفظ في اللينك
const st={f:'',l:''};
const apply=()=>{let n=0;cards.forEach(c=>{const ok=(!st.f||c.dataset.f==st.f)&&(!st.l||c.dataset.l==st.l);c.hidden=!ok;n+=ok});$$('.gr').forEach(g=>{const v=[...g.querySelectorAll('.pick:not([hidden])')],m=g.querySelector('.more');g.hidden=!v.length;if(m){const cut=!st.f&&v.length>6;m.hidden=!cut;if(cut){v.slice(6).forEach(c=>c.hidden=true);m.textContent=`ورّيني الباقي (${ar(v.length-6)})`}}});no.hidden=!!n;$$('.fi').forEach(g=>g.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==st[g.dataset.g])))};
if($('.fi')){$$('.fi button').forEach(b=>b.onclick=()=>{const g=b.parentNode.dataset.g;st[g]=b.dataset.v;if(g=='f')history.replaceState(0,'',b.dataset.v?'#'+b.dataset.v:location.pathname);apply()});
 const h=location.hash.slice(1);if(h&&$(`.fi [data-v="${CSS.escape(h)}"]`))st.f=h;apply();
 $$('.more').forEach(m=>m.onclick=()=>{st.f=m.dataset.v;history.replaceState(0,'','#'+st.f);apply();scrollTo(0,$('.fbar').offsetTop-140)})}
// بحث الرئيسية
const q=$('#q');if(q){const res=$('#res'),rest=$('#hm2'),rh=$('#rh');
 const show=(on,t,n)=>{res.hidden=!on;rest.hidden=on;if(on){rh.textContent=t;no.hidden=n>0}};
 const run=()=>{const w=norm(q.value).split(/\s+/).filter(x=>x.length>1).map(x=>x.replace(/^(ال|وال|بال)(?=..)/,'').replace(/(?<=.{4})[يك]$/,''));if(!w.length)return show(false);let n=0;
  cards.forEach(c=>{const t=norm(c.dataset.t),ok=w.every(x=>t.includes(x));c.hidden=!ok;n+=ok});show(true,n?(n==1?'لقيتلك ترشيح واحد':n==2?'لقيتلك ترشيحين':`لقيتلك ${ar(n)} ${n<=10?'ترشيحات':'ترشيح'}`):'القضية دي لسه مفتوحة',n)};
 q.oninput=run;$('#sf').onsubmit=e=>{e.preventDefault();run();if(!res.hidden)res.scrollIntoView()};
 let last=-1;$('#rnd').onclick=()=>{let i;do i=Math.floor(Math.random()*cards.length);while(i==last);last=i;cards.forEach((c,j)=>c.hidden=j!=i);q.value='';show(true,'اتفرج على دي',1);res.scrollIntoView()};
 $('#clr').onclick=()=>{q.value='';show(false);q.focus({preventScroll:true});scrollTo(0,0)};
 // ---- الجولة
 const T=[['','smart','أهلًا، أنا اليوتيوبي','بدوّر في يوتيوب مكانك. تعالى أوريك المكان في أقل من دقيقة.'],
 ['search','search','دوّر من هنا','اكتب اللي في دماغك بأي كلمة: «مرتبي»، «ألماني»، «أفلام».'],
 ['random','wow','محتار؟','دوس هنا وأنا أختارلك ترشيح واحد. مش عاجبك؟ دوس تاني.'],
 ['channels','win','القنوات','أهم رف. كل قناة مكتوب عليها تناسب مين وليه.'],
 ['videos','love','لازم تتفرج عليها','فيديوهات بعينها. لو معاك ربع ساعة، ابدأ من هنا.'],
 ['playlists','smart','بلايليستات وكورسات','كورسات كاملة ببلاش، من بايثون MIT لحد الألماني.'],
 ['fields','think','أو امشي بالمجال','كل مجال فيه قنواته وفيديوهاته وكورساته في صفحة واحدة.'],
 ['own','smart','ودي حاجتنا إحنا','كورس الفلوس من الصفر، والحاسبة اللي بتوريك أثر التضخم.'],
 ['brand','wow','وده أنا','وشوشي وألواني وكل هوية القناة. دوس على أي وش وشوف.'],
 ['ask','love','ناقصك حاجة؟','اطلبها مني وأفتحلك قضية. يلا، إنت اتفرج.']];
 let d,ring,i,from;
 const tgt=()=>T[i][0]&&$(`[data-tour="${T[i][0]}"]`);
 const place=()=>{if(!d)return;const t=tgt(),W=innerWidth,H=innerHeight,b=d.querySelector('.jb');if(!t){ring.style.cssText=`left:${W/2}px;top:${H/2}px;width:0;height:0;border-color:transparent`;b.style.cssText=`left:${(W-b.offsetWidth)/2}px;top:${(H-b.offsetHeight)/2}px`;return}
  const r=t.getBoundingClientRect(),p=10,x=Math.max(6,r.left-p),y=Math.max(6,r.top-p),x2=Math.min(W-6,r.right+p),y2=Math.min(H-6,r.bottom+p);ring.style.cssText=`left:${x}px;top:${y}px;width:${x2-x}px;height:${y2-y}px`;
  const bw=b.offsetWidth,bh=b.offsetHeight;let top=y2+18;if(top+bh>H-10)top=y-bh-18;if(top<10)top=H-bh-12;b.style.cssText=`left:${Math.min(W-bw-10,Math.max(10,(x+x2-bw)/2))}px;top:${top}px`};
 const go=n=>{i=n;const s=T[i],t=tgt();d.querySelector('.jm').src=`/img/pose/${s[1]}.webp`;d.querySelector('h2').textContent=s[2];d.querySelector('.jt').textContent=s[3];d.querySelector('.jc').textContent=`${ar(i+1)} من ${ar(T.length)}`;d.querySelector('.jp').hidden=!i;d.querySelector('.jn').textContent=i==T.length-1?'يلا نتفرج':i?'اللي بعده':'يلا بينا';
  if(t){const r=t.getBoundingClientRect(),room=innerHeight-d.querySelector('.jb').offsetHeight-60,hd=$('.top').offsetHeight;scrollTo({top:scrollY+r.top-hd-Math.max(14,(room-hd-r.height)/2),behavior:'instant'})}else scrollTo({top:0,behavior:'instant'});
  place();const m=d.querySelector('.jm');m.style.animation='none';m.offsetWidth;m.style.animation='';d.querySelector('.jn').focus({preventScroll:true})};
 const end=()=>{d.close();d.remove();d=null;removeEventListener('resize',place);removeEventListener('scroll',place);if(location.hash=='#tour')history.replaceState(0,'',location.pathname);scrollTo({top:0,behavior:'instant'});from?.focus?.({preventScroll:true})};
 const start=()=>{if(d)return;from=document.activeElement;q.value='';show(false);d=document.createElement('dialog');d.className='jo';d.setAttribute('aria-labelledby','th');d.innerHTML='<div class="ring"></div><div class="jb"><img class="jm" alt="" width="150" height="150"><div aria-live="polite"><h2 id="th"></h2><p class="jt"></p></div><div class="jx"><span class="jc"></span><button class="jq">اقفل</button><button class="btn wh sm jp">رجوع</button><button class="btn sm jn"></button></div></div>';document.body.append(d);ring=d.querySelector('.ring');
  d.querySelector('.jn').onclick=()=>i==T.length-1?end():go(i+1);d.querySelector('.jp').onclick=()=>go(i-1);d.querySelector('.jq').onclick=end;d.addEventListener('cancel',e=>{e.preventDefault();end()});d.onkeydown=e=>{if(e.key=='ArrowLeft'&&i<T.length-1)go(i+1);if(e.key=='ArrowRight'&&i)go(i-1)};
  d.showModal();addEventListener('resize',place);addEventListener('scroll',place,{passive:true});go(0)};
 $('#tour').onclick=start;const hs=()=>location.hash=='#tour'&&start();addEventListener('hashchange',hs);hs()}}
