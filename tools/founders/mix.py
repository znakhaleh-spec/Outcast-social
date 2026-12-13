import json,numpy as np,soundfile as sf,subprocess,sys,os
T=json.load(open('timing.json')); R=48000
def res(a,sr): return np.interp(np.arange(int(len(a)*R/sr))*sr/R,np.arange(len(a)),a)
CH={'ep1':(80,[220.0,174.61,261.63,196.0]),'ep2':(68,[220.0,146.83,174.61,164.81]),'ep3':(84,[174.61,196.0,220.0,261.63]),'ep4':(96,[261.63,196.0,220.0,174.61])}
rng=np.random.default_rng(4)
for ep,(bpm,roots) in CH.items():
    D=T[ep]['total']; n=int(D*R); t=np.arange(n)/R; voice=np.zeros(n); mus=np.zeros(n)
    for i,l in enumerate(T[ep]['lines']):
        a,sr=sf.read(f'tts/{ep}-{i}.wav'); a=res(a,sr); a*=0.55/max(.05,np.abs(a).max()); s=int(l['vstart']*R); m=min(len(a),n-s); voice[s:s+m]+=a[:m]
    beat=60/bpm; bar=beat*4
    for k in range(int(D/bar)+1):
        s=int(k*bar*R); L=min(int((bar+.5)*R),n-s)
        if L<=0: break
        u=np.arange(L)/R; env=np.minimum(1,u/.5)*np.minimum(1,(L/R-u)/.5); r=roots[k%4]
        ratios=(1,1.189,1.498) if r in(220.0,146.83,164.81) else (1,1.26,1.498)
        for q in ratios:
            mus[s:s+L]+=.05*env*(np.sin(2*np.pi*r*q*u)+.25*np.sin(4*np.pi*r*q*u))
        mus[s:s+L]+=.09*env*np.sin(np.pi*r*u)
        for j in range(8):
            ps=s+int(j*beat/2*R); pl=min(int(.3*R),n-ps)
            if pl>0:
                v=np.arange(pl)/R; f=r*2*[1,1.5,2,1.5][j%4]; mus[ps:ps+pl]+=.035*np.sin(2*np.pi*f*v)*np.exp(-v*14)
    for k in range(int(D/beat)):
        s=int(k*beat*R); u=t[:min(int(.3*R),n-s)]
        mus[s:s+len(u)]+=(.16 if ep!='ep2' else .10)*np.sin(2*np.pi*(46*u+36*(1-np.exp(-u*30))/30))*np.exp(-u*12)
    for l in T[ep]['lines'][1:]:
        L=int(.35*R); s=int((l['start']-.2)*R); nz=np.convolve(rng.standard_normal(L),np.ones(20)/20,'same')
        mus[s:s+L]+=.12*nz*np.sin(np.pi*np.arange(L)/L)**2
    for l in T[ep]['lines']:
        hit={'stamp':.55,'bump':.95}.get(l['scene'])
        if hit:
            s=int((l['start']+hit)*R); u=np.arange(int(.5*R))/R; mus[s:s+len(u)]+=.6*(np.sin(2*np.pi*60*u)+.5*rng.standard_normal(len(u))*np.exp(-u*40))*np.exp(-u*9)
    env=np.convolve(np.abs(voice),np.ones(int(.25*R))/int(.25*R),'same') if False else None
    from numpy.fft import rfft,irfft
    k=int(.25*R); c=np.cumsum(np.concatenate([np.zeros(k//2),np.abs(voice),np.zeros(k)])); env=(c[k:k+n]-c[:n])/k
    duck=1-.55*np.clip(env/.03,0,1)
    mix=voice+mus*duck*0.85
    mix*=np.minimum(1,t/.05)*np.minimum(1,(D-t)/.6); mix*=min(1,.92/np.abs(mix).max())
    sf.write(f'{ep}.wav',mix,R)
