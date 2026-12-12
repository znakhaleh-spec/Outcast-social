src=open('r.py').read().split("if sys.argv[1]=='stills':")[0]
import sys
exec(src)
lw=260; lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
out=[]
for name,t in [('pin-front',0.0),('pin-back',8.8)]:
    im=frame(t).crop((0,150,1080,1770))
    im.paste(Image.new('RGB',lg.size,(17,17,17)),((1080-lw)//2,1430),lg)
    im.save(name+'.jpg',quality=93); out.append(im)
s=Image.new('RGB',(1100,810),(120,120,120))
for i,im in enumerate(out): s.paste(im.resize((540,810)),(i*560,0))
s.save('pins-sheet.jpg')
