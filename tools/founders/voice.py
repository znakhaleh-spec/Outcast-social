import json, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.int8.onnx','tts/voices-v1.0.bin')
# (scene, speaker, caption, spoken-if-different)
EPS={
'ep1':('THE DREAM',[('roof','A','We had no idea how to start a business.'),('roofclose','B',"But we couldn't stop talking about it."),
 ('hype','A',"I'm the one who says: let's do it."),('wait','B',"And I'm the one who says: wait… how?"),
 ('notes','A','So we filled pages with ideas.'),('notesx','B','Some good. Some… really not.'),
 ('desk','A',"At some point, talking wasn't enough."),('bump','B',"So we said: okay. Let's actually try."),
 ('door','A','We thought the first idea would work.'),('black1','B',"It didn't.")]),
'ep2':('THE FAILURES',[('stamp','A',"Idea number one didn't make it."),('idea2','B','So we tried another one.'),
 ('pile','A','And another.'),('rain','B','Things kept going wrong.'),('week','A','Excited on Monday. Stuck by Friday.'),
 ('floor','B',"The hardest part? Not knowing if we were any good at this."),('lamp','A','But we learned something.'),
 ('lesson','B',"Being excited isn't the same as having a plan."),('quiet','A','It got quiet for a while.'),('black2','B','Then one word came up.')]),
'ep3':('THE IDEA',[('word','A','Outcast.'),('dawn','B','It was the first idea that felt like us.'),
 ('crowd','A',"A brand for people who don't need to fit in."),('logo','B','We gave it a name, and a logo.'),
 ('front','A','A small mark up front.'),('back','B','Two words on the back: stay different.'),
 ('lineup','A','Then tees, a hoodie, a cap, shorts.'),('serious','B','This one, we took seriously.'),
 ('knew','A',"We'd already learned what excitement alone gets you."),('plan','B','So this time, we made a plan.')]),
'ep4':('THE PLAN',[('write','A','This time, we wrote it down first.'),('s1','B','One: choose which designs actually make it.'),
 ('s2','A','Two: build the products around them.'),('s3','B','Three: know how every order gets prepared.'),
 ('s4','A','Four: sort out shipping before the orders come in.'),('real','B','And this is what came out of it.'),
 ('range','A','Tees. A hoodie. A cap. Shorts. Even a custom one.'),('ours','B',"It's small. It's new. And it's ours."),
 ('end','A',"We're Outcast. Come have a look.")])}
voice={'A':('am_michael',1.02),'B':('am_puck',1.0)}
out={}
import numpy as np
for ep,(title,lines) in EPS.items():
    T=[]; t=0
    for i,(sc,sp,cap) in enumerate(lines):
        v,spd=voice[sp]
        a,sr=k.create(cap.replace('…','...'),voice=v,speed=spd,lang='en-us')
        nz=np.nonzero(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+1800]
        sf.write(f'tts/{ep}-{i}.wav',a,sr); n=len(a)/sr
        lead=0.12
        dur=round(max(n+lead+0.42,2.3)*30)/30
        if sc in('black1','black2','plan'): dur=round((n+2.0)*30)/30
        if sc=='end': dur=round((n+2.8)*30)/30
        T.append(dict(scene=sc,speaker=sp,cap=cap,start=t,dur=dur,vstart=t+lead,vlen=n)); t+=dur
    out[ep]=dict(title=title,part=int(ep[2]),lines=T,total=t); print(ep,round(t,1))
json.dump(out,open('timing.json','w'))
