import sys, os, subprocess, wave, numpy as np
exec(open('r.py').read().split("if sys.argv[1]=='stills':")[0])
BLACK=(17,17,17)
FF=(613,640,1150,1040); FF2=(613,640,1060,1040); CH=(766,478,470,960); CH2=(766,478,410,960)
BF=(636,640,1150,1040); BF2=(636,640,1060,1040); LT=(625,390,640,960); LT2=(625,390,540,960)
LB=(622,631,710,1180); LB2=(622,631,660,1180); CO=(613,330,640,960); CO2=(613,330,560,960)
def shot(img,a,b,dur,lines=(),y=290,size=78): return ('shot',dur,img,a,b,list(lines),y,size)
def card(dur,lines,logo_=False,cta=False,sub=None,size=104): return ('card',dur,list(lines),logo_,cta,sub,size)
def draw(sc,t):
    if sc[0]=='shot':
        _,dur,img,a,b,lines,y,size=sc
        k=ease(t/dur); cx,cy,vw,oy=[lerp(p,q,k) for p,q in zip(a,b)]
        im=cam(img,cx,cy,vw,oy)
        if lines: text(im,lines,y,ease((t+.12)/.3),size)
        return im
    _,dur,lines,lg_,cta,sub,size=sc
    im=Image.new('RGB',(W,H),(12,12,12))
    if lg_:
        lw=640; lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
        im.paste(Image.new('RGB',lg.size,(255,255,255)),((W-lw)//2,480),lg.point(lambda v:int(v*ease((t+.1)/.3))))
    top=900 if lg_ else 960-int((len(lines)-1)*size*1.25/2)-(120 if cta else 0)
    text(im,lines,top,ease((t+.1)/.35),size,(255,255,255),'InterDisplay-Black.otf',1.25)
    end=top+int((len(lines)-1)*size*1.25)
    if sub: text(im,[sub],end+140,ease((t-.3)/.35),46,(190,190,190),'InterDisplay-Medium.otf')
    if cta:
        b=ease((t-.5)/.35)
        if b>0:
            lay=im.copy(); d=ImageDraw.Draw(lay); yy=end+260
            d.rounded_rectangle((170,yy,910,yy+120),60,fill=(255,255,255))
            d.text((540,yy+60),'SHOP THE COLLECTION',font=font('InterDisplay-ExtraBold.otf',46),fill=(12,12,12),anchor='mm')
            im=Image.blend(im,lay,b)
            text(im,['Link in bio'],yy+190,b,44,(255,255,255),'InterDisplay-SemiBold.otf')
    return im
V={
'day05-look-closer':(96,[shot(front,FF,FF2,2.0,['Look closer.'],290,96),shot(front,CH,CH2,2.0,['The chest mark.'],1360),
  shot(back,BF,BF2,2.0,['Now turn it round.']),shot(back,LT,LT2,2.2,['"Stay different."'],1360),
  shot(label,LB,LB2,1.8,['Down to the label.'],250,66),card(3.0,['NEVER FIT IN.'],True,True,'The Stay Different Tee')]),
'day08-everyday-piece':(108,[shot(front,FF2,FF,2.2,['Your next','everyday piece?']),shot(back,BF2,BF,1.3),
  shot(front,CO,CO2,1.3),shot(back,LT2,LT,1.3),shot(front,CH2,CH,1.3),
  card(3.6,['OUTCAST','Stay Different Tee'],False,True,None,88)]),
'day10-never-fit-in':(72,[card(2.4,["OUTCAST isn't","about fitting in."],size=92),card(2.4,['It is for people','who never','needed to.'],size=92),
  shot(back,LT,BF,3.0,['Built different.'],290,88),shot(front,CH,FF,3.0,['Worn different.'],290,88),
  card(3.4,['NEVER FIT IN.'],True,True)]),
'day12-one-design':(90,[shot(front,FF,FF2,2.4,['One design.'],290,96),shot(back,BF,BF2,2.4,['Front quiet.','Back loud.']),
  card(3.4,['White','Black','Natural','Light Blue','Light Pink'],size=86),
  shot(label,LB2,LB,1.8,['Which colour','is yours?'],230,66),card(3.0,['NEVER FIT IN.'],True,True,'The Stay Different Tee')]),
'day14-scrolling-back':(84,[shot(back,LT2,LT,2.0,['The piece you kept','scrolling back to.'],1360),shot(back,LT,BF,2.0),
  shot(front,FF,FF2,2.2,['Still on your mind?']),shot(front,CH,CH2,1.6),card(3.4,['NEVER FIT IN.'],True,True,'The Stay Different Tee')]),
}
def frame_of(sc,t):
    for s in sc:
        if t<s[1]: return draw(s,t)
        t-=s[1]
    return draw(sc[-1],sc[-1][1])
def render(name):
    bpm,sc=V[name]; D=sum(s[1] for s in sc); R=44100; n=int(D*R); t=np.arange(n)/R; a=np.zeros(n); rng=np.random.default_rng(bpm)
    beat=60/bpm
    for k in range(int(D/beat)):
        i=int(k*beat*R); u=t[:min(int(.35*R),n-i)]
        a[i:i+len(u)]+=.5*np.sin(2*np.pi*(48*u+40*(1-np.exp(-u*30))/30))*np.exp(-u*11)
    root={96:110,108:130.81,72:98,90:116.54,84:103.83}[bpm]
    for m,v in [(1,.07),(1.498,.05),(2,.03),(2.378,.022)]: a+=v*np.sin(2*np.pi*root*m*t)*(.8+.2*np.sin(2*np.pi*.2*t))
    c=0
    for s in sc[:-1]:
        c+=s[1]; L=int(.3*R); i=int((c-.18)*R); nz=np.convolve(rng.standard_normal(L),np.ones(12)/12,'same')
        a[i:i+L]+=.3*nz*np.sin(np.pi*np.arange(L)/L)**2
    a*=np.minimum(1,t/.15)*np.minimum(1,(D-t)/1.2); a*=.6/np.abs(a).max()
    w=wave.open(name+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',name+'.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(round(D*30)): p.stdin.write(frame_of(sc,i/30).tobytes())
    p.stdin.close(); assert p.wait()==0
    os.rename(name+'.tmp.mp4',name+'.mp4'); print(name,D)
if sys.argv[1]=='stills':
    for name,(bpm,sc) in V.items():
        sheet=Image.new('RGB',(len(sc)*286-6,480),(120,60,60))
        for i,s in enumerate(sc): sheet.paste(draw(s,min(1.2,s[1])).resize((270,480)),(i*286,0))
        sheet.save('s-'+name+'.png')
    rows=[Image.open('s-'+n+'.png') for n in V]
    big=Image.new('RGB',(max(r.width for r in rows),5*496),(120,60,60))
    for i,r in enumerate(rows): big.paste(r,(0,i*496))
    big.save('all-stills.jpg')
else: render(sys.argv[1])
