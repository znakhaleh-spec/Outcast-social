# cut-outs -> the pictures the scenes use (halftones, sticker borders, blank tee + its print)
import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
M,O=sys.argv[1],sys.argv[2]
def op(n): return Image.open(f'{M}/{n}.png').convert('RGBA')
def save(im,n,w=None):
    if w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(f'{O}/{n}.png',optimize=True)
def sticker(n,w,b=14,col=(255,255,255)):
    im=op(n); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); p=b+4
    c=Image.new('RGBA',(im.width+2*p,im.height+2*p)); c.paste(im,(p,p)); a=c.split()[3].point(lambda v:255 if v>60 else 0)
    for _ in range(b//2): a=a.filter(ImageFilter.MaxFilter(5))
    a=a.filter(ImageFilter.GaussianBlur(1.2)); r=Image.new('RGBA',c.size,col+(0,)); r.putalpha(a); r.alpha_composite(c); save(r,'st_'+n)
def half(n,w,cell=9):
    im=op(n); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); g=Image.new('RGBA',im.size,(255,255,255,255)); g.alpha_composite(im); L=np.asarray(g.convert('L')).astype(float)/255
    y,x=np.mgrid[0:im.height,0:im.width]; u=(x+y)*.7071/cell*np.pi; v=(x-y)*.7071/cell*np.pi; s=(np.cos(u)*np.cos(v)+1)/2
    lo,hi=np.percentile(L[np.asarray(im)[...,3]>200],[2,96]); q=np.clip((L-lo)/(hi-lo+1e-6),0,1)*.86+.1; on=(s<q)
    o=np.zeros((im.height,im.width,4),np.uint8); o[...,:3]=np.where(on[...,None],[238,235,228],[20,20,20]); o[...,3]=np.asarray(im)[...,3]; save(Image.fromarray(o),'ht_'+n)
for n in 'hoodie_pink_back hoodie_blue_back hoodie_black_back hoodie_sand_back hoodie_white_back'.split(): save(op(n),n,1100)
for n in 'cap_black cap_black_grey cap_black_red cap_blue cap_grey cap_red cap_white'.split(): save(op(n),n,900)
for n in 'hoodie_black_front hoodie_pink_front hoodie_white_front tee_em_black_back stay-different-back stay-different-front shorts_black shorts_cream shorts_grey logo_black logo_white'.split(): save(op(n),n,1000)
for n in 'hoodie_black_front hoodie_pink_front stay-different-front hoodie_blue_front'.split(): sticker(n,620)
for n in 'shorts_black shorts_cream shorts_grey'.split(): sticker(n,460)
for n in 'cap_black cap_white cap_red'.split(): sticker(n,380)
half('hoodie_pink_front',1000)
# the tee without its print, and the print on its own
t=op('tee_em_black_back').resize((1000,round(1698*1000/1762)),Image.LANCZOS); a=np.asarray(t).astype(float); h,w=a.shape[:2]
L=a[...,:3].max(2); m=(L>62)&(a[...,3]>250); ys,xs=np.where(m[int(h*.25):int(h*.75),int(w*.2):int(w*.8)]); y0,y1,x0,x1=ys.min()+int(h*.25)-10,ys.max()+int(h*.25)+10,xs.min()+int(w*.2)-10,xs.max()+int(w*.2)+10
b=a.copy(); l=a[y0:y1,x0-14:x0-2,:3].mean(1); r=a[y0:y1,x1+2:x1+14,:3].mean(1); k=np.linspace(0,1,x1-x0)[None,:,None]; b[y0:y1,x0:x1,:3]=l[:,None]*(1-k)+r[:,None]*k+np.random.default_rng(1).normal(0,1.2,(y1-y0,x1-x0,1))
save(Image.fromarray(np.clip(b,0,255).astype(np.uint8)),'tee_blank')
d=a[y0:y1,x0:x1].copy(); al=np.clip((d[...,:3].max(2)-34)/60,0,1); d[...,3]=al*255; D=Image.fromarray(d.astype(np.uint8)); save(D,'tee_print'); print('print box',x0/w,y0/h,x1/w,y1/h)
# the tee photo's print is soft: same artwork, sharp, taken from the hoodie back, same place and size
hb=np.asarray(op('hoodie_black_big')).astype(float); H,Wd=hb.shape[:2]; g=hb[int(H*.36):int(H*.80),int(Wd*.22):int(Wd*.78),:3].max(2); al2=np.clip((g-62)/70,0,1); ys,xs=np.where(al2>.5); ax0,ax1,ay0,ay1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
sh=np.zeros((ay1-ay0,ax1-ax0,4)); sh[...,:3]=np.clip(g[ay0:ay1,ax0:ax1,None]*1.04,0,255); sh[...,3]=al2[ay0:ay1,ax0:ax1]*255; S=Image.fromarray(sh.astype(np.uint8)); bw=x1-x0-24
D=S.resize((bw,round(S.height*bw/S.width)),Image.LANCZOS); tb=Image.open(f'{O}/tee_blank.png').convert('RGBA'); cy=(y0+y1)//2; tb.alpha_composite(D,(x0+12,cy-D.height//2)); save(tb,'tee_sharp'); D=S; print('sharp',S.size)
p=30; c=Image.new('RGBA',(D.width+2*p,D.height+2*p)); q=Image.new('L',c.size); q.paste(D.split()[3].point(lambda v:255 if v>90 else 0),(p,p))
for _ in range(7): q=q.filter(ImageFilter.MaxFilter(5))
q=q.filter(ImageFilter.GaussianBlur(1.2)); bl=Image.new('RGBA',c.size,(18,18,18,0)); bl.putalpha(q); bl.alpha_composite(D,(p,p)); save(bl,'st_print')
