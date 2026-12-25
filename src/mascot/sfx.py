# Same recipes as claude/motion-template/sfx.py (the ones used here)
import numpy as np,wave,os
SR=48000;os.makedirs('sfx',exist_ok=True);rng=np.random.default_rng(7)
def env(n,a=.002,r=.1):
    t=np.arange(n)/SR;return np.minimum(1,t/max(a,1e-4))*np.exp(-t/r)
def save(k,x,g):
    x=x/(abs(x).max()+1e-9)*g
    with wave.open(f'sfx/{k}.wav','w') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes())
def sweep(a,b,d):
    n=int(SR*d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(np.arange(n)/n))/SR)
def lp(x,k):
    from scipy.signal import lfilter;return lfilter([k],[1,k-1],x)
n=int(SR*.12);save('pop',sweep(900,420,.12)*env(n,.001,.03),.7)
n=int(SR*.06);save('tick',sweep(1800,1400,.06)*env(n,.0005,.012),.55)
n=int(SR*.35);t=np.arange(n)/SR;save('swish',lp(rng.standard_normal(n),.15)*np.sin(np.pi*t/.35)**3,.45)
n=int(SR*.9);t=np.arange(n)/SR;save('ding',(np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t)+.25*np.sin(2*np.pi*3951*t))*env(n,.002,.25),.55)
n=int(SR*.35);save('thud',sweep(140,55,.35)*env(n,.001,.08)+.35*lp(rng.standard_normal(n),.35)*env(n,.0005,.02),.9)
n=int(SR*.09);save('bubble',sweep(500,2400,.09)*env(n,.0005,.02),.6)
