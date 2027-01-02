import torch,soundfile as sf,numpy as np;torch.set_num_threads(2)
from demucs.pretrained import get_model;from demucs.apply import apply_model
a,sr=sf.read('o44.wav',dtype='float32');x=torch.tensor(a.T);m=get_model('htdemucs');r=x.mean(0);y=apply_model(m,((x-r.mean())/r.std())[None],device='cpu',split=True,overlap=.25)[0]*r.std()+r.mean()
v=y[m.sources.index('vocals')].numpy().T;sf.write('voc.wav',v,sr);sf.write('bed.wav',a-v,sr);print('sep ok')
