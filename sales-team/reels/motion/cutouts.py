import numpy as np, sys
from PIL import Image
from scipy import ndimage as nd, optimize as op
S='/tmp/claude-0/s/370041570061/scratchpad'; D='/tmp/claude-0/-home-user-Outcast-social/19b8e046-6b6f-5ce9-afb3-2033c965cc3e/images/'
F=dict(pink_back='13.webp',pink_front='14.png',blue_back='15.webp',blue_front='16.png',white_back='17.png',black_front='18.png',black_back='19.png',sand_front='20.png',sand_back='21.webp',white_front='22.png')
A={k:np.asarray(Image.open(D+v).convert('RGB')).astype(float) for k,v in F.items()}
def big(m): lab,n=nd.label(m); s=nd.sum(m,lab,range(1,n+1)); return nd.binary_fill_holes(lab==1+int(np.argmax(s)))
def bb(m): y,x=np.where(m); return x.min(),y.min(),x.max(),y.max()
M={}
for k,a in A.items():
    c=k.split('_')[0]
    if c=='white': continue
    if c=='black': m=big(a.mean(2)<120)
    else:
        ch=a.max(2)-a.min(2); m=big((ch>{'pink':12,'blue':12,'sand':11}[c])); m=nd.binary_opening(m,iterations=2); m=big(m)
    M[k]=m; b=bb(m); print(k,a.shape,b,round((b[2]-b[0])/(b[3]-b[1]),4),m.sum())
for side in('back','front'):   # white on white: borrow the outline of the same blank in sand, fitted to the photo's edges
    a=A['white_'+side]; g=nd.gaussian_filter(a.mean(2),1); e=np.hypot(nd.sobel(g,0),nd.sobel(g,1)); e=np.clip(e,0,25); e=nd.gaussian_filter(e,1.5)
    m=M['black_'+side]; b=bb(m); w=b[2]-b[0]; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    ed=m&~nd.binary_erosion(m); ys,xs=np.where(ed); xs=xs[::3]-cx; ys=ys[::3]-cy
    f=lambda p:-nd.map_coordinates(e,[p[1]+ys*p[2],p[0]+xs*p[3]],order=1).mean()
    H,W=e.shape; best=min(((f((x,y,s,s)),x,y,s) for x in np.arange(W/2-40,W/2+41,5) for y in np.arange(H/2-45,H/2+46,5) for s in np.arange(.94,1.07,.01)))
    r=op.minimize(f,[best[1],best[2],best[3],best[3]],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-5)); x,y,sy,sx=r.x; print('white',side,best,r.x,r.fun)
    Y,X=np.mgrid[0:H,0:W]; M['white_'+side]=nd.map_coordinates(m.astype(float),[(Y-y)/sy+cy,(X-x)/sx+cx],order=1)>.5
for k in list(M):
    if k.split('_')[0] in('white','black'): continue
    m=M['black_'+k.split('_')[1]]; b=bb(m); q=bb(nd.binary_opening(M[k],iterations=4)); H,W=M[k].shape; Y,X=np.mgrid[0:H,0:W]
    sx=(q[2]-q[0])/(b[2]-b[0]); sy=(q[3]-q[1])/(b[3]-b[1]); z=nd.map_coordinates(m.astype(float),[(Y-(q[1]+q[3])/2)/sy+(b[1]+b[3])/2,(X-(q[0]+q[2])/2)/sx+(b[0]+b[2])/2],order=1)>.5
    print(k,'outline differs on',round((z^M[k]).sum()/M[k].sum()*100,2),'%'); M[k]=z
rows=[]
for k,a in A.items():
    m=nd.gaussian_filter(M[k].astype(float),2)>.5; e=2 if 'black' not in k else 1
    core=nd.binary_erosion(m,iterations=3); al=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=e).astype(float),.8),0,1)
    idx=nd.distance_transform_edt(~core,return_distances=False,return_indices=True); rgb=a[idx[0],idx[1]]
    im=Image.fromarray(np.dstack([rgb,al*255]).round().clip(0,255).astype('uint8'),'RGBA'); y,x=np.where(al>.5); im=im.crop((x.min(),y.min(),x.max()+1,y.max()+1)); im=im.resize((1200,round(1200*im.height/im.width)),Image.LANCZOS); im.save(f'{S}/cut/hoodie_{k}.png'); print(k,im.size); rows.append(im)
o=Image.new('RGBA',(5*400,2*400),(70,90,160,255))
for i,im in enumerate(rows): t=im.resize((380,round(380*im.height/im.width))); o.alpha_composite(t,(10+400*(i%5),10+400*(i//5)))
o.convert('RGB').save(S+'/cut/sheet.png')
