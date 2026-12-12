import sys, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont
A='../source/'
W,H,FPS=1080,1920,30
front=Image.open(A+'stay-different-front.png').convert('RGB').crop((0,0,1240,1250))
back=Image.open(A+'stay-different-back.png').convert('RGB')
label=Image.open(A+'stay-different-label.png').convert('RGB').crop((0,0,1238,1262))
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+n,s)
# brand script logo lifted from the neck label
g=np.asarray(label.crop((495,498,778,603)).convert('L'),float)
logo=Image.fromarray(np.clip((235-g)*1.5,0,255).astype('uint8'))
logo=logo.crop(logo.getbbox())
ease=lambda t:(lambda t:t*t*(3-2*t))(min(max(t,0),1))
lerp=lambda a,b,t:a+(b-a)*t
def cam(img,cx,cy,vw,oy=960):
    s=vw/W
    return img.transform((W,H),Image.AFFINE,(s,0,cx-W/2*s,0,s,cy-oy*s),resample=Image.BICUBIC,fillcolor=(255,255,255))
def text(im,lines,y,alpha,size=78,fill=(17,17,17),f='InterDisplay-ExtraBold.otf',gap=1.18):
    if alpha<=0: return im
    lay=Image.new('L',(W,H),0); d=ImageDraw.Draw(lay); fn=font(f,size)
    dy=int((1-alpha)*24)
    for i,l in enumerate(lines): d.text((W/2,y+i*size*gap+dy),l,font=fn,fill=int(255*alpha),anchor='mm')
    im.paste(Image.new('RGB',(W,H),fill),(0,0),lay); return im
def s1(t):  # 0-5.5: full front, then push to chest mark
    if t<2.8:
        im=cam(front,613,640,lerp(1190,1090,ease(t/2.8)),1040)
        return text(im,['Not every piece','needs to shout.'],290,1 if t>0 else 1)
    k=ease((t-2.8)/1.6); vw=lerp(1090,430,k)-max(0,t-4.4)*18
    im=cam(front,lerp(613,766,k),lerp(640,478,k),vw,lerp(1040,1000,k))
    return text(im,['Small mark up front.'],1340,ease((t-3.7)/.4))
def s2(t):  # 4s: back print, pull out
    k=ease((t-.9)/1.6)
    im=cam(back,lerp(628,636,k),lerp(395,640,k),lerp(640,1150,k)-t*6,lerp(960,1040,k))
    return text(im,['The statement','is on the back.'],290,ease((t-2.0)/.4))
def s3(t):
    im=cam(label,622,631,710-t*22,1180)
    return text(im,['OUTCAST','down to the label.'],250,ease((t-.2)/.4),66)
def s4(t):
    im=Image.new('RGB',(W,H),(12,12,12))
    lw=720; lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
    a=ease(t/.45)
    im.paste(Image.new('RGB',lg.size,(255,255,255)),((W-lw)//2,520),lg.point(lambda v:int(v*a)))
    text(im,['NEVER FIT IN.'],930,ease((t-.3)/.4),112,(255,255,255),'InterDisplay-Black.otf')
    text(im,['The Stay Different Tee'],1070,ease((t-.6)/.4),48,(190,190,190),'InterDisplay-Medium.otf')
    b=ease((t-1.0)/.4)
    if b>0:
        lay=im.copy(); d=ImageDraw.Draw(lay); d.rounded_rectangle((170,1210,910,1330),60,fill=(255,255,255))
        d.text((540,1270),'SHOP THE COLLECTION',font=font('InterDisplay-ExtraBold.otf',46),fill=(12,12,12),anchor='mm')
        im=Image.blend(im,lay,b)
    text(im,['Link in bio'],1400,b,44,(255,255,255),'InterDisplay-SemiBold.otf')
    return im
scenes=[(s1,0,5.5),(s2,5.5,9.5),(s3,9.5,11.5),(s4,11.5,15)]
XF=.25
def frame(t):
    for i,(fn,a,b) in enumerate(scenes):
        if a<=t<b:
            im=fn(t-a)
            if i and t-a<XF:
                p=scenes[i-1]; im=Image.blend(p[0](t-p[1]),im,(t-a)/XF)
            return im
    return s4(t-11.5)
if sys.argv[1]=='stills':
    ts=[0,2.5,5.2,5.8,8.8,10.8,14.5]
    sheet=Image.new('RGB',(4*540,2*960),(128,128,128))
    for i,t in enumerate(ts): sheet.paste(frame(t).resize((540,960)),((i%4)*540,(i//4)*960))
    sheet.save('stills.jpg'); sys.exit()
# soft original sound bed
R=44100; n=15*R; t=np.arange(n)/R; a=np.zeros(n); rng=np.random.default_rng(3)
for k in range(int(15/(60/84))):
    i=int(k*60/84*R); u=t[:min(int(.35*R),n-i)]
    a[i:i+len(u)]+=.5*np.sin(2*np.pi*(48*u+40*(1-np.exp(-u*30))/30))*np.exp(-u*11)
for fq,v in [(110,.07),(164.81,.05),(220,.03),(261.63,.022)]:
    a+=v*np.sin(2*np.pi*fq*t)*(.8+.2*np.sin(2*np.pi*.2*t))
for c in [2.8,5.5,9.5,11.5]:
    L=int(.5*R); i=int((c-.3)*R); nz=np.convolve(rng.standard_normal(L),np.ones(12)/12,'same')
    a[i:i+L]+=.35*nz*np.sin(np.pi*np.arange(L)/L)**2
a*=np.minimum(1,t/.15)*np.minimum(1,(15-t)/1.2); a*=.6/np.abs(a).max()
w=wave.open('a.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype('<i2').tobytes()); w.close()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','a.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest','out.tmp.mp4'],stdin=subprocess.PIPE)
for i in range(15*FPS): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); assert p.wait()==0
import os; os.rename('out.tmp.mp4','OUTCAST Day 1 Stay Different Tee.mp4')
