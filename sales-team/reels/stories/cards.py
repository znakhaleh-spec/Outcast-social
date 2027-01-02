# Two Instagram story pictures with the new hoodie (1080x1920)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,os
H=os.path.dirname(os.path.abspath(__file__)); I=H+'/../reelfactory/img/'; F='/usr/share/fonts/opentype/inter/InterDisplay-'
def wall(top,bot):
    g=np.linspace(0,1,1920)[:,None,None]; a=np.array(top)*(1-g)+np.array(bot)*g; a=np.repeat(a,1080,1); a+=np.random.RandomState(1).normal(0,2.2,(1920,1080,1)); return Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
def put(m,n,cx,y,w,rot=0):
    a=Image.open(I+n+'.png').convert('RGBA'); a=a.resize((w,round(a.height*w/a.width)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True); L=Image.new('RGBA',m.size); x=round(cx-a.width/2)
    s=Image.new('RGBA',m.size); k=Image.new('RGBA',a.size,(0,0,0,150)); k.putalpha(a.getchannel('A').point(lambda v:v*.5)); s.paste(k,(x+8,y+26)); m.alpha_composite(s.filter(ImageFilter.GaussianBlur(24))); L.paste(a,(x,y)); m.alpha_composite(L)
def t(m,s,y,size,col='#fff',f='Black'): ImageDraw.Draw(m).text((540,y),s,font=ImageFont.truetype(F+f+'.otf',size),fill=col,anchor='mm')
def foot(m,col='#fff',bg=(0,0,0,150)): L=Image.new('RGBA',m.size); ImageDraw.Draw(L).rounded_rectangle((190,1530,890,1620),45,fill=bg); m.alpha_composite(L); t(m,'link in bio  ·  OUTCAST on Etsy',1575,38,col,'Bold')
m=wall((178,196,206),(120,142,156)); t(m,'THE FULL FIT',290,128,'#111'); t(m,'hoodie  ·  shorts  ·  cap',385,46,'#111','Bold')
put(m,'shorts_black',540,1115,400); put(m,'hoodie_sand_front',540,650,600); put(m,'cap_black',540,435,230); foot(m); m.convert('RGB').save(H+'/full-fit.png')
m=wall((232,220,200),(196,176,148)); t(m,'PICK YOUR HOODIE',290,96,'#111'); t(m,'reply with your colour',375,46,'#111','Bold')
for n,x,y,s,l in(('black',290,480,'BLACK',0),('pink',790,480,'PINK',0),('sand',290,1000,'SAND',0),('blue',790,1000,'BLUE',0)): put(m,f'hoodie_{n}_back',x,y,440); ImageDraw.Draw(m).text((x,y+462),s,font=ImageFont.truetype(F+'ExtraBold.otf',40),fill='#111',anchor='mm')
foot(m); m.convert('RGB').save(H+'/pick-hoodie.png')
