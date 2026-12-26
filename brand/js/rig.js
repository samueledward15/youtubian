// Z-Youtubian mascot rig v2: layers cut from the detailed logo. root = folder of PNG layers, or the parsed layers.json object. rigMount(div) then rigAsm(div,t) / rigIdle(div,t)
(()=>{const cl=x=>Math.max(0,Math.min(1,x));
const pop=(x,s=1.9)=>{x=cl(x);return x<=0?0:1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const css=document.createElement('style');css.textContent='.rig{position:absolute;transform-origin:50% 90%}.rig .w,.rig img{position:absolute;inset:0;width:100%;height:100%}.rig .w{transform-origin:50% 77%}.rig b{position:absolute;background:#fff;border-radius:3%/1.5%;top:40.35%;width:7.6%;height:19.85%;transform-origin:50% 50%}';document.head.append(css);
window.rigMount=(e,root='rig/')=>{e.classList.add('rig');const i=n=>`<img class="${n}" src="${typeof root=='string'?root+n+'.webp':'data:image/webp;base64,'+root[n]}">`;
 e.innerHTML='<div class="w">'+i('face')+'<b class="l" style="left:37.1%"></b><b class="r" style="left:55.3%"></b>'+i('mouth')+i('glasses')+i('hair')+i('cap')+i('neck')+'</div>';
 for(const c of ['w','face','l','r','mouth','glasses','hair','cap','neck'])e['_'+c]=e.querySelector('.'+c);
 e._neck.style.transformOrigin='50% 81%';e._cap.style.transformOrigin='46% 30%';e._mouth.style.transformOrigin='50% 66%';e._face.style.transformOrigin='50% 54%'};
const set=(e,o)=>{const T=(k,s,op=1)=>{e['_'+k].style.transform=s;e['_'+k].style.opacity=op};
 T('w',`scale(${o.sx??1},${o.sy??1})`);T('face',`scale(${o.face??1})`,(o.face??1)>.01?1:0);
 T('l',`scale(${o.eye??1},${o.l??1})`,(o.eye??1)>.01?1:0);T('r',`scale(${o.eye??1},${o.r??1})`,(o.eye??1)>.01?1:0);
 const g=o.g??0;T('glasses',`translateY(${g}%)`,o.gOn===false?0:1);T('hair',`translateY(${o.h??0}%)`,o.hOn===false?0:1);T('cap',`translateY(${(o.h??0)+(o.c??0)}%) rotate(${o.cr??0}deg)`,o.hOn===false?0:1);
 T('neck',`scale(${o.n??1}) rotate(${o.nr??0}deg)`,(o.n??1)>.01?1:0);T('mouth','none');e._mouth.style.clipPath=`inset(0 ${(o.m??1)<=0?100:100-39-22*cl(o.m??1)-((o.m??1)>=1?39:0)}% 0 0)`};
window.rigSet=set; // used by reactions.js
const lid=(t,a,d=.09)=>{const x=(t-a)/d;return x<0||x>2.4?1:x<1?1-.92*x:x<1.4?.08:.08+.92*(x-1.4)};
const wink=(t,a)=>{const x=t-a;return x<0||x>.55?1:x<.1?1-9.2*x:x<.42?.08:.08+.92*(x-.42)/.13};
// 0 pause-button face · .55 glasses · .85 hair+cap together · 1.2 bow tie · 1.5 Z mouth · 2.0 wink
window.rigAsm=(e,t)=>{const hit=(a,k)=>{const x=(t-a)/.26;return x<0||x>1?0:k*Math.sin(x*Math.PI)};
 const sq=hit(.68,.05)+hit(1.02,.1)+hit(1.32,.04);const fall=(a,d,h)=>{const x=(t-a)/d;return x<=0?-h:x<1?-h*(1-x*x):0};
 set(e,{sx:1+sq*.7,sy:1-sq,face:pop(t/.36),eye:pop((t-.1)/.3),l:lid(t,.42),r:lid(t,.42)*wink(t,2),gOn:t>.55,g:fall(.55,.15,48),hOn:t>.84,h:fall(.84,.2,60),c:-3*Math.max(0,Math.sin((t-1.06)/.24*Math.PI))*(t>1.06&&t<1.3),n:pop((t-1.2)/.32),m:cl((t-1.5)/.28)})};
window.rigIdle=(e,t,o={})=>{const b=Math.sin(t*Math.PI);const c=(t%2)/.36;set(e,{sx:1-.008*b,sy:1+.012*b,l:lid(t%3,1.3),r:lid(t%3,1.3)*wink(t,o.wink??99),c:c<1?-2.2*Math.sin(c*Math.PI):0,nr:2.5*Math.sin(t*Math.PI*2)})}
window.rigWink=(e,t)=>set(e,{r:wink(t,.3)});
})();
