"""Original music and hits for the two motion reels, synthesised from scratch (no samples, no licences). 120 BPM, hits sit on the cuts."""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; r=np.random.default_rng(5)
def T(d): return np.arange(int(SR*d))/SR
def flt(x,k,f): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def env(t,a,d): return np.minimum(1,t/a)*np.exp(-t/d)
def hz(m): return 440*2**((m-69)/12)
def kick(): t=T(.4); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(46+130*np.exp(-t*32))/SR)*env(t,.001,.13))
def clap(): t=T(.3); n=flt(r.normal(size=t.size),'band',[900,5200]); return n*(sum(np.where(t>=o,np.exp(-(t-o)/.008),0) for o in (0,.011,.022))*.5+np.exp(-t/.07))*.55
def hat(d=.03): t=T(.12); return flt(r.normal(size=t.size),'high',7500)*env(t,.001,d)*.35
def boom(): t=T(1.4); return np.tanh(1.5*np.sin(2*np.pi*np.cumsum(36+80*np.exp(-t*13))/SR)*env(t,.002,.45))+flt(r.normal(size=t.size),'low',500)*env(t,.003,.2)*.4
def whoosh(d=.5): t=T(d); u=t/d; x=r.normal(size=t.size); return (flt(x,'band',[300,1300])*(1-u)+flt(x,'band',[1600,7000])*u)*np.sin(np.pi*u**1.6)**2*.9
def sand(d): t=T(d); u=t/d; return flt(r.normal(size=t.size),'band',[3500,11000])*np.sin(np.pi*u)*(.6+.4*np.sin(2*np.pi*9*t))*.35
def pop(m): t=T(.16); return np.sin(2*np.pi*np.cumsum(hz(m)*(1+.6*np.exp(-t*60)))/SR)*env(t,.001,.045)
def glint(): t=T(.9); return sum(np.sin(2*np.pi*hz(m)*t)*np.exp(-t/(.3-.04*i))*(t>=i*.045) for i,m in enumerate((84,88,91,96)))*.16*np.minimum(1,t/.003)
def key(): t=T(.03); return flt(r.normal(size=t.size),'band',[1800,6000])*env(t,.0005,.006)*.8
def bass(m,d): t=T(d); f=hz(m); return np.tanh(2*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)))*env(t,.004,d*.6)*np.minimum(1,(d-t)/.02)*.6
def stab(ms,d,cut): t=T(d); x=sum(((hz(m)*(1+e)*t)%1)*2-1 for m in ms for e in (-.004,.003)); return flt(x,'low',cut)*env(t,.004,d*.35)*.11
def pluck(m,d=.35): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*20)+.2*np.sin(8*np.pi*f*t)*np.exp(-t*45))*env(t,.002,.12)*.4
class Mix:
    def __init__(s,d): s.n=int(SR*d); s.mus=np.zeros((s.n,2)); s.fx=np.zeros((s.n,2)); s.duck=np.ones(s.n)
    def add(s,x,t,g=1,pan=0,fx=False):
        i=int(t*SR); b=s.fx if fx else s.mus
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,s.n-i)]; b[i:i+len(x),0]+=x*g*(1-max(0,pan)); b[i:i+len(x),1]+=x*g*(1+min(0,pan))
    def k(s,t,g=.9):
        s.add(kick(),t,g,fx=True); i=int(t*SR); u=np.arange(int(.22*SR))/(.22*SR); e=s.duck[i:i+u.size]; e*=(.35+.65*u[:e.size])
    def save(s,p):
        x=s.mus*s.duck[:,None]+s.fx; dl=int(.25*SR); w=np.zeros_like(x); w[dl:]=s.mus[:-dl]*.16; x+=w[:,::-1]
        x=np.tanh(x*.95); x*=.84/abs(x).max(); f=int(.35*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; wavfile.write(p,SR,(x*32767).astype(np.int16))
def end(m,t0):                                   # logo, search bar, typed name
    m.add(whoosh(.5),t0+.15,.35,fx=True); m.add(pop(72),t0+.5,.5,fx=True); m.add(glint(),t0+.8,.7,fx=True)
    for i in range(16): m.add(key(),t0+.85+i*.045,.45,.2*(-1)**i,fx=True)
def hoodie(p):
    m=Mix(14.5); roots=[33,33,29,31]; ch=[(57,60,64),(57,60,64),(53,57,60),(55,59,62)]
    for b in range(24):
        t=b*.5; bar=b//4; q=b%4; brk=5.95<=t<7.0
        if not brk and t<12: (m.k(t) if q in (0,2) else m.add(clap(),t,.6,fx=True))
        if t<12:
            for j in range(4): m.add(hat(.06 if j==2 else .02),t+j*.125,.5 if j%2==0 else .28,.25)
            if q==3 and not brk: m.k(t+.25,.6)
            for o,d in ((0,.42),(.375,.12)) if q in(0,2) else ((.25,.2),): m.add(bass(roots[bar%4],d),t+o,.7)
            if q in (0,3): m.add(stab(ch[bar%4],.5,1100 if t<4.5 else 1900),t+(.25 if q==3 else 0),1)
            if t>=9: m.add(pluck(ch[bar%4][b%3]+12),t,.5,-.3); m.add(pluck(ch[bar%4][(b+1)%3]+12),t+.25,.4,.3)
    m.add(whoosh(.45),0,.7,fx=True); m.add(whoosh(.5),.3,.5,fx=True); m.add(pop(76),1.5,.8,fx=True); m.add(boom(),4.5,1,fx=True)
    for i in range(1,5): m.add(boom(),4.5+i*.25,.22*(1-i*.15),fx=True)
    m.add(sand(1.3),5.75,1,.2,fx=True); m.add(sand(.9),8.1,1,-.2,fx=True)
    for c in (2.5,5.5,8.5,11.5): m.add(glint(),c,.8,fx=True); m.add(whoosh(.55),c+.1,1,fx=True); m.add(boom(),c+.5,.75,fx=True)
    for i in range(3): m.add(pop(60+i*4),8.9+i*.5,.6,fx=True); m.add(pop(67+i*4),10.4+i*.5,.45,fx=True)
    m.add(stab((57,60,64,69),2.3,1700),12,1.6); m.add(bass(33,1.6),12,.7); end(m,11.78); m.save(p)
def cap(p):
    m=Mix(12.5); roots=[36,36,41,43]; ch=[(60,64,67),(60,64,69),(60,65,69),(59,62,67)]
    for b in range(1,20):
        t=b*.5; bar=b//4; q=b%4; brk=3.0<=t<5.0
        if t<1: continue
        if not brk: m.k(t,.85)
        if q%2: m.add(clap(),t,.5 if not brk else .3,fx=True)
        m.add(hat(.05),t+.25,.55,.2); m.add(hat(),t+.375,.3,-.2)
        m.add(bass(roots[bar%4],.2),t+.25,.75); m.add(bass(roots[bar%4]+12,.11),t+.375,.45)
        if q in (1,3): m.add(stab(ch[bar%4],.25,2600),t+.25,1.1)
        for j in (0,1): m.add(pluck(ch[bar%4][(b+j)%3]+12),t+j*.25,.32,.35*(-1)**j)
    for i in range(3): m.add(pop(62+i*2),max(0,-.4+i*.05+.1)+i*.04,.6,fx=True)
    for i in range(5): m.add(pop(69+i),.5+i*.045,.4,fx=True)
    m.add(whoosh(.5),.55,.8,fx=True); m.add(boom(),1.0,1,fx=True); m.add(whoosh(.5),1.75,.6,fx=True); m.add(boom(),2.25,.35,fx=True)
    m.add(whoosh(.6),2.75,1,fx=True); m.add(boom(),3.25,.5,fx=True); m.add(glint(),3.9,.6,fx=True); m.add(whoosh(.45),4.6,.9,fx=True); m.add(boom(),5.0,.7,fx=True); m.add(whoosh(.5),5.85,1,fx=True)
    for i,n in enumerate((60,62,64,65,67,69,72)): m.add(pop(n+12),6.25+i*.25,.75,(i%3-1)*.35,fx=True)
    m.add(boom(),8.25,.6,fx=True); m.add(whoosh(.5),9.2,1,fx=True); m.add(glint(),9.5,.8,fx=True); m.add(whoosh(.5),9.6,.9,fx=True); m.add(boom(),10,.8,fx=True)
    m.add(stab((60,64,67,72),2,2600),10,1.6); m.add(bass(36,1.4),10,.7); end(m,9.78); m.save(p)
{'hoodie':hoodie,'cap':cap}[sys.argv[1]](sys.argv[2])
