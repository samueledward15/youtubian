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
 // قضية النهارده: ترشيح واحد بيتغيّر كل يوم
 const day=$('#day');if(day){const L=cards.filter(c=>c.dataset.k!='channels'&&!c.querySelector('a[href^="/"]')),n=Math.floor((Date.now()+72e5)/864e5),c=L[n*5%L.length].cloneNode(true);c.hidden=false;day.append(c)}
 const uq=new URLSearchParams(location.search).get('q');if(uq){q.value=uq;run()}
 if(location.hash=='#tour')location.replace('/tour')}
// حيطة الفيديوهات بتتحرك مع الماوس
const wl=$('.wall');if(wl&&!still)$('.hero').onpointermove=e=>{if(e.pointerType=='touch')return;wl.style.setProperty('--mx',(e.clientX/innerWidth-.5).toFixed(3));wl.style.setProperty('--my',(e.clientY/innerHeight-.5).toFixed(3))};
// ظهور هادي مع السكرول
if(!still){const ro=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in-v');ro.unobserve(x.target)}}),{rootMargin:'0px 0px -8% 0px'});$$('.kind,.fld,.ow,.dayw,.brd .in>*').forEach(e=>{if(e.getBoundingClientRect().top>innerHeight){e.classList.add('rv');ro.observe(e)}})}}
