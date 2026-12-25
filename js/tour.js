// The tour: 12 scenes, one mascot that travels between them, and a lens wipe on every cut
{
const $ = i => document.getElementById(i), $$ = (s, r = document) => [...r.querySelectorAll(s)], Z = window.ZY, still = Z.still, rtl = !EN;
const EMB = new URLSearchParams(location.search).has('embed'); // shown inside another page
const tour = $('tour'), scs = $$('.sc', tour), N = scs.length, mas = $('mas'), cv = mas.querySelector('.cv'), ring = $('ring');
const now = () => performance.now() / 1000, use = i => `<svg class="i"><use href="#i-${i}"/></svg>`;
let seen = true, cur = -1, on = false, busy = false, auto = false, t0 = 0, held = 0, sound = false, rq = ['asm', 0];
// sound: one switch for the music bed (looped, low) and the effects on top of it
const AC = window.AudioContext || window.webkitAudioContext, BED = .3, FX = .55, LOOP = 56.4014; let ac, bed, bus, buf = {};
const load = n => buf[n] ??= fetch(`sfx/${n}`).then(r => r.arrayBuffer()).then(b => new Promise((y, x) => ac.decodeAudioData(b, y, x))).catch(() => { delete buf[n]; });
const fade = v => { if (!ac) return; const g = bed.gain, n = ac.currentTime; g.cancelScheduledValues(n); g.setValueAtTime(g.value, n); g.linearRampToValueAtTime(v, n + (v ? 1.4 : .5)); };
async function music() {
 if (!AC) return; if (!ac) { ac = new AC(); bed = ac.createGain(); bed.gain.value = 0; bed.connect(ac.destination); bus = ac.createGain(); bus.gain.value = FX; bus.connect(ac.destination); }
 ac.resume(); const b = await load('music.mp3'); if (!b) return;
 if (!bed.src) { const s = bed.src = ac.createBufferSource(); s.buffer = b; s.loop = true; s.loopStart = .5; s.loopEnd = .5 + LOOP; s.connect(bed); s.start(0, .5); ['swish', 'pop', 'ding', 'thud'].forEach(n => load(n + '.wav')); }
 fade(sound && on && seen && !document.hidden ? BED : 0);
}
const hit = async n => { if (!sound || !ac) return; const b = await load(n + '.wav'); if (!b) return; const s = ac.createBufferSource(); s.buffer = b; s.connect(bus); s.start(); };
document.addEventListener('visibilitychange', () => ac && fade(sound && on && seen && !document.hidden ? BED : 0));

// backgrounds
const setBg = (s, f) => { s.classList.toggle('grid9', f == 'grid'); if (f == 'grid') return; const big = /^(print|rays)/.test(f), z = { c: '620px', t: '300px', w: '1000px', p: '260px', z: '260px', s: '420px' }[f[0]]; s.style.setProperty('--bgi', `url(${new URL(`patterns/${f}.svg`, document.baseURI)})`); s.style.setProperty('--bgs', big ? 'cover' : z); };
scs.forEach((s, i) => { setBg(s, s.dataset.bg); if (i && i < N - 1) s.querySelector('.kick').insertAdjacentHTML('afterbegin', `<i>${Z.ar(i + 1)}</i>`); $$('.tagp', s).forEach((b, k) => b.style.setProperty('--i', k)); });

// mascot: one rig for idling and building, one for reactions
cv.innerHTML = '<div class="a"><div style="left:130px;top:190px;width:820px;height:820px"></div></div><div class="b"></div>';
const [ra, rb] = cv.children, rig = ra.firstChild; rigMount(rig, 'rig/'); let R; // reactions measure their box, so they mount on first show
mas.insertAdjacentHTML('beforeend', '<svg class="str" viewBox="0 0 1080 1080">' + ['M470 330L268 172', 'M430 600L200 572', 'M610 735L848 652', 'M590 870L800 938'].map(d => { const [x, y] = d.match(/\d+/g); return `<path d="${d}"/><path d="${d}"/><circle cx="${x}" cy="${y}" r="16"/>`; }).join('') + '</svg>');
const act = n => { rq = [n, now()]; };
const REST = ['asm', '', 'wow', 'smart', 'talk', 'love', '', '', '', '', 'love', 'win'];
function frame() {
 if (!on) return; requestAnimationFrame(frame);
 const [n, s] = rq, t = still ? 99 : now() - s, d = n == 'asm' ? 2.8 : REACT[n] || 0, r = n && n != 'asm' && (t < d || n == 'talk');
 ra.style.visibility = r ? 'hidden' : ''; rb.style.visibility = r ? '' : 'hidden';
 if (r) R(n, n == 'talk' ? t % d : t); else if (n == 'asm' && t < d) rigAsm(rig, t); else rigIdle(rig, still ? 0 : Math.max(0, t - d));
 if (auto && !busy) { const p = Math.min(1, (now() - t0) / 7.5); $('pins').children[cur].firstChild.style.setProperty('--pg', p * 100 + '%'); if (p >= 1) cur < N - 1 ? go(cur + 1, 1) : play(false); }
}
function place(jump) {
 const m = scs[cur].querySelector('[data-m]'), b = m && m.getBoundingClientRect(); mas.classList.toggle('now', !!jump); mas.classList.toggle('who', cur == 1);
 if (b && b.width > 8) { mas.style.transform = `translate(${b.left}px,${b.top}px) scale(${b.width / 1080})`; mas.style.visibility = ''; }
 else { mas.style.transform = `translate(${rtl ? -20 : innerWidth}px,${innerHeight}px) scale(.12)`; if (jump) mas.style.visibility = 'hidden'; }
 if (jump) mas.offsetWidth, mas.classList.remove('now');
}

// lens wipe
function wipe(a, b, x, y, done) {
 b.style.zIndex = 2; if (a) a.style.zIndex = 1; b.hidden = false;
 if (still || !a) { done(); return; }
 const M = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) + 60, D = 620, s = performance.now(); ring.hidden = false; ring.style.left = x + 'px'; ring.style.top = y + 'px';
 const step = ms => { const p = Math.min(1, Math.max(0, (ms - s) / D)), e = p < .32 ? .16 * (1 - (1 - p / .32) ** 3) : .16 + .84 * ((p - .32) / .68) ** 2.2, r = M * e; b.style.clipPath = `circle(${r}px at ${x}px ${y}px)`; ring.style.width = ring.style.height = 2 * r + 'px'; p < 1 ? requestAnimationFrame(step) : (b.style.clipPath = '', ring.hidden = true, done()); };
 b.style.clipPath = `circle(0 at ${x}px ${y}px)`; requestAnimationFrame(step);
}
function go(i, byAuto) {
 i = Math.max(0, Math.min(N - 1, i)); if (busy || i == cur) return; if (!byAuto && auto) play(false);
 const a = scs[cur], b = scs[i], first = !a; busy = true; cur = i; b.classList.add('on'); hit('swish');
 const n = $('tnext').getBoundingClientRect(), x = first ? 0 : innerWidth * (rtl ? .32 : .68), y = innerHeight * .46;
 [...$('pins').children].forEach((p, k) => { p.classList.toggle('was', k <= i); k == i ? p.setAttribute('aria-current', 'step') : p.removeAttribute('aria-current'); p.firstChild.style.removeProperty('--pg'); p.classList.toggle('auto', auto && k == i); });
 $('tprev').disabled = !i; $('tnext').style.visibility = i == N - 1 ? 'hidden' : ''; history.replaceState(null, '', location.search + (i ? '#tour-' + (i + 1) : '#tour'));
 wipe(a, b, x, y, () => { if (a) { a.hidden = true; a.classList.remove('on'); } busy = false; t0 = now(); });
 place(first); act(REST[i]); (ENTER[b.dataset.sc] || (() => {}))(b);
 if (b.dataset.sc != 'chan') $('tvid').pause();
}
const play = v => { auto = v; t0 = now(); $('tplay').innerHTML = use(v ? 'pause' : 'play'); $('tplay').setAttribute('aria-pressed', v); const p = $('pins').children[cur]; p && p.classList.toggle('auto', v); if (v && cur == N - 1) { auto = false; go(0); play(true); } };

// scene toys
const press = (box, b) => $$('button', box).forEach(x => x.setAttribute('aria-pressed', x == b));
const react = k => { const r = Z.REACTS.find(r => r[0] == k); press($('treact'), $('treact').querySelector(`[data-k=${k}]`)); $('trw').textContent = r[2]; act(k); hit('pop'); };
$('treact').innerHTML = Z.REACTS.map(([k, n]) => `<button data-k="${k}">${n}</button>`).join(''); $('treact').onclick = e => { const k = e.target.dataset.k; if (k) { play(false); react(k); } };
const cta = k => { const r = Z.CTAS.find(r => r[0] == k); press($('tctas'), $('tctas').querySelector(`[data-k=${k}]`)); $('tcw').textContent = r[2]; Z.setCta(k); hit('pop'); };
$('tctas').innerHTML = Z.CTAS.map(([k, n]) => `<button data-k="${k}">${n}</button>`).join(''); $('tctas').onclick = e => { const k = e.target.dataset.k; if (k) { play(false); cta(k); } };
const PAINT = [0, 4, 2, 1, 6, 3].map(i => Z.COLORS[i]), HT = [96, 84, 72, 60, 48, 40];
$('tpaint').innerHTML = PAINT.map(([n, , h, f = '#2E0E07'], i) => `<button data-hex="${h}" style="--c:${h};--f:${f};--h:${HT[i]}%;--i:${i}" aria-label="${n} ${h}"><span dir="auto">${n}</span></button>`).join('');
const FONTS = [['Lalezar', 'لازم!', 'للثامبنيل والأختام بس'], ['Baloo Bhaijaan 2', 'قضية', 'العناوين والزراير'], ['Readex Pro', 'ليه تتفرج', 'الشرح والكابشن']].map(f => [f[0], f[1], T(f[2])]);
let ft = 0; const font = i => { ft = i; const w = $('tword'), [n, x, d] = FONTS[i]; w.className = 'word f' + i; w.firstChild.textContent = x; w.lastChild.innerHTML = `<b class="ltr">${n}</b> · ${d}`; press($('tfonts'), $('tfonts').children[i]); if (!still) w.firstChild.animate([{ transform: 'scale(.6) rotate(-6deg)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 360, easing: 'cubic-bezier(.34,1.56,.64,1)' }); };
$('tfonts').innerHTML = FONTS.map(f => `<button><span class="ltr">${f[0]}</span></button>`).join(''); $('tfonts').onclick = e => { const b = e.target.closest('button'); if (b) { play(false); held = 1; font([...$('tfonts').children].indexOf(b)); hit('pop'); } };
const pat = i => { const f = Z.PATS[i][1]; setBg(scs[5], f); press($('tpats'), $('tpats').children[i]); };
$('tpats').innerHTML = Z.PATS.map(p => `<button aria-label="${p[2]}" title="${p[2]}" style="background-image:url(patterns/${p[1]}.webp)"></button>`).join(''); $('tpats').onclick = e => { const i = [...$('tpats').children].indexOf(e.target); if (i >= 0) { play(false); held = 1; pat(i); act('wow'); hit('pop'); } };
$('tboard').innerHTML = [['frame-polaroid', 22, 28, 38, -8], ['obj-popcorn', 22, 24, 20, 6], ['obj-folder', 70, 22, 30, 7], ['lens', 50, 50, 30, 0], ['stamp-must', 53, 90, 42, -5], ['obj-coin', 90, 47, 17, 10], ['obj-mic', 11, 69, 21, -10], ['obj-camera', 85, 73, 23, -7], ['obj-question', 45, 11, 18, -6], ['obj-bulb', 91, 13, 17, 9], ['obj-heart', 18, 92, 15, -12], ['obj-cap', 9, 45, 17, 8], ['tag-movies', 31, 70, 22, 4]].map(([f, x, y, w, r], i) => `<img src="elements/png/${f}.png" alt="" draggable="false" style="--x:${x};--y:${y};--w:${w};--r:${r}deg;--i:${i}">`).join('');
{ let g; const b = $('tboard'); b.onpointerdown = e => { if (e.target == b) return; e.preventDefault(); play(false); g = { el: e.target, x: e.clientX, y: e.clientY, dx: +e.target.dataset.x || 0, dy: +e.target.dataset.y || 0 }; b.append(g.el); g.el.style.animation = 'none'; g.el.classList.add('drag'); b.setPointerCapture(e.pointerId); hit('pop'); };
 b.onpointermove = e => { if (!g) return; const x = g.dx + e.clientX - g.x, y = g.dy + e.clientY - g.y; g.el.dataset.x = x; g.el.dataset.y = y; g.el.style.setProperty('--dx', x + 'px'); g.el.style.setProperty('--dy', y + 'px'); };
 b.onpointerup = b.onpointercancel = () => { if (g) { g.el.classList.remove('drag'); hit('thud'); g = 0; } }; }
const deck = $('tdeck'); deck.innerHTML = Z.SOC.filter(s => s[0] == T('ثامبنيل')).map(([, f, n], i) => `<img src="social/${f}.webp" alt="${n}" style="--p:${i}">`).join('');
const flip = () => { const l = $$('img', deck), top = l.find(x => x.style.getPropertyValue('--p') == 0); if (!top || deck.dataset.b) return; deck.dataset.b = 1; top.classList.add('fly'); hit('swish'); setTimeout(() => { l.forEach(x => x.style.setProperty('--p', (+x.style.getPropertyValue('--p') + l.length - 1) % l.length)); top.classList.remove('fly'); delete deck.dataset.b; }, still ? 0 : 260); };
deck.onclick = () => { play(false); held = 1; flip(); };
$('torbit').innerHTML = '<div class="sp">' + Z.ACC.map(([p, n, h, u], i) => `<a href="${u}" target="_blank" rel="noopener" aria-label="${n}" title="${n}" style="--a:${i * 60 + 30}deg"><span>${Z.app(p)}</span></a>`).join('') + '</div>';
const wtx = scs[1].querySelector('.tx p'); $$('.tagp').forEach(b => b.onclick = () => { play(false); press(scs[1].querySelector('.vis'), b); wtx.textContent = T(b.dataset.n); if (!still) wtx.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], 220); hit('ding'); });
const ENTER = { react: () => react('wow'), cta: () => cta('sub'), type: () => { held = 0; font(0); }, pats: () => { held = 0; }, thumb: () => { held = 0; }, chan: () => $('tvid').play().catch(() => {}), end: () => setTimeout(() => hit('thud'), 1000) };
setInterval(() => { if (!on || busy || held || still || document.hidden) return; const s = scs[cur].dataset.sc; if (s == 'type') font((ft + 1) % 3); if (s == 'pats') { const a = $$('button', $('tpats')).findIndex(x => x.getAttribute('aria-pressed') == 'true'); pat([5, 9, 13, 2, 17, 19][(([5, 9, 13, 2, 17, 19].indexOf(a)) + 1) % 6]); } if (s == 'thumb') flip(); }, 2100);

// controls
$('pins').innerHTML = scs.map((s, i) => `<button aria-label="${Z.ar(i + 1)}. ${s.querySelector('.kick').textContent}" title="${s.querySelector('.kick').textContent.replace(/^[٠-٩\d]+/, '')}"><i>${Z.ar(i + 1)}</i></button>`).join('');
$('pins').onclick = e => { const b = e.target.closest('button'); b && go([...$('pins').children].indexOf(b)); };
$('tnext').onclick = () => go(cur + 1); $('tprev').onclick = () => go(cur - 1); $('tplay').onclick = () => { if (!auto && !sound && wants()) setSound(true); play(!auto); };
$$('[data-go]').forEach(b => b.onclick = () => { if (!sound && wants()) setSound(true); go(+b.dataset.go); });
const snd = () => { $('tsnd').innerHTML = use(sound ? 'snd' : 'mute'); $('tsnd').setAttribute('aria-pressed', sound); };
const setSound = (v, keep) => { sound = v; snd(); if (keep) try { localStorage.zySound = v ? 1 : 0; } catch {} if (v) music(); else fade(0); };
snd(); $('tsnd').onclick = () => { setSound(!sound, 1); hit('ding'); };
const wants = () => { try { return localStorage.zySound != '0'; } catch { return true; } }; // starting the tour starts the music, unless it was muted before
addEventListener('keydown', e => { if (!on || e.ctrlKey || e.metaKey || e.altKey) return; const f = rtl ? 'ArrowLeft' : 'ArrowRight', p = rtl ? 'ArrowRight' : 'ArrowLeft'; if (e.key == f || e.key == 'PageDown' || e.key == 'ArrowDown') go(cur + 1); if (e.key == p || e.key == 'PageUp' || e.key == 'ArrowUp') go(cur - 1); });
let wl = 0; EMB || tour.addEventListener('wheel', e => { if (e.target.closest('#treact') || e.ctrlKey) return; const n = Date.now(); if (Math.abs(e.deltaY) + Math.abs(e.deltaX) < 12 || n - wl < 900) return; wl = n; go(cur + (e.deltaY > 0 || (!e.deltaY && (e.deltaX > 0) != rtl) ? 1 : -1)); }, { passive: true });
let sw; tour.addEventListener('pointerdown', e => sw = e.target.closest('.board,.chips,.pins,a') ? 0 : [e.clientX, e.clientY]); tour.addEventListener('pointerup', e => { if (!sw) return; const x = e.clientX - sw[0], y = e.clientY - sw[1]; sw = 0; if (Math.abs(x) > 60 && Math.abs(x) > Math.abs(y) * 1.5) go(cur + ((x > 0) == rtl ? 1 : -1)); }); tour.style.touchAction = 'pan-y';
new ResizeObserver(() => on && cur >= 0 && !busy && place(1)).observe(tour);

window.tourShow = v => { tour.hidden = !v; if (v && !R) R = reactMount(rb, 'rig/', 'a/'); const was = on; on = v; if (!v) { play(false); fade(0); $('tvid').pause(); return; } if (sound) music(); const i = Math.min(N, +(location.hash.match(/-(\d+)/) || [, 1])[1]) - 1; if (cur < 0 || was || i) go(i); else { act(REST[cur]); if (scs[cur].dataset.sc == 'chan') $('tvid').play().catch(() => {}); } if (!was) { requestAnimationFrame(frame); requestAnimationFrame(() => place(1)); } };
if (EMB) {
 document.body.classList.add('embed');
 $$('a[href^="#"]', tour).forEach(a => { const u = new URL(location.href); u.searchParams.delete('embed'); u.hash = a.hash; a.href = u; a.target = '_blank'; a.rel = 'noopener'; });
 new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (!seen && auto) play(false); if (ac) fade(sound && on && seen && !document.hidden ? BED : 0); }, { threshold: .15 }).observe(tour);
}
play(false); if (document.body.classList.contains('touring')) tourShow(true); document.fonts.ready.then(() => on && !busy && place(1));
}
