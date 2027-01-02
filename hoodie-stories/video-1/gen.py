import sys,re,json,numpy as np,torch,soundfile as sf,warnings;warnings.filterwarnings('ignore')
from scipy.signal import resample_poly
from qwen_tts import Qwen3TTSModel;from faster_whisper import WhisperModel
from lines import L
torch.set_num_threads(3);S={'guy':'Aiden','hoodie':'Ryan','shirt':'Eric'}
m=Qwen3TTSModel.from_pretrained('/tmp/tts/cv',device_map='cpu',dtype=torch.bfloat16);ear=WhisperModel('small.en',device='cpu',compute_type='int8')
n=lambda s:re.sub("[^a-z ]",'',s.lower().replace('gray','grey')).split();R={}
for i,(w,t,a,p) in enumerate(L):
    for k in range(3):
        torch.manual_seed(11+k);x,sr=m.generate_custom_voice(text=t,language='English',speaker=S[w],instruct=a+' Natural conversational pace, no long pauses.',max_new_tokens=140);x=np.asarray(x[0],float)
        W=[q for s in ear.transcribe(resample_poly(x,2,3).astype('float32'),word_timestamps=True)[0] for q in s.words];h=n(' '.join(q.word for q in W));ok=h==n(t);want=sum(e-b for _,b,e in p)
        f=f'g{i:02d}_{k}.wav';sf.write(f,x,sr);R.setdefault(i,[]).append(dict(f=f,ok=ok,len=len(x)/sr,want=want,w=[(q.word.strip(),q.start,q.end) for q in W]));print(i,k,w,ok,round(len(x)/sr,1),'slot',round(want,1),' '.join(h),flush=True)
        if ok and k>=1:break
json.dump(R,open('gen.json','w'));print('DONE')
