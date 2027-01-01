"""human.py <story.json> <work dir>: the young, fast storyteller voice (the user, 1 Jan 2027), acted line by line and word checked.
Needs the Qwen3-TTS venv and model (/tmp/tts/v, /tmp/tts/cv; set up as in hoodie-kit/cloud). Run with /tmp/tts/v/bin/python before voice.py.
Story "voice": "human:Aiden". Writes <work>/human/<key>.wav, which voice.py picks up. A line already made is kept."""
import sys,json,re,os,zlib,numpy as np,torch,soundfile as sf,warnings;warnings.filterwarnings('ignore')
from scipy.signal import resample_poly
from qwen_tts import Qwen3TTSModel;from faster_whisper import WhisperModel
BASE='A young American man telling a wild story in a viral short video. Fast, bright, very expressive, clear diction. '
ACT=dict(calm='Upbeat and matter of fact, a smile in the voice.',spooky='Low, slow and mysterious, as if something is behind you.',scared='Scared, short of breath, voice shaking.',shout='Shouting out loud in panic, very loud.',happy='Laughing with joy, excited.',relief='A big sigh of relief, slower.',shock='Gasping, he cannot believe it.',sad='Sad and quiet, about to cry.',whisper='Leaning in close, telling a secret very quietly.')
key=lambda v,t,f:f'{zlib.crc32(f"{v}|{t}|{f}".encode()):08x}'
if __name__=='__main__':
    st=json.load(open(sys.argv[1]));O=sys.argv[2]+'/human';os.makedirs(O,exist_ok=True);torch.set_num_threads(4)
    J=[(t,f) for L in st['lines'] for t,f in (L.get('parts') or [[L['say'],L.get('feel','calm')]])];v=st['voice']
    J=[j for j in J if not os.path.exists(f'{O}/{key(v,*j)}.wav')]
    if not J:sys.exit(print('VOICES OK'))
    m=Qwen3TTSModel.from_pretrained('/tmp/tts/cv',device_map='cpu',dtype=torch.bfloat16);ear=WhisperModel('small.en',device='cpu',compute_type='int8',local_files_only=True);bad=0
    n=lambda s:re.sub('[^a-z ]','',s.lower().replace('-',' ').replace('warm up','warmup').replace('push up','pushup').replace('1,000,000','one million')).split()
    for t,f in J:
        T=[]
        for k in range(4):
            torch.manual_seed(21+k);a,sr=m.generate_custom_voice(text=t,language='English',speaker=v.split(':')[1],instruct=BASE+ACT[f],max_new_tokens=150);a=np.asarray(a[0],float)
            i=np.flatnonzero(abs(a)>.02*abs(a).max());a=a[max(0,i[0]-400):i[-1]+1400];h=n(' '.join(s.text for s in ear.transcribe(resample_poly(a,2,3).astype('float32'))[0]));d=len(a)/sr;wrong=h!=n(t);slow=d>.5+.5*len(n(t));T.append((wrong,slow,d,a))
            print(k,'ok' if not wrong else 'CHECK '+' '.join(h),f'{d:.1f}s',f,t[:50],flush=True)
            if not wrong and not slow:break
        b,_,_,a=min(T,key=lambda q:q[:3]);bad+=b;sf.write(f'{O}/{key(v,t,f)}.wav',a/abs(a).max()*.9,sr)
    print('VOICES','CHECK' if bad else 'OK',bad)
