import json,numpy as np,soundfile as sf,subprocess as sp
from scipy.signal import resample_poly
from lines import L
SR=44100;R=json.load(open('gen.json'));bed,_=sf.read('bed.wav');old,_=sf.read('voc.wav');V=np.zeros(len(bed));rep=[]
OV=json.load(open('pick.json')) if __import__('os').path.exists('pick.json') else {}
def trim(a):
    q=np.flatnonzero(abs(a)>.02*abs(a).max());return a[max(0,q[0]-300):q[-1]+900]
def cut(x,sr,t0,t1):   # quietest moment between two words
    a,b=int(max(0,t0-.05)*sr),int((t1+.05)*sr);e=np.convolve(x[a:b]**2,np.ones(480)/480,'same');return a+int(e.argmin())
for i,(w,t,_,P) in enumerate(L):
    T=[r for r in R[str(i)] if r['ok']] or R[str(i)];c=R[str(i)][OV[str(i)]] if str(i) in OV else min(T,key=lambda r:abs(np.log(r['len']/r['want'])))
    x,sr=sf.read(c['f']);W=c['w'];k=0;C=[0]
    for n,_,_ in P[:-1]:k+=n;C.append(cut(x,sr,W[k-1][2],W[k][1]))
    C.append(len(x));lev=np.sqrt((x[abs(x)>.02]**2).mean())
    for j,(n,b,e) in enumerate(P):
        p=trim(x[C[j]:C[j+1]]);d=len(p)/sr;nxt=P[j+1][1] if j+1<len(P) else (L[i+1][3][0][1] if i+1<len(L) else 38.6);room=min(nxt-.03,e+.3)-b
        r=d/room if d>room else max(d/(e-b),.85) if d<(e-b) else 1;r=min(r,1.45)
        sf.write('p.wav',p,sr);sp.run(['ffmpeg','-y','-loglevel','error','-i','p.wav','-af',f'rubberband=tempo={r:.4f}:formant=preserved' if True else f'atempo={r:.4f}','-ar',str(SR),'q.wav'],check=True)
        q,_=sf.read('q.wav');f=200;q[:f]*=np.linspace(0,1,f);q[-f:]*=np.linspace(1,0,f);s=int(b*SR);q=q[:len(V)-s];V[s:s+len(q)]+=q*.11/lev;rep.append((t[:14],j,c['f'],f'{d:.2f}->{len(q)/SR:.2f}',f'slot {e-b:.2f}',f'x{r:.2f}','OVER' if s/SR+len(q)/SR>nxt+.02 else ''))
for r in rep:print(*r)
rm=lambda a:np.sqrt((a[abs(a)>.02]**2).mean());V*=rm(old.mean(1))/rm(V)
# the same small room for every voice, so they sit in the bedroom
ir=np.random.default_rng(3).standard_normal(int(.16*SR))*np.exp(-np.arange(int(.16*SR))/(.035*SR));ir/=np.sqrt((ir**2).sum());wet=np.convolve(V,ir)[:len(V)]*.07
m=bed+(V+wet)[:,None];sf.write('mix.wav',m/max(1,abs(m).max()/.95),SR);sf.write('newvoc.wav',V/abs(V).max()*.9,SR)
