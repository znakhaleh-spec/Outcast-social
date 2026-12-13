exec(open('../vid/r.py').read().split("def s1(t)")[0])
from PIL import Image
lg=Image.new('RGBA',logo.size,(255,255,255,0)); lg.putalpha(logo); lg.save('logo_w.png')
front.save('front.jpg',quality=92); back.save('back.jpg',quality=92); label.save('label.jpg',quality=90)
print(logo.size,front.size,back.size)
