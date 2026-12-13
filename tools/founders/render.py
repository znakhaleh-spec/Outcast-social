import json,sys,subprocess,os,base64
from playwright.sync_api import sync_playwright
T=json.load(open('timing.json'))
def lines(ep):
    L=T[ep]['lines']
    for i,l in enumerate(L): l['first']=(i==0)
    return L
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1080,'height':1920})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.abspath('reels.html')); pg.evaluate('document.fonts.load("900 40px I")'); pg.evaluate('document.fonts.load("800 40px I")'); pg.evaluate('document.fonts.load("700 40px H")'); pg.evaluate('document.fonts.ready')
    def draw(ep,i,t):
        L=lines(ep)[i]
        pg.evaluate('a=>seek(...a)',[ep,i,t,T[ep]['title'],T[ep]['part'],L])
    if sys.argv[1]=='stills':
        for ep in sys.argv[2:]:
            from PIL import Image; import io
            L=lines(ep); sheet=Image.new('RGB',(5*364-4,((len(L)+4)//5)*644),(255,0,255))
            for i,l in enumerate(L):
                draw(ep,i,l['dur']*.82)
                pg.wait_for_timeout(80)
                im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=85))).resize((360,640)); sheet.paste(im,((i%5)*364,(i//5)*644))
            sheet.save(f'still-{ep}.jpg',quality=85)
    else:
        ep=sys.argv[1]; L=lines(ep); total=round(T[ep]['total']*30)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'{ep}.video.tmp.mp4'],stdin=subprocess.PIPE)
        # preload images
        for i,l in enumerate(L):
            if l['scene'] in('logo','front','back','serious','real','end'): draw(ep,i,l['dur']-.05); pg.wait_for_timeout(150)
        for f in range(total):
            t=f/30
            i=max(k for k,l in enumerate(L) if l['start']<=t+1e-6)
            draw(ep,i,t-L[i]['start'])
            p.stdin.write(pg.screenshot(type='jpeg',quality=92))
        p.stdin.close(); assert p.wait()==0; os.rename(f'{ep}.video.tmp.mp4',f'{ep}.video.mp4'); print('done',ep,total)
    if errs: print('ERRORS',errs[:5])
    b.close()
