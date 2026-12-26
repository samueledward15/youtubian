{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],ar=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
const norm=s=>s.toLowerCase().replace(/[\u064B-\u0652\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه');
const cards=$$('.pick'),no=$('#no');
// فلتر الرفوف
$$('.fi button').forEach(b=>b.onclick=()=>{$$('.fi button').forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;let n=0;
 cards.forEach(c=>{const ok=f=='all'||(f=='short'?+c.dataset.m<15:c.dataset.l==f);c.hidden=!ok;n+=ok});$$('.gr').forEach(g=>g.hidden=!g.querySelector('.pick:not([hidden])'));no.hidden=!!n});
// بحث الرئيسية
const q=$('#q');if(q){const res=$('#res'),rest=$('#hm2'),rh=$('#rh');
 const show=(on,t,n)=>{res.hidden=!on;rest.hidden=on;if(on){rh.textContent=t;no.hidden=n>0}};
 const run=()=>{const w=norm(q.value).split(/\s+/).filter(x=>x.length>1).map(x=>x.replace(/^(ال|وال|بال)(?=..)/,''));if(!w.length)return show(false);let n=0;
  cards.forEach(c=>{const t=norm(c.dataset.t),ok=w.every(x=>t.includes(x));c.hidden=!ok;n+=ok});show(true,n?(n==1?'لقيتلك ترشيح واحد':n==2?'لقيتلك ترشيحين':`لقيتلك ${ar(n)} ${n<=10?'ترشيحات':'ترشيح'}`):'القضية دي لسه مفتوحة',n)};
 q.oninput=run;$('#sf').onsubmit=e=>{e.preventDefault();run();if(!res.hidden)res.scrollIntoView()};
 let last=-1;$('#rnd').onclick=()=>{let i;do i=Math.floor(Math.random()*cards.length);while(i==last);last=i;cards.forEach((c,j)=>c.hidden=j!=i);q.value='';show(true,'اتفرج على دي',1);res.scrollIntoView()};
 $('#clr').onclick=()=>{q.value='';show(false);q.focus()}}
// ترجمة الصورة لو يوتيوب معندوش نسخة كبيرة
$$('.th img').forEach(i=>i.onerror=()=>{i.onerror=null;i.src=i.src.replace('maxres','hq')})}
