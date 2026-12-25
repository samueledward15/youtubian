// Approved 25 Dec 2026. a/ needs lens2.svg (hollow lens) and stamp.png (brand checked stamp).
// Z-Youtubian mascot v2 reactions. Needs rig.js first.
// const R = reactMount(div, 'rig/', 'a/')   div = square stage; mascot fills 70% of it, props get the rest
// R(name, t, {pop:true})   name: wow think smart bored search stamp laugh doubt love sad win point pointr talk(loop) · t in seconds · pop = enters and leaves by itself
// With pop:false every reaction starts and ends on the neutral pose, so it can replace the idle mascot with no jump.
(()=>{
window.REACT={wow:1.8,think:2.2,smart:1.8,bored:2.4,search:2.6,stamp:2.2,laugh:2,doubt:2.2,love:2.1,sad:2.4,win:2.2,point:2.2,pointr:2.2,talk:2};
const cl=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},S=Math.sin,PI=Math.PI;
const pop=(x,s=1.9)=>{x=cl(x);return x<=0?0:1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
// 0 before a, bouncy rise over d, hold, smooth fall at b
const hold=(t,a,b,d=.25)=>t<a?0:t<b?pop((t-a)/d):1-sm((t-b)/.2);
const bump=(t,a,d)=>{const x=(t-a)/d;return x<0||x>1?0:S(x*PI)};
const blink=(t,a)=>1-.92*bump(t,a,.2);
const INK='#2E0E07',GOLD='#F5B731',CREAM='#FFF6EC';
const zed=(s,c)=>`<svg viewBox="0 0 60 60" width="${s}" height="${s}" style="overflow:visible"><path d="M12 12H48L12 48H48" fill="none" stroke="${INK}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/><path d="M12 12H48L12 48H48" fill="none" stroke="${c}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/></svg>`;
window.reactMount=(root,rig='rig/',a='a/')=>{
 root.innerHTML=`<div class="rx-m"></div><div class="rx-p"></div>`;
 const W=root.clientWidth,M=W*.7,X=W*.15,Y=W*.2,m=root.children[0],p=root.children[1];
 m.style.cssText=`left:${X}px;top:${Y}px;width:${M}px;height:${M}px`;rigMount(m,rig);
 p.style.cssText='position:absolute;inset:0';
 // sleepy Z eyes live inside the face so they follow every squash
 const ze=['40.9%','59.1%'].map(x=>{const d=document.createElement('div');d.style.cssText=`position:absolute;left:${x};top:50.3%;width:0;height:0`;d.innerHTML=`<svg viewBox="0 0 60 60" width="${M*.105}" height="${M*.105}" style="position:absolute;left:${-M*.0525}px;top:${-M*.0525}px"><path d="M12 14H48L12 46H48" fill="none" stroke="#fff" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/></svg>`;m._w.insertBefore(d,m._glasses);return d});
 const add=(html,css='')=>{const d=document.createElement('div');d.style.cssText='position:absolute;'+css;d.innerHTML=html;p.append(d);return d};
 // wow: burst lines
 const rays=[-62,-38,38,62].map(g=>{const d=add('',`left:${W/2}px;top:${Y+M*.5}px;width:0;height:0;transform:rotate(${g}deg)`);d.innerHTML=`<i style="position:absolute;left:${-W*.013}px;width:${W*.026}px;height:${W*.085}px;border-radius:99px;background:${GOLD};border:${W*.006}px solid ${INK};box-sizing:border-box"></i>`;d.i=d.firstChild;return d});
 // think: dots
 const dots=[0,1,2].map(i=>add('',`left:${W*(.735+.062*i)}px;top:${W*(.235-.055*i)}px;width:${W*(.036+.012*i)}px;height:${W*(.036+.012*i)}px;border-radius:50%;background:${i==2?GOLD:CREAM};border:${W*.006}px solid ${INK};box-sizing:border-box`));
 // smart: glint that sweeps the lenses + sparkle
 const gl=document.createElement('div');gl.style.cssText='position:absolute;inset:0;overflow:hidden';
 gl.style.clipPath='path("'+[.363,.637].map(c=>{const r=M*.099,x=M*c,y=M*.502;return `M${x-r} ${y}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0`}).join('')+'")';
 gl.innerHTML=`<i style="position:absolute;top:35%;height:30%;width:7%;background:${GOLD};transform:skewX(-22deg)"></i>`;m._w.insertBefore(gl,m._glasses);
 const star=add(`<svg viewBox="0 0 100 100" width="${W*.15}" height="${W*.15}" style="overflow:visible"><path d="M50 4Q56 44 96 50Q56 56 50 96Q44 56 4 50Q44 44 50 4Z" fill="${GOLD}" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/></svg>`,`left:${W*.76}px;top:${W*.3}px`);
 // bored: Zzz
 const zz=[.055,.075,.1].map(s=>add(zed(W*s,CREAM),`left:${W*.72}px;top:${W*.3}px`));
 // search: real magnifier (a second mascot, enlarged, inside the glass)
 const LR=W*.115,mag=1.45;const view=add('',`width:${2*LR}px;height:${2*LR}px;border-radius:50%;overflow:hidden;background:#F1DCC4`);
 const m2=document.createElement('div');m2.style.cssText=`width:${M}px;height:${M}px;transform-origin:0 0`;view.append(m2);rigMount(m2,rig);m2.style.transformOrigin='0 0';
 const L=LR*2/42*128;const lens=add(`<img src="${a}lens2.svg" style="width:${L}px;height:${L}px;display:block">`);
 // eye shapes that replace the bars: happy arcs, hearts
 const shape=(d,f)=>['40.9%','59.1%'].map(x=>{const e=document.createElement('div');e.style.cssText=`position:absolute;left:${x};top:50.3%;width:0;height:0`;const q=M*.15;e.innerHTML=`<svg viewBox="0 0 60 60" width="${q}" height="${q}" style="position:absolute;left:${-q/2}px;top:${-q/2}px"><path d="${d}" ${f}/></svg>`;m._w.insertBefore(e,m._glasses);return e});
 const HEART='M30 52C12 38 6 29 6 20C6 11 13 6 19 6C24 6 28 9 30 13C32 9 36 6 41 6C47 6 54 11 54 20C54 29 48 38 30 52Z';
 const arcs=shape('M10 40Q30 6 50 40','fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"'),hrt=shape(HEART,'fill="#fff"');
 const word=(s,sz,c,x,y)=>add(s,`left:${x*W}px;top:${y*W}px;font:800 ${sz*W}px/1 'Baloo Bhaijaan 2';color:${c};-webkit-text-stroke:${W*.022}px ${INK};paint-order:stroke fill;white-space:nowrap`);
 const ha=[word('هه',.1,CREAM,.8,.25),word('هه',.075,CREAM,.07,.3),word('هه',.085,CREAM,.83,.42)],qm=word('؟',.2,GOLD,.8,.14);
 const hh=[[.8,.34,.08],[.1,.3,.065],[.72,.2,.055]].map(([x,y,s])=>add(`<svg viewBox="0 0 60 60" width="${W*s}" height="${W*s}" style="overflow:visible"><path d="${HEART}" fill="#E30E0E" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/></svg>`,`left:${x*W}px;top:${y*W}px`));
 const tear=add(`<svg viewBox="0 0 40 56" width="${W*.05}" height="${W*.07}" style="overflow:visible"><path d="M20 3C28 18 36 26 36 37A16 16 0 0 1 4 37C4 26 12 18 20 3Z" fill="#fff" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/></svg>`,`left:0;top:0`);
 const cf=[...Array(20)].map((_,i)=>{const e=add('',`left:${W/2}px;top:${W*.42}px;width:${W*(i%3?.026:.032)}px;height:${W*(i%3?.042:.032)}px;background:${[CREAM,'#B67D52','#E7C9A6','#E30E0E'][i%4]};border:${W*.005}px solid ${INK};border-radius:${i%3?W*.006:W*.02}px;box-sizing:border-box`);e.an=-PI*(.04+.92*((i*.618)%1));e.v=.5+.62*((i*.731+.2)%1);return e});
 const arw=add(`<svg viewBox="0 0 120 90" width="${W*.22}" height="${W*.165}" style="overflow:visible"><path d="M6 45L52 8V29H112V61H52V82Z" fill="${INK}" stroke="${INK}" stroke-width="12" stroke-linejoin="round" transform="translate(0 6)"/><path d="M6 45L52 8V29H112V61H52V82Z" fill="${GOLD}" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/></svg>`,`left:${W*.015}px;top:${W*.44}px`);
 // stamp
 const st=add(`<img src="${a}stamp.png" style="width:${W*.56}px;display:block">`,`left:${W*.22}px;top:${W*.7}px`);
 const hide=()=>{for(const x of [...rays,...dots,star,...zz,view,lens,st,...ha,qm,...hh,tear,...cf,arw,...arcs,...hrt])x.style.opacity=0;ze.forEach(z=>z.style.opacity=0);gl.style.opacity=0};
 return (name,t,o={})=>{hide();const D=REACT[name];let P={},y=0,rot=0,lx=0,ly=0,x0=0,mo=1;const show=(e,q,ex='')=>{e.style.opacity=q>.01?1:0;e.style.transform=ex+` scale(${Math.max(.01,q)})`};
  const eyes=(E,k)=>{if(k>.5){P.l=P.r=0;E.forEach(e=>show(e,.7+.6*(k-.5)))}else P.l=P.r=1-1.7*k};
  if(name=='wow'){const k=hold(t,.16,1.42,.22);P.l=P.r=(1+.24*k)*(t>1.42?blink(t,1.45):1);P.eye=1+.14*k;ly=-12*k;
   const jump=bump(t,.16,.42);P.c=-2.4*jump-1.2*bump(t,.62,.18);P.cr=-2*jump;y=-W*.05*jump;
   const sq=.09*bump(t,0,.18)+.08*bump(t,.56,.2)-.05*jump;P.sx=1+sq*.7;P.sy=1-sq;P.nr=7*S(t*22)*bump(t,.3,.9);
   rays.forEach((r,i)=>{const x=(t-.2-.02*i)/.3,q=pop(x);r.style.opacity=x>0&&t<1.45?1:0;r.i.style.bottom=(M*.47+W*.055*q)+'px';r.i.style.transform=`scaleY(${Math.max(.01,q*(1-sm((t-1.2)/.22)))})`});}
  if(name=='think'){const k=t<.1?0:t<1.75?sm((t-.1)/.3):1-sm((t-1.75)/.3);rot=-6*k;lx=15*k;ly=-9*k;P.cr=6*k;P.c=-1*k;
   P.l=P.r=blink(t,.12)*blink(t,1.78);P.sy=1+.01*S(t*4)*k;P.nr=3*S(t*5)*k;
   dots.forEach((d,i)=>{const q=pop((t-.45-.28*i)/.24)*(1-sm((t-1.72)/.18));d.style.opacity=q>.01?1:0;d.style.transform=`translateY(${W*.008*S(t*7-i)}px) scale(${Math.max(.01,q)})`});}
  if(name=='smart'){const nod=bump(t,.05,.3);y=W*.02*nod;const x=(t-.3)/.42;gl.style.opacity=x>0&&x<1?1:0;gl.firstChild.style.left=(18+62*cl(x))+'%';
   const w=t-.72;P.r=w<0||w>.75?1:w<.1?1-9.2*w:w<.6?.08:.08+.92*(w-.6)/.15;const h=hold(t,.7,1.42);rot=4*h;P.cr=-4*h;
   P.sy=1-.05*nod;P.sx=1+.035*nod;P.nr=5*S(t*16)*bump(t,.7,.6);
   const q=pop((t-.74)/.28)*(1-sm((t-1.42)/.2));star.style.opacity=q>.01?1:0;star.style.transform=`rotate(${28*(1-cl((t-.74)/.5))}deg) scale(${Math.max(.01,q)})`;}
  if(name=='bored'){const WK=1.82,k=t<WK?sm((t-.1)/.6):0,zOn=t>.62&&t<WK;const wk=bump(t,WK,.34);
   P.l=P.r=t<.62?1-.92*sm((t-.12)/.48):t<WK?0:Math.min(1,(t-WK)/.08)*(1+.25*wk);ze.forEach((z,i)=>{const q=pop((t-.6-.05*i)/.2);z.style.opacity=zOn?1:0;z.style.transform=`scale(${Math.max(.01,q)})`});
   rot=5*k+1.5*S(t*3)*k-3*wk;y=W*.02*k-W*.045*wk;P.sy=1-.035*k+.04*wk;P.sx=1+.025*k-.025*wk;P.cr=5*k;P.c=1.2*k-2.4*wk;
   zz.forEach((z,i)=>{const u=(t-.72-.27*i)/.95;const q=pop(u/.25);z.style.opacity=u>0&&t<WK?1:0;z.style.transform=`translate(${W*(.03+.055*i)+W*.012*S(u*7)}px,${-W*(.03+.065*i)-W*.05*cl(u)}px) rotate(${-8+6*S(u*5)}deg) scale(${Math.max(.01,q)})`});}
  if(name=='search'){const u=.5*sm((t-.6)/.35)+.5*sm((t-.95)/.35),inn=sm(t/.35),out=sm((t-1.9)/.35);
   const ex=[X+M*.409,X+M*.591],ey=Y+M*.503;let cx=ex[0]+(ex[1]-ex[0])*u,cy=ey-W*.02*S(u*PI);
   lx=(-13+26*u)*inn*(1-out);P.l=P.r=blink(t,2.1);P.cr=-3+6*u;P.cr*=inn*(1-out);rot=(-2+4*u)*inn*(1-out);P.nr=2*S(t*6);
   view.style.opacity=lens.style.opacity=1;view.style.left=(cx-LR)+'px';view.style.top=(cy-LR)+'px';
   rigSet(m2,P);for(const k of ['l','r'])m2['_'+k].style.transform=`translate(${lx}%,0) `+m2['_'+k].style.transform;
   m2.style.left=(LR-(cx-X)*mag)+'px';m2.style.top=(LR-(cy-Y)*mag)+'px';m2.style.transform=`scale(${mag})`;
   const q=Math.max(.001,pop((t-.12)/.3)*(1-out));view.style.transform=`scale(${q})`;lens.style.transformOrigin='36.7% 36.7%';lens.style.transform=`scale(${q}) rotate(${-25*(1-inn)+25*out}deg)`;lens.style.left=(cx-L*47/128)+'px';lens.style.top=(cy-L*47/128)+'px';}
  if(name=='stamp'){const H=.55,x=(t-.3)/(H-.3);const an=bump(t,.08,.4),hit=bump(t,H,.26);y=-W*.025*an;
   const sq=.1*hit;P.sy=1-sq+.03*an;P.sx=1+sq*.7;P.c=-1.6*bump(t,H+.06,.3);P.l=P.r=t<H?1:(1-.45*hold(t,H,1.75,.12))*blink(t,1.8);
   const e=sm((t-1.85)/.22);st.style.opacity=x>0&&e<1?1:0;const s=x<1?1.65-.65*cl(x)*cl(x):(1-.08*bump(t,H,.16))*(1-e);
   st.style.transform=`translate(${t>H?W*.006*S(t*95)*(1-cl((t-H)/.18)):0}px,0) scale(${Math.max(.01,s)})`;P.nr=0;}
  if(name=='laugh'){const k=t<.12?0:t<1.7?sm((t-.12)/.16):1-sm((t-1.7)/.18),b=Math.abs(S(t*13));eyes(arcs,k);y=-W*.022*b*k;rot=4*S(t*6.5)*k;P.sy=1-.035*(1-b)*k;P.sx=1+.025*(1-b)*k;mo=1+.45*b*k;P.nr=6*S(t*26)*k;P.c=-.9*b*k;
   ha.forEach((e,i)=>show(e,pop((t-.3-.24*i)/.22)*(1-sm((t-1.66)/.16)),`rotate(${[8,-10,-4][i]+5*S(t*13+i)}deg)`));}
  if(name=='doubt'){const k=t<.1?0:t<1.8?sm((t-.1)/.28):1-sm((t-1.8)/.28);P.l=1-.62*k;P.r=1+.08*k;P.cr=-5*k;P.c=.9*k;rot=5*k+S(t*3)*k;lx=-14*k*Math.cos(t*2.6);show(qm,pop((t-.55)/.28)*(1-sm((t-1.8)/.18)),`rotate(${10+7*S(t*5)}deg)`);}
  if(name=='love'){const k=t<.1?0:t<1.75?sm((t-.1)/.2):1-sm((t-1.75)/.18),b=Math.max(0,S(t*9));if(k>.5){P.l=P.r=0;hrt.forEach(e=>show(e,(.7+.6*(k-.5))*(1+.13*b)))}else P.l=P.r=1-1.7*k;y=-W*.012*b*k;rot=3.5*S(t*4.5)*k;P.nr=4*S(t*9)*k;
   hh.forEach((e,i)=>{const u=(t-.35-.28*i)/1.3;show(e,u>0?pop(u/.22)*(1-sm((u-.72)/.25)):0,`translate(${W*.02*S(u*7+i)}px,${-W*.16*cl(u)}px) rotate(${10*S(u*5+i)}deg)`)});}
  if(name=='sad'){const k=t<.1?0:t<1.95?sm((t-.1)/.4):1-sm((t-1.95)/.3);P.l=P.r=(1-.42*k)*blink(t,1.1);ly=16*k;rot=-5*k+.8*S(t*2.5)*k;y=W*.022*k;P.sy=1-.03*k;P.sx=1+.02*k;P.c=1*k;P.cr=-2*k;P.nr=-4*k;mo=1-.25*k;
   const u=(t-.75)/.95;show(tear,u>0&&u<1?pop(u/.25)*(1-sm((u-.85)/.15)):0,`translate(${W*.632}px,${W*(.6+.17*cl((u-.25)/.75)**2)}px)`);}
  if(name=='win'){const k=t<.08?0:t<1.85?sm((t-.08)/.16):1-sm((t-1.85)/.18);eyes(arcs,k);const j=bump(t,.14,.46)+.7*bump(t,.72,.4)+.45*bump(t,1.24,.34),q=.09*(bump(t,0,.16)+bump(t,.58,.18)+bump(t,1.1,.18));y=-W*.085*j;P.sx=1+q-.03*j;P.sy=1-q+.05*j;P.c=-1.8*j;rot=5*S(t*7)*Math.min(1,j)*k;mo=1+.5*Math.min(1,j);P.nr=9*S(t*20)*Math.min(1,j);
   cf.forEach((e,i)=>{const u=t-.24-(i%4)*.02;const X1=Math.cos(e.an)*W*.4*e.v*(1-Math.exp(-3.2*u)),Y1=Math.sin(e.an)*W*.42*e.v*(1-Math.exp(-3.6*u))+W*.17*u*u;show(e,u>0?cl(u/.08)*(1-sm((u-1.35)/.4)):0,`translate(${X1}px,${Y1}px) rotate(${u*(200+i*37)*(i%2?1:-1)}deg)`)});}
  if(name=='point'||name=='pointr'){const d=name=='point'?1:-1,k=t<.05?0:t<1.8?sm((t-.05)/.26):1-sm((t-1.8)/.26),b=Math.max(0,S((t-.4)*9));x0=d*(W*.1*k-W*.014*b*k);rot=-7*k*d;lx=-22*k*d;ly=3*k;P.cr=3*k*d;P.l=P.r=blink(t,1.05);arw.style.left=(d>0?W*.015:W*.765)+'px';show(arw,pop((t-.32)/.26)*(1-sm((t-1.8)/.18)),`translateX(${-d*W*.022*b}px) scaleX(${d})`);}
  if(name=='talk'){const w=PI*t;mo=.62+.62*Math.abs(S(w*4))*(.65+.35*S(w*3));P.sy=1+.012*S(w*4);P.sx=1-.008*S(w*4);rot=1.8*S(w);P.nr=2.5*S(w*2);P.c=-.35*Math.abs(S(w*2));P.l=P.r=blink(t,.9);}
  let pp=1;if(o.pop)pp=Math.max(.001,pop(t/.24)*(1-sm((t-D+.16)/.15)));
  rigSet(m,P);for(const k of ['l','r'])m['_'+k].style.transform=`translate(${lx}%,${ly}%) `+m['_'+k].style.transform;
  m._mouth.style.transform=`scaleY(${mo})`;m.style.transform=`translate(${x0}px,${y}px) rotate(${rot}deg)`;root.style.transformOrigin='50% 60%';root.style.transform=`scale(${pp})`;
 }};
})();
