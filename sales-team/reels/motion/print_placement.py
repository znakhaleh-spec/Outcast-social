import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd, sparse as sp
from scipy.sparse.linalg import spsolve
S='/tmp/claude-0/s/370041570061/scratchpad'; C=['black','white','pink','sand','blue']
A={k:np.asarray(Image.open(f'{S}/cut/hoodie_{k}_back.png').resize((1200,1141),Image.LANCZOS)).astype(float) for k in C}
def fill(img,m):
    ys,xs=np.where(m); idx=-np.ones(m.shape,int); n=len(ys); idx[ys,xs]=np.arange(n); r=[];c=[];v=[];b=np.zeros((n,3))
    wt={(1,0):1.6,(-1,0):1.6,(0,1):1,(0,-1):1}   # folds run up and down, so vertical neighbours count more
    for (dy,dx),w in wt.items():
        j=idx[ys+dy,xs+dx]; q=j>=0; r+=[np.where(q)[0]]; c+=[j[q]]; v+=[-w*np.ones(q.sum())]; b[~q]+=w*img[ys+dy,xs+dx][~q]
    r+=[np.arange(n)];c+=[np.arange(n)];v+=[np.full(n,5.2)]; M=sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(n,n))
    out=img.copy(); out[ys,xs]=np.stack([spsolve(M,b[:,k]) for k in range(3)],1); return out
w=A['white'][...,:3].mean(2); box=np.zeros(w.shape,bool); box[296:650,384:846]=1
dev=nd.gaussian_filter(np.abs(w-nd.median_filter(w[::4,::4],41).repeat(4,0).repeat(4,1)[:1141,:1200]),1.5)
core=(dev>9)&box; core=nd.binary_closing(core,iterations=14)&box; lab,n=nd.label(core); core=lab==1+np.argmax(nd.sum(core,lab,range(1,n+1))); core=nd.binary_fill_holes(core)
m=nd.binary_dilation(core,iterations=7)
top=np.interp(np.arange(1200),[380,540,558,566,600,612,622,648,656,692,714,727,740,765,790,850],[308,308,318,336,328,320,314,313,326,322,308,292,308,312,316,324]); m&=np.arange(1141)[:,None]>=top[None]; Image.fromarray((m*255).astype('uint8')).save(S+'/big/mask.png')
y,x=np.where(core); print('print box',x.min(),y.min(),x.max(),y.max())
K=1.5; W,H=1800,1712; sc=float(__import__('sys').argv[1]); cy=float(__import__('sys').argv[2]); X0,Y0,X1,Y1=376,288,856,660
for k in C:
    a=A[k]; rgb=a[...,:3]; sm=nd.gaussian_filter(rgb,(3,3,0)); fab=fill(np.where(m[...,None],0,sm),m); clean=np.where(nd.gaussian_filter(m.astype(float),3)[...,None]>.02,fab,rgb)
    rs=np.random.RandomState(3); clean+=nd.gaussian_filter(rs.randn(*m.shape),.7)[...,None]*1.6*nd.gaussian_filter(m.astype(float),2)[...,None]
    fe=np.clip(nd.distance_transform_edt(m)/7,0,1)[...,None]
    if k=='black': art=np.clip(rgb-fab-16,0,None)*1.09*fe
    else: art=1+(rgb/np.maximum(fab,1)-1)*fe
    # the crossbar of the t is chopped by the print area in the photo: its last bit tapers off instead
    N=0. if k=='black' else 1.; new=art.copy(); yy=np.arange(322,366)
    for x in range(792,850):
        t=np.clip((x-792)/37,0,1); sc_=max(.08,1-t**1.5); yc=340.3+1.7*t; q=(yy-yc)/sc_; g=np.clip((9.5-np.abs(q))/2,0,1)
        for ch in range(3):
            bar=np.interp(yc+q,np.arange(1141),art[:,min(x,825),ch]); old=N+(art[yy,x,ch]-N)*np.clip((826-x)/30,0,1); new[yy,x,ch]=(bar*g+old*(1-g)) if t<1 else N
    art=new
    big=Image.fromarray(np.clip(clean,0,255).astype('uint8')).resize((W,H),Image.LANCZOS); al=Image.fromarray(a[...,3].astype('uint8')).resize((W,H),Image.LANCZOS)
    pc=art[Y0:Y1,X0:X1]; tw=round((X1-X0)*K*sc); th=round((Y1-Y0)*K*sc)
    ch=[np.asarray(Image.fromarray(pc[...,i].astype('float32'),'F').resize((tw,th),Image.BICUBIC)) for i in range(3)]; ap=np.stack(ch,2); ap=ap+.7*(ap-nd.gaussian_filter(ap,(1.6,1.6,0)))
    if k=='black': ap=np.clip(ap,0,205)
    else: ap=np.clip(ap,.1,1.06)
    G=np.asarray(big).astype(float); px=round(902-(612-X0)*K*sc); py=round(cy*K-th/2); R=G[py:py+th,px:px+tw]
    G[py:py+th,px:px+tw]=R+ap if k=='black' else R*ap
    o=Image.fromarray(np.dstack([np.clip(G,0,255),np.asarray(al)]).astype('uint8'),'RGBA'); o.save(f'{S}/big/hoodie_{k}_back.png')
o=Image.new('RGB',(2400,1560),(120,120,135))
for i,k in enumerate(C): t=Image.open(f'{S}/big/hoodie_{k}_back.png').resize((780,742),Image.LANCZOS); o.paste(t,(10+800*(i%3),20+770*(i//3)),t)
t=Image.open(S+'/motion/img/tee_em_black_back.png').resize((760,732)); o.paste(t,(1620,790),t); o.save(S+'/big/sheet.png')
