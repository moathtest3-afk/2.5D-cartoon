"""draws the pixel people at real pixel size: flat shapes, 3-tone shading, dark outline"""
import numpy as np, json
from PIL import Image, ImageDraw, ImageFont
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
class S:
    def __init__(s,w,h): s.w,s.h=w,h; s.im=Image.new('RGBA',(w,h)); s.d=ImageDraw.Draw(s.im)
    def r(s,x,y,w,h,c): s.d.rectangle((x,y,x+w-1,y+h-1),fill=hx(c)); return s
    def p(s,pts,c):
        for x,y in pts: s.im.putpixel((x,y),hx(c))
        return s
    def map(s,x,y,rows,pal):
        for j,row in enumerate(rows):
            for i,ch in enumerate(row):
                if ch in pal and 0<=x+i<s.w and 0<=y+j<s.h: s.im.putpixel((x+i,y+j),hx(pal[ch]))
        return s
    def outline(s,c='#1a1020'):
        a=np.array(s.im); m=a[...,3]>0; o=np.zeros_like(m); o[1:]|=m[:-1]; o[:-1]|=m[1:]; o[:,1:]|=m[:,:-1]; o[:,:-1]|=m[:,1:]; a[o&~m]=hx(c); s.im=Image.fromarray(a); s.d=ImageDraw.Draw(s.im); return s
    def save(s,n): s.im.save(n+'.png'); return s
SK={'s':'#e8a870','S':'#c67f4c','l':'#f7c795','k':'#1a1020','w':'#ffffff','e':'#2a1a30','m':'#9c3b34','c':'#ef8a72'}
def hero():
    a=S(34,48)
    # head
    a.map(8,6,[
"....hhhhhhhhhh....",
"..hhhHHhhhhHhhhh..",
".hhHhhhhHhhhhhhhh.",
".hhhhhHhhhhhhHhhh.",
"hhhhhhhhhhhhhhhhhh",
"hhhhhhhhhhhhhhhhhh",
"hhhlllhhlllllhhlhh",
"hhllllllllllllllhh",
"hsllkkllllllkkllsh",
"ssllllllllllllllss",
"sslwwkllllllkwwlss",
"Sslwekllllllkewlss",
".slwekllllllkewls.",
".slllllllsslllls..",
".sccllllllllllccS.",
"..sslllmmmmllss...",
"...ssllllllllSS...",
".....SSssssSS....."],{**SK,'h':'#2b1a26','H':'#5a3a4a'})
    # body: red-striped football shirt
    a.map(7,24,[
"......ssss..........",
"...ggggggggggggg....",
"..ggGgggggggggGgg...",
".gggGggwwwwgggGggg..",
".ggg.ggwggwggg.ggg..",
".sss.ggwggwggg.sss..",
".sSs.ggwwwwggg.sSs..",
".sss.ggggggggg.sss..",
".ss..GGGGGGGGG..ss..",
".....bbbbbbbbb......",
".....bbbbbbbbb......",
".....bbbBbbbbb......",
".....bbb.bbbbB......",
".....sss...sss......",
".....sSs...sSs......",
".....www...www......",
"....rrrr...rrrr.....",
"....RRRR...RRRR....."],{**SK,'g':'#1fa65a','G':'#13763f','b':'#27406e','B':'#1a2c50','r':'#e2502f','R':'#ffffff','w':'#ffffff'})
    return a.outline().save('hero')
def samoon_man():
    a=S(40,56)
    a.map(10,4,[
"......wwwwwwww......",
"....wwwwwwwwwwww....",
"...wwwwWwwwwWwwww...",
"...wwwWwwwwwwWwww...",
"...wwwwwwwwwwwwww...",
"....WWWWWWWWWWWW....",
"....hllllllllllh....",
"...hslkkkllkkklsh...",
"...sslllllllllls....",
"...sslwkllllkwlss...",
"...Sslwkllllkwlss...",
"....sllllsslllls....",
"....sckkkkkkkkcs....",
"....skkkkkkkkkks....",
"....SlkmmmmmmklS....",
".....SllllllllS.....",
"......SSssssSS......"],{**SK,'w':'#fffaf0','W':'#d9cdb8','h':'#3a2620'})
    a.map(5,21,[
"..........ssssssss............",
".....wwwwwwwwwwwwwwwwww.......",
"...wwwwwwwwwwwwwwwwwwwwww.....",
"..wwwWwwaaaaaaaaaaaawwWwww....",
"..wwwWwaaaaaaaaaaaaaawWwww....",
"..www.waaaaaaaaaaaaaaw.www....",
"..sss.waaaaaAAAAaaaaaw.sss....",
"..sSs.waaaaaaaaaaaaaaw.sSs....",
"..sss.waaaaaaaaaaaaaaw.sss....",
"..sss.waaaaaaaaaaaaaaw.sss....",
"...ss..aaaaaaaaaaaaaa..ss.....",
".......aaaaaaaaaaaaaa.........",
".......aaaaaaaaaaaaaa.........",
".......AAAAAAAAAAAAAA.........",
".......pppppp.ppppppp.........",
".......pppppp.ppppppp.........",
".......ppppPp.ppppPpp.........",
".......pppppp.ppppppp.........",
".......kkkkkk.kkkkkkk........."],{**SK,'w':'#f2ede2','W':'#c9c0b0','a':'#d8453a','A':'#a52a28','p':'#4a4f63','P':'#343849'})
    return a.outline().save('baker')
def saaluwa():
    """big shaggy folk monster, own shape"""
    W,H=96,104; a=S(W,H); y,x=np.mgrid[0:H,0:W]; cx=48; r=np.random.default_rng(4)
    ed=2.2*np.sin(np.arctan2(y-58,x-cx)*17)+1.4*np.sin(np.arctan2(y-58,x-cx)*29+1)
    body=((x-cx)/37)**2+((y-64)/36)**2<(1+ed*.02)**2; head=((x-cx)/29)**2+((y-34)/25)**2<(1+ed*.025)**2; m=body|head
    arm=(((x-13)/9)**2+((y-66)/27)**2<1)|(((x-83)/9)**2+((y-66)/27)**2<1); m|=arm
    im=np.zeros((H,W,4),np.uint8); sh=(x-cx)*.012+(y-50)*.016+.18*np.sin(x*.9+3*np.sin(y*.5))*(np.sin(y*.55+x*.3)>.1)
    T=['#7d6bd6','#5a49b0','#40328a','#2b2064']; t=np.digitize(sh,[-.42,-.02,.42]); 
    for i,c in enumerate(T): im[m&(t==i)]=hx(c)
    a.im=Image.fromarray(im); a.d=ImageDraw.Draw(a.im)
    for s in(-1,1):   # horns, ears, eyes
        for k in range(17): w=max(1,6-k//3); xx=cx+s*(20+int(k*.75)-(0 if k<10 else (k-10)))-w//2; a.r(xx,17-k,w,1,'#f2dfae' if k%4 else '#c9a765')
        a.r(cx+s*29-4,26,9,6,'#5a49b0').r(cx+s*30-2,27,5,3,'#e58fb0')
        ex=cx+s*11; a.d.ellipse((ex-8,24,ex+8,40),fill=hx('#1a1020')); a.d.ellipse((ex-7,25,ex+7,39),fill=hx('#fff2a0')); a.d.ellipse((ex-6,26,ex+6,38),fill=hx('#ffd23a')); a.r(ex-1-s*2,27,3,10,'#1a1020').r(ex-4,28,2,3,'#ffffff')
    a.d.polygon([(28,22),(45,28),(44,24),(28,17)],fill=hx('#2b2064')); a.d.polygon([(68,22),(51,28),(52,24),(68,17)],fill=hx('#2b2064'))
    a.d.ellipse((44,38,52,43),fill=hx('#2b2064')); a.d.ellipse((26,42,70,62),fill=hx('#1a1020')); a.d.ellipse((28,44,68,60),fill=hx('#7a1f3a')); a.d.ellipse((38,52,58,61),fill=hx('#ef6a7c'))
    for i in range(7): xx=31+i*6; a.d.polygon([(xx-2,44+abs(i-3)*0),(xx+3,44),(xx,51-(i%2)*2)],fill=hx('#fffbe6'))
    for i in range(6): xx=34+i*6; a.d.polygon([(xx-2,60),(xx+3,60),(xx,54+(i%2))],fill=hx('#fffbe6'))
    for s in(-1,1):
        for k in range(4): a.d.polygon([(cx+s*35-5+k*3-1,88),(cx+s*35-5+k*3+2,88),(cx+s*35-5+k*3,95)],fill=hx('#f2dfae'))
        for k in range(3): a.d.polygon([(cx+s*14-6+k*5-1,97),(cx+s*14-6+k*5+3,97),(cx+s*14-6+k*5+1,102)],fill=hx('#f2dfae'))
    b=np.array(a.im); bel=((x-cx)/20)**2+((y-76)/17)**2<1; q=bel&(b[...,3]>0); b[q&((x+y*2)%7>1)]=hx('#a892ee'); b[q&((x+y*2)%7<=1)]=hx('#8f78de'); a.im=Image.fromarray(b); a.d=ImageDraw.Draw(a.im)
    return a.outline().save('saaluwa')
def cat():
    a=S(26,20); a.map(2,1,["..................oo..","oo....oo...........oo.","ooo..ooo............oo","oooooooo............oo","ookooKoo...........ooo","ookooKoooooooooooooo..",".oowwoooooDoooDoooo...",".oowwwooooDoooDooo....","..ooooooooooooooooo...","..owoooooooooooooo....","..owo.oo....ooo.oo....","..oo..oo.....oo..oo...","..ww..ww.....ww..ww..."],{'o':'#f0913a','D':'#b85f1e','w':'#fff2dc','k':'#1a1020','K':'#1a1020'}); return a.outline().save('cat')
def people():
    for n,(b,d,h) in enumerate((('#e9e2d2','#b9ae98','#c9252f'),('#6a7fb0','#48598a','#2b1a26'),('#2a2436','#181322','#2a2436'))):
        a=S(26,46); a.map(6,4,["...hhhhhhhh...","..hhhhhhhhhh..",".hhhhhhhhhhhh.",".hhllllllllhh.",".hllllllllllh.",".hlklllllklls.","..lklllllkls..","..llllssllls..","..slkkkkkkss..","...sslllsss...","....SSSSS....."],{**SK,'h':h}); a.map(2,15,["....bbbbbbbbbbbbb.....","..bbbbbbbbbbbbbbbbb...",".bbbBbbbbbbbbbbbBbbb..",".bbbBbbbbbbbbbbbBbbb.."]+[".bbbBbbbbbbbbbbbBbbb.."]*3+[".sss.bbbbbbbbbbb.sss.."]*2+[".....bbbbbbbbbbb......"]*8+["....bbbbbBbbbbbbb....."]*4+["....BBBBBBBBBBBBB.....",".....kkkk...kkkk......"],{**SK,'b':b,'B':d}); a.outline().save(f'man{n}')
def portrait():
    im=Image.open('hero.png').crop((7,4,29,30)); im.save('face.png')
hero(); samoon_man(); saaluwa(); cat(); people(); portrait()
ims=[Image.open(f+'.png') for f in('hero','baker','saaluwa','cat','man0','man1','man2')]; o=Image.new('RGBA',(330,110),(90,110,120,255)); x=4
for i in ims: o.paste(i,(x,106-i.height),i); x+=i.width+4
o.resize((1320,440),0).save('../out/spr.png')
