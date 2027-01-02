from PIL import Image,ImageDraw,ImageFont; import os
S='/tmp/claude-0/s/370041570061/scratchpad'; O='/home/user/Outcast-social/sales-team/reels/styles'; os.makedirs(O,exist_ok=True)
F=lambda z,w='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',z)
P=[('Bold and loud',[('x_cap','Big bold poster'),('x_tee','Glitch'),('type','Words only'),('x_shorts','Giant repeat words'),('tunnel','Hypnotic tunnel'),('shatter','Shatter')]),
('Art and comics',[('comic','Comic book'),('anime','Anime impact'),('collage','Cut-out collage'),('graffiti','Graffiti wall'),('stickers','Sticker bomb'),('sketch','Sketch to real')]),
('Retro',[('vhs','VHS tape'),('windows','Old computer'),('pixel','Pixel game'),('game','Pick your player'),('chrome','Y2K bubbles'),('news','Newspaper')]),
('Moody and premium',[('luxury','Quiet luxury'),('cinema','Movie spotlight'),('neon','Neon sign'),('city','Rainy city night'),('space','Outer space'),('museum','Museum')]),
('Phone and internet',[('chat','Text messages'),('notify','Lock screen'),('search','Search bar'),('x_night','Phone settings'),('poll','This or that'),('split','Them vs you')]),
('Funny and story',[('wanted','Wanted poster'),('card','Trading card'),('flip','Airport board'),('x_pink','Crossed-out words'),('x_nofit','Puzzle grid'),('x_week','Calendar flip')]),
('Worlds and show-off',[('x_desert','Desert world'),('water','Underwater'),('firework','New Year fireworks'),('magazine','Magazine cover'),('blueprint','Blueprint'),('spin','Spinning display')])]
n=0; w,h,g=580,1031,30
for k,(t,L) in enumerate(P):
    im=Image.new('RGB',(3*w+4*g,150+2*(h+100)+20),'#f3f1ec'); d=ImageDraw.Draw(im); d.text((g,32),t,font=F(84),fill='#0e0e0e')
    for i,(f,name) in enumerate(L):
        n+=1; x=g+(i%3)*(w+g); y=150+(i//3)*(h+100); a=Image.open(f'{S}/menu/{f}.png').convert('RGB').resize((w,h),Image.LANCZOS); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),28,fill=255); im.paste(a,(x,y),m)
        s=str(n); q=F(46); tw=d.textlength(s,font=q); bw=max(70,tw+34); d.rounded_rectangle((x,y+h+16,x+bw,y+h+76),16,fill='#e5232e'); d.text((x+bw/2,y+h+46),s,font=q,fill='#fff',anchor='mm'); d.text((x+bw+16,y+h+46),name,font=F(44,'ExtraBold'),fill='#0e0e0e',anchor='lm'); assert bw+16+d.textlength(name,font=F(44,'ExtraBold'))<=w,name
    im.save(f'{O}/styles-{k+1}.jpg',quality=90)
Mv=[('drop','Drop and bounce'),('flip','Spin to the back'),('glitch','Glitch hit'),('punch','Zoom into the print'),('whip','Fast swipe'),('trail','Ghost trail'),('shatter','Break apart'),('sand','Blow away like sand'),('star','Star burst opens next shot'),('stretch','Rubber word'),('typein','Typing words'),('letters','Letters fly in'),('wave','Water wobble'),('build','Pop in one by one')]
for p in range(2):
    im=Image.new('RGB',(1850,150+7*540),'#f3f1ec'); d=ImageDraw.Draw(im); d.text((30,32),'Animation moves',font=F(84),fill='#0e0e0e'); d.text((1820,100),'each row plays left to right',font=F(40,'SemiBold'),fill='#666',anchor='rs')
    for i,(f,name) in enumerate(Mv[p*7:p*7+7]):
        y=150+i*540; im.paste(Image.open(f'{S}/menu/m_{f}.png').convert('RGB'),(30,y)); d.rounded_rectangle((30,y+452,104,y+512),16,fill='#2448d8'); d.text((67,y+482),chr(65+p*7+i),font=F(46),fill='#fff',anchor='mm'); d.text((122,y+482),name,font=F(44,'ExtraBold'),fill='#0e0e0e',anchor='lm')
    im.save(f'{O}/moves-{p+1}.jpg',quality=90)
import glob
fs=sorted(glob.glob(O+'/*.jpg')); T=[Image.open(f) for f in fs]; T=[t.resize((round(900*t.width/t.height),900)) for t in T]
for j,G in enumerate((T[2:6],T[6:],T[:2])): o=Image.new('RGB',(sum(t.width+8 for t in G),900)); x=0; [(o.paste(t,(sum(u.width+8 for u in G[:q]),0))) for q,t in enumerate(G)]; o.save(f'{S}/chk{j}.png')
