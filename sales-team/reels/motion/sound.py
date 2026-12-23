"""Original music and hits for the motion reels, synthesised from scratch (no samples, no licences). hits sit on the cuts."""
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
def riser(d): t=T(d); u=t/d; return flt(r.normal(size=t.size),'high',900)*u**2.4*.5+np.sin(2*np.pi*np.cumsum(140+1300*u**2)/SR)*u**2*.3
def e808(m,d): t=T(d); f=hz(m)*(1+1.2*np.exp(-t*40)); return np.tanh(3.2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/(d*.9)))*np.minimum(1,(d-t)/.03)*.75
def tear(d=.16): t=T(d); return np.sign(np.sin(2*np.pi*np.repeat(r.uniform(90,2400,int(np.ceil(t.size/500))),500)[:t.size]*t))*np.repeat(r.integers(0,2,int(np.ceil(t.size/350))),350)[:t.size]*.25
def crash(): t=T(1.8); return flt(r.normal(size=t.size),'high',3500)*env(t,.001,.5)*.4
def lead(m,d): t=T(d); f=hz(m); return flt(np.tanh(2.5*np.sin(2*np.pi*f*t+2.2*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*9))),'low',4200)*env(t,.002,d*.45)*.22
def tee(p):
    B=60/140; m=Mix(12.4); a=lambda x,b,*g,**k: m.add(x,b*B,*g,fx=True,**k)
    a(flt(r.normal(size=int(.55*SR)),'band',[2500,8000])*np.sin(np.pi*T(.55)/.55)**2,0,.55)                # the "shh"
    for i in range(12): a(hat(.012),i*.5,.35,pan=.3*(-1)**i)
    m.add(bass(33,2.2),0,.3); a(whoosh(.5),2,.6); m.add(bass(33,1.6),2.5*B,.35)
    for i in range(12): a(key(),2.75+i*.2,.7)
    a(tear(.07),5.2,.9); a(tear(.07),5.66,.9); a(riser(1.7*B+.7),5.99-.7/B+.0,.75)
    for i in range(5): a(whoosh(.2),6.2+[0,.55,.9,1.15,1.35][i],.35+.08*i)
    for x in (5.99+1.7,): m.fx[int(x*B*SR):int(8*B*SR)]*=0; m.mus[int(x*B*SR):int(8*B*SR)]*=0             # full silence before the drop
    root=[33,33,36,31]; L=[69,72,69,76,74,72,69,67]
    for b in range(8,24):
        q=(b-8)%4; bar=(b-8)//4
        if b<23:
            if q in(0,3) or b in(9,): m.k(b*B,1)
            if q==2 or q==0 and b>8 and 0: pass
            if q in(1,3): a(clap(),b,.95)
            if q in(0,2): m.add(e808(root[bar],B*(1.4 if q==0 else .9)),b*B,.85)
            if q==1: m.k((b+.5)*B,.8); m.add(e808(root[bar]+(12 if bar%2 else 0),B*.45),(b+.5)*B,.75)
            n=4 if q<3 else 8
            for j in range(n): a(hat(.018),b+j/n,.5 if j%2==0 else .32,pan=.25)
            m.add(lead(L[(b-8)%8],.22),b*B,1); m.add(lead(L[(b-6)%8]-12,.16),(b+.5)*B,.8,.3); m.add(lead(L[(b-7)%8],.12),(b+.75)*B,.6,-.3)
    a(boom(),8,1.2); a(crash(),8,1); a(boom(),16,.8); a(crash(),16,.7); a(boom(),17,.7); a(tear(),11.72,1); a(tear(.2),19.5,1); a(tear(.2),23.4,1)
    for x in (8.85,9.85,11.9,20,20.45): a(whoosh(.32),x,.9)
    a(riser(B*1.1),14.9,.7); a(boom(),20.5,.5); a(boom(),23.45,.9); m.add(e808(33,1.5),23.45*B,.8); end(m,23.4*B-.22); m.save(p)
def shorts(p):
    B=60/126; m=Mix(11.4); a=lambda x,b,*g,**k: m.add(x,b*B,*g,fx=True,**k); squeak=lambda i:(lambda t:np.sin(2*np.pi*np.cumsum(380+240*i+500*t/.3+60*np.sin(t*160))/SR)*np.sin(np.pi*t/.3)*.3)(T(.3))
    for i in range(4): a(boom(),i,.85); a(squeak(i),i+.05,.8); m.k(i*B,.9); a(hat(.05),i+.5,.6)
    a(riser(B*1.9),2,.65); m.fx[int(3.8*B*SR):int(4*B*SR)]*=0
    a(boom(),4,1.2); a(crash(),4,1); a(sum(pop(60+i*5) if i==0 else np.roll(pop(60+i*5),i*900) for i in range(3)),4,.6)
    ro=[36,36,34,41]; ch=[(60,63,67),(60,63,67),(58,62,65),(60,65,68)]
    for b in range(4,18):
        bar=(b//2)%4; brk=12.6<b<13.9 and 0
        m.k(b*B,.95); a(clap(),b,.8) if b%2 else None; a(hat(.07),b+.5,.8,pan=.2); a(hat(),b+.25,.4,pan=-.2); a(hat(),b+.75,.4,pan=-.2)
        for o,n,d in ((.0,0,.3),(.5,12,.18),(.75,0,.2)): m.add(bass(ro[bar]+n,d),(b+o)*B,.85)
        m.add(stab(ch[bar],.22,3000),(b+.5)*B,1.5); m.add(stab(ch[bar],.12,2200),(b+.25)*B,.8) if b%2 else None
        if b>=8: m.add(pluck(ch[bar][b%3]+12,.3),b*B,.55,-.3); m.add(pluck(ch[bar][(b+2)%3]+24,.3),(b+.75)*B,.4,.3)
    for i in range(1,4): a(pop(58+i*5),4+i,.9); a(whoosh(.25),3.8+i,.4)
    a(tear(.16),7.62,1); a(tear(.14),11.7,1); a(whoosh(.35),7.85,1); a(whoosh(.35),8.75,1.1); a(whoosh(.35),9.75,1.1); a(boom(),11,.6); a(whoosh(.8),12,.8); a(boom(),12.8,1); a(crash(),12.8,.5); a(riser(B*.8),13.2,.6)
    for i in range(3): a(boom(),14+i*.5,.6); a(whoosh(.25),13.9+i*.5,.6); a(pop(65+i*4),16+i*.5,.7)
    a(boom(),18.4,1); a(crash(),18.4,.6); m.add(stab((60,63,67,72),1.8,2600),18.4*B,1.6); m.add(bass(36,1.4),18.4*B,.8); end(m,18.4*B-.22); m.save(p)
# one engine for the other reels: bpm, bars of groove, breaks, and hits given as (sound, beat, gain)
def groove(p,bpm,total,first,last,brk,roots,ch,kind,hits,wall):
    B=60/bpm; m=Mix(total)
    for b in range(first,last):
        if b in brk: continue
        q=b%4; bar=(b//4)%len(roots); R,C=roots[bar],ch[bar]
        if kind=='house': m.k(b*B,.95); a=[(0.5,0,.3),(.75,12,.12)]
        elif kind=='trap': (m.k(b*B,1) if q in(0,3) else None); a=[(0,0,.9)] if q in(0,2) else [(.5,0,.4)]
        else: (m.k(b*B,1) if q in(0,2) else m.k((b+.5)*B,.7) if q==1 else None); a=[(0,0,.4),(.5,7,.2)]
        if q%2: m.add(clap(),b*B,.85,fx=True)
        for o,n,d in a: m.add((e808 if kind=='trap' else bass)(R+n,d*(B if kind=='trap' else 1)),(b+o)*B,.85)
        for j in range(4): m.add(hat(.06 if j==2 else .018),(b+j/4)*B,.6 if j%2==0 else .33,.25*(-1)**j,fx=True)
        if kind!='trap': m.add(stab(C,.2,2600),(b+(.5 if q%2 else .25))*B,1.2)
        for j,(o,g) in enumerate(((0,.5),(.5,.4),(.75,.3))): m.add((pluck if kind!='trap' else lead)(C[(b+j)%3]+(12 if kind!='trap' else 0),.25),(b+o)*B,g*(1 if kind!='trap' else 1.7),.35*(-1)**j)
    F=dict(boom=boom,crash=crash,whoosh=lambda:whoosh(.4),tear=tear,pop=lambda:pop(70),click=lambda:key()+0*key(),glint=glint,riser=lambda:riser(B*2),sand=lambda:sand(1.2),clap=clap,scratch=lambda:flt(r.normal(size=int(.13*SR)),'band',[1200,5000])*np.sin(np.pi*T(.13)/.13),thud=lambda:kick())
    for n,b,g in hits: m.add(F[n](),max(0,b*B),g,fx=True)
    e=last*B; m.add(boom(),e,.9,fx=True); m.add(crash(),e,.5,fx=True); m.add(stab(ch[0]+(ch[0][0]+12,),1.8,2200),e,1.6); m.add(bass(roots[0],1.4),e,.7)
    if wall:
        m.add(glint(),e+.3,.6,fx=True)
        for i in range(16): m.add(key(),e+.35+i*.018,.35,fx=True)
    else: end(m,e-.22)
    m.save(p)
Am,F_,G_,C_=(57,60,64),(57,60,65),(55,59,62),(55,60,64)
R=range
night=lambda p:groove(p,130,10.2,4,16,(),[33,29,31,33],[Am,F_,G_,Am],'house',[('pop',0,.8),('scratch',1,.8),('scratch',1.5,.8),('whoosh',2,.6),('riser',1.3,.4),('click',3,1.5),('boom',3.05,.7),('boom',4,1.2),('crash',4,1),('tear',5.7,1),('whoosh',4.85,.8),('whoosh',5.85,.8),('whoosh',6.85,.8)]+[('click',8+i,1.6) for i in R(4)]+[('pop',8.3+i,.8) for i in R(4)]+[('boom',12,1),('boom',13,.7),('glint',14,.8)],True)
pink=lambda p:groove(p,136,11,0,19,(6,7),[36,34,36,41],[(60,63,67),(58,62,65),(60,63,67),(60,65,68)],'trap',[('scratch',i+.5,1.3) for i in R(6)]+[('whoosh',i-.15,.5) for i in R(1,7)]+[('click',6+i*.33,1) for i in R(5)]+[('riser',5.9,.5),('boom',8,1.3),('crash',8,1),('whoosh',8.85,1),('whoosh',9.85,1),('tear',10.75,1),('whoosh',11.85,1),('boom',12,.8),('boom',16,.9),('tear',15.7,1)],True)
desert=lambda p:groove(p,110,11.6,4,16,(),[33,33,29,31],[Am,(57,62,65),F_,G_],'half',[('sand',0,1.6),('riser',2,.6),('whoosh',.2,.6),('boom',4,1.2),('crash',4,.9),('whoosh',4.85,.8),('whoosh',5.85,.8),('whoosh',6.85,.8),('sand',7.8,2),('whoosh',7.9,1.2),('whoosh',9.8,1),('boom',10,.8),('tear',11.75,.9),('boom',12,1),('boom',13,.6),('glint',14,.7)],False)
week=lambda p:groove(p,124,10.4,0,15,(7,),[36,41,43,36],[C_,(57,60,65),(59,62,67),C_],'house',[('scratch',i+.84,1.4) for i in R(7)]+[('thud',i,.4) for i in R(7)]+[('scratch',7+i*.12,1) for i in R(7)]+[('boom',8,1.1),('crash',8,.8)]+[('whoosh',7.9+i*.5,.6) for i in R(8)]+[('boom',12,.9)]+[('pop',12+i*.14,.7) for i in R(7)],False)
nofit=lambda p:groove(p,132,9.9,7,15,(),[33,29,31,28],[Am,F_,G_,(56,59,64)],'half',[('click',i*.25,1.6) for i in R(12)]+[('thud',i,.6) for i in R(3)]+[('whoosh',2.6,.7),('boom',3,.8),('whoosh',3.7,.7),('boom',4,.9),('riser',4.6,.8),('boom',7,1.3),('crash',7,1),('whoosh',8.85,1),('tear',9.7,1),('whoosh',10.85,1),('tear',11.75,1),('boom',12,.9),('boom',12.5,.8),('boom',13,.9)],True)
globals()[sys.argv[1]](sys.argv[2])
