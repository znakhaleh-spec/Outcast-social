import sys
sys.argv=['v.py','none']
exec(open('v.py').read().split(chr(10)+"if sys.argv[1]=='stills':")[0])
def dark(lines,logo_=False,sub=None,size=104): return draw(card(9,lines,logo_,False,sub,size),9)
def photo(img,c,lines,sub=None,size=82):
    im=cam(img,*c); text(im,lines,290,1,size)
    if sub: text(im,[sub],1600,1,48,(17,17,17),'InterDisplay-SemiBold.otf')
    return im
S={
'story-d4-1':dark(['New to','OUTCAST?'],True),
'story-d4-2':photo(front,FF,['The Stay','Different Tee'],'The collection is here.'),
'story-d4-3':photo(back,BF,['View this piece'],'Link in bio'),
'story-d7':photo(back,BF,['Hoodie or tee?'],'Reply and tell us.'),
'story-d11-1':dark(['Questions','before you order?'],True,None,92),
'story-d11-2':dark(['From $24.99','Sizes S to 5XL','30-day returns'],False,'Buyer pays return shipping',84),
'story-d11-3':photo(front,FF,['Ask us','about sizing.'],'Send a message.'),
}
sheet=Image.new('RGB',(7*276,480),(130,60,60))
for i,(n,im) in enumerate(S.items()):
    im.save(n+'.jpg',quality=93); sheet.paste(im.resize((270,480)),(i*276,0))
sheet.save('stories.png')
