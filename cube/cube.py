# طبقة الإخراج: عالم، شخصيات، لقطات مربوطة بسطور السكربت -> ملف .scn للرندر
import json, math, struct, os, sys, random, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); INFO=json.load(open(HERE+'/lib.json')); IDX={k:i for i,k in enumerate(INFO)}
CAIRO='/root/c25d/x/web/fonts/cairo.ttf'; FPS=24; PI=math.pi
def lin(h):
    if not isinstance(h,str): return tuple(h)
    h=h.lstrip('#'); r=[]
    for i in (0,2,4): v=int(h[i:i+2],16)/255; r.append(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    return tuple(r)
lin=functools.lru_cache(None)(lin)
cl=lambda x,a=0,b=1: a if x<a else b if x>b else x
def ez(x): x=cl(x); return x*x*(3-2*x)
def bk(x): x=cl(x); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def out(x): return 1-(1-cl(x))**3
lerp=lambda a,b,k: a+(b-a)*k
def mixv(a,b,k): return tuple(lerp(x,y,k) for x,y in zip(a,b))
def nz(t,s=0): return (math.sin(t*1.3+s)+math.sin(t*2.1+s*2.7)*.6+math.sin(t*3.7+s*1.9)*.3)/1.9
# ---------- مصفوفات ----------
def TRS(p=(0,0,0),ry=0,rx=0,rz=0,s=1):
    a,b,c=math.radians(ry),math.radians(rx),math.radians(rz); ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c),math.sin(c)
    R=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])@np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])@np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]]); S=(s,s,s) if np.isscalar(s) else s
    M=np.eye(4); M[:3,:3]=R*np.array(S); M[:3,3]=p; return M
# ---------- خامات ----------
class Tex:
    L=[]; C={}
    @classmethod
    def add(c,key,fn):
        if key not in c.C: im=fn().convert('RGBA'); c.C[key]=len(c.L); c.L.append(im)
        return c.C[key]
def font(s): f=ImageFont.truetype(CAIRO,int(s)); 
def fnt(s,w=900):
    f=ImageFont.truetype(CAIRO,int(s))
    try: f.set_variation_by_axes([w]) if len(f.get_variation_axes())==1 else f.set_variation_by_axes([0,w])
    except Exception: pass
    return f
def text(lines,w=1024,h=512,bg=None,fg='#1d1a18',pad=.08,border=None,cols=None,strike=None,draw=None,align='c'):
    lines=[lines] if isinstance(lines,str) else list(lines); key=('T',tuple(lines),w,h,bg,fg,pad,border,str(cols),strike,draw.__name__ if draw else 0)
    def mk():
        im=Image.new('RGBA',(w,h),bg or (0,0,0,0)); d=ImageDraw.Draw(im)
        if draw: draw(im,d,w,h)
        if border: d.rectangle((8,8,w-9,h-9),outline=border,width=max(6,w//70))
        lh=h*(1-2*pad)/max(1,len(lines))
        for i,t in enumerate(lines):
            s=lh*.72; dr='ltr' if t[:1]=='@' else 'rtl'
            while True:
                f=fnt(s); b=d.textbbox((0,0),t,font=f,direction=dr)
                if b[2]-b[0]<=w*(1-2*pad) or s<8: break
                s*=.93
            x=(w-(b[2]-b[0]))/2-b[0]; y=h*pad+lh*(i+.5)-(b[1]+b[3])/2; d.text((x,y),t,font=f,fill=(cols[i] if cols and cols[i] else fg),direction=dr)
            if strike==i: d.line((w*.12,h*pad+lh*(i+.75),w*.88,h*pad+lh*(i+.25)),fill='#e01818',width=int(lh*.12))
        return im
    return Tex.add(key,mk)
def face(ex='neutral',mouth=0,blink=0,lx=0,brow='#2a1c18',lash=0,ly=0,age=0):
    key=('F',ex,mouth,blink,lx,brow,lash,ly,age)
    def mk():
        S=3; W,H=256*S,228*S; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda *a:[v*S for v in a]; K=(28,20,24,255)
        eh=36; ew=25; by=44; ey=104; ang=0; by2=0
        if ex in('shock','scared'): eh=44; ew=30; by=30
        if ex=='happy': eh=34
        if ex=='smug': eh=24; by=54
        if ex=='angry': eh=28; by=60; ang=13
        if ex in('sad','worry','cry'): ang=-11; eh=33; by=48
        if ex=='scared': ang=-9
        for s in (-1,1):
            x=128+s*54
            if blink or ex=='sleep' or ex=='joy':
                if ex=='joy': d.arc(q(x-28,ey-18,x+28,ey+30),185,355,fill=K,width=9*S)
                else: d.arc(q(x-26,ey-22,x+26,ey+16),15,165,fill=K,width=8*S)
            else:
                d.ellipse(q(x-ew-5,ey-eh-5,x+ew+5,ey+eh+5),fill=K); d.ellipse(q(x-ew,ey-eh,x+ew,ey+eh),fill=(255,255,255,255)); pr=11 if ex in('shock','scared') else 17; px,py=x+lx*11,ey+4+ly*15
                d.ellipse(q(px-pr,py-pr*1.25,px+pr,py+pr*1.25),fill=K); d.ellipse(q(px-pr*.2,py-pr*.95,px+pr*.7,py-pr*.1),fill=(255,255,255,255)); d.ellipse(q(px-pr*.6,py+pr*.25,px-pr*.15,py+pr*.7),fill=(255,255,255,200))
                if ex=='smug': d.rectangle(q(x-ew-6,ey-eh-6,x+ew+6,ey-eh*.35),fill=(0,0,0,0)); d.line(q(x-ew-6,ey-eh*.35,x+ew+6,ey-eh*.35),fill=K,width=8*S)
                if lash: d.line(q(x+s*ew*.8,ey-eh*.75,x+s*(ew+15),ey-eh*1.05),fill=K,width=6*S); d.line(q(x+s*ew,ey-eh*.45,x+s*(ew+17),ey-eh*.6),fill=K,width=6*S)
            a=-ang*s; d.line(q(x-26,by-a*-1 if False else by+(-a if True else a),x+26,by+a),fill=brow,width=11*S)
            if ex in('happy','joy'): d.ellipse(q(x+s*24-17,ey+42,x+s*24+17,ey+60),fill=(255,120,120,110))
            if ex=='cry': d.rounded_rectangle(q(x-9,ey+34,x+9,ey+88),radius=8*S,fill=(120,205,255,235))
            if age: d.arc(q(x-22,ey+30,x+22,ey+56),20,160,fill=(60,30,30,110),width=4*S)
        mx,my=128,176; R=(150,40,48,255); w=[0,20,28][mouth]; h=[0,13,24][mouth]
        if mouth: d.ellipse(q(mx-w-5,my-h-5+4,mx+w+5,my+h+5+4),fill=K); d.ellipse(q(mx-w,my-h+4,mx+w,my+h+4),fill=R); d.chord(q(mx-w*.75,my+h*.1+4,mx+w*.75,my+h*1.4+4),180,360,fill=(240,110,120,255)) if mouth==2 else None; d.rectangle(q(mx-w*.6,my-h+3,mx+w*.6,my-h+9),fill=(255,255,255,255))
        elif ex in('happy','joy'): d.chord(q(mx-36,my-30,mx+36,my+26),0,180,fill=K); d.chord(q(mx-29,my-22,mx+29,my+18),0,180,fill=R); d.rectangle(q(mx-24,my-2,mx+24,my+5),fill=(255,255,255,255))
        elif ex=='shock': d.ellipse(q(mx-19,my-20,mx+19,my+28),fill=K); d.ellipse(q(mx-13,my-13,mx+13,my+22),fill=R)
        elif ex=='scared': 
            pts=[]; 
            for i in range(9): pts+=[ (mx-36+i*9)*S,(my+(6 if i%2 else -6))*S ]
            d.line(pts,fill=K,width=8*S)
        elif ex in('sad','worry','cry','angry'): d.arc(q(mx-26,my-4,mx+26,my+36),200,340,fill=K,width=8*S)
        elif ex=='smug': d.arc(q(mx-20,my-28,mx+36,my+14),15,130,fill=K,width=8*S)
        elif ex=='sleep': d.ellipse(q(mx-9,my-7,mx+9,my+9),fill=K)
        else: d.arc(q(mx-24,my-30,mx+24,my+12),30,150,fill=K,width=8*S)
        return im.resize((256,228),Image.LANCZOS)
    return Tex.add(key,mk)
def img(key,fn): return Tex.add(('I',key),fn)
# ---------- عالم ----------
WH=(1,1,1); G_={}; GN=[]
def item(mesh,M,A=WH,B=WH,C=WH,tex=-1,e=1): return (IDX[mesh],M,lin(A),lin(B),lin(C),tex,e)
class Grp:
    def __init__(s,n): s.n=n; s.L=[]; G_[n]=len(GN); GN.append(s)
    def put(s,mesh,x=0,y=0,z=0,ry=0,k=1,A=WH,B=WH,C=WH,tex=-1,e=1,rx=0,rz=0): s.L.append(item(mesh,TRS((x,y,z),ry,rx,rz,k),A,B,C,tex,e)); return s
    def box(s,x,y,z,w,h,d,A,m='box',ry=0,rx=0,rz=0,e=1): return s.put(m,x,y,z,ry,(w,h,d),A,e=e,rx=rx,rz=rz)
    def ground(s,t,x0,z0,nx,nz_,y=0):
        for i in range(nx):
            for j in range(nz_): s.put(t,x0+i*8,y,z0+j*8,[0,90,180,270][(i*7+j*3)%4])
        return s
WALL=['#f3e2c0','#e9b98a','#c8d9c0','#f0c9b5','#bcd3e2','#f5edd8','#e6d08c']; ROOF=['#b5452f','#3f6f9a','#8a4a7a','#4f7f5a','#c46a2c','#5a5f78']; TRIM=['#5b3a28','#ffffff','#3a3f55','#7a4a2c']
def hs(R): return dict(A=R.choice(WALL),B=R.choice(ROOF),C=R.choice(TRIM))
# ---------- طاقم ----------
CAST={
 'zoro':dict(skin='#f0bd92',shirt='#17171c',pants='#2f4d86',belt='#17171c',hair='h_zoro',hc='#1d1716',txt='زورو',s=1),
 'father':dict(skin='#e3aa7c',shirt='#6b7f5a',pants='#4a3b32',hair='h_side',hc='#3a2a22',ex=[('x_stache','#3a2a22')],s=1.12),
 'fatherg':dict(skin='#e3aa7c',shirt='#6b7f5a',pants='#4a3b32',hair='h_side',hc='#b9b6b2',ex=[('x_stache','#b9b6b2')],s=1.12,brow='#9a9692'),
 'mother':dict(skin='#f0bd92',shirt='#b5566e',pants='#6a3550',hair='h_hijab',hc='#e8c7a8',skirt=1,lash=1,s=1.06),
 'bibi':dict(skin='#e6b48e',shirt='#3f3a4c',pants='#2c2836',hair='h_hijab',hc='#f1ece6',skirt=1,age=1,brow='#aaa4a0',s=.96),
 'hammoudi':dict(skin='#d99b6a',shirt='#2fa58c',pants='#5b4634',hair='h_short',hc='#231a18',ex=[('x_glass','#2a2a33')],s=.98),
 'zainab':dict(skin='#f3c49c',shirt='#f0a12e',pants='#7a4a8a',hair='h_tail',hc='#4a2a1c',B='#ff5a7a',skirt=1,lash=1,s=.78),
 'mukhtar':dict(skin='#e0a87c',shirt='#3a3358',pants='#2a2540',hair='h_hat',hc='#2a2540',hB='#d8a23a',ex=[('x_stache','#7a7470'),('x_tie','#d8a23a')],brow='#7a7470',s=1.14,wide=1.18),
 'baker':dict(skin='#e8b088',shirt='#f4efe6',pants='#6a6f80',hair='h_chef',hc='#ffffff',ex=[('x_stache','#4a2e20'),('x_apron','#e8584a')],s=1.12,wide=1.5),
 'abuali':dict(skin='#cf9766',shirt='#e9dfc8',pants='#e0d4ba',hair='h_shem',hc='#e9e4dc',ex=[('x_beard','#d9d5cf')],age=1,brow='#c9c4bd',s=1.05),
 'guard':dict(skin='#d79f70',shirt='#24406e',pants='#1b2c4c',hair='h_cap',hc='#24406e',hB='#10192c',s=1.16),
 'teacher':dict(skin='#f0c39c',shirt='#4a7f8f',pants='#33424c',hair='h_long',hc='#6a3a24',skirt=1,lash=1,ex=[('x_glass','#7a2f3a')],s=1.06),
 'doc':dict(skin='#e6b48e',shirt='#f6f8fa',pants='#3c4654',hair='h_bald',hc='#dcdcdc',ex=[('x_glass','#30343e'),('x_coat','#f6f8fa','#aab4c0')],brow='#cfcfcf',s=1.08),
 'grayboy':dict(skin='#a9adb4',shirt='#6f747e',pants='#4f535c',hair='h_short',hc='#3f434b',brow='#33363c',s=.98),
 'graybaker':dict(skin='#a4a8af',shirt='#8f949c',pants='#50545c',hair='h_chef',hc='#ffffff',ex=[('x_apron','#747982')],brow='#33363c',s=1.1,wide=.86),
 'graykevin':dict(skin='#a9adb4',shirt='#7b808a',pants='#50545c',hair='h_shem',hc='#8e939c',ex=[('x_beard','#c2c5ca')],brow='#8a8d93',age=1,s=1.03),
}
_R=random.Random(5)
for i in range(14):
    f=i%2; CAST[f'p{i}']=dict(skin=_R.choice(['#f0bd92','#e0a87c','#cf9766','#f3c8a4']),shirt=_R.choice(['#d9503f','#3f7fc4','#4fa35a','#e5a93a','#8a5ab0','#e07aa0','#3aa6a0','#f1efe8']),pants=_R.choice(['#3c4660','#5b4634','#2f3b34','#6a3550']),hair=['h_short','h_hijab','h_side','h_long','h_shem','h_tail','h_cap'][i%7],hc=[_R.choice(['#231a18','#4a2a1c','#6a3a24']),_R.choice(['#e8c7a8','#7ac0c8','#c98ab0']),'#3a2a22','#5a3020','#efe9e0','#2a1a14','#c4483a'][i%7],skirt=int(i%7 in(1,3,5)),lash=int(i%7 in(1,3,5)),s=_R.uniform(.92,1.12))
    CAST[f'g{i}']={**CAST[f'p{i}'],'skin':'#a7abb2','shirt':['#6b7079','#7d828b','#5a5f68'][i%3],'pants':'#4b4f58','hc':'#565b64','brow':'#33363c'}
class Frame:
    def __init__(s,f,t): s.f=f; s.t=t; s.I=[]; s.L=[]; s.sph=[]; s.o={}
    def add(s,mesh,M=None,A=WH,B=WH,C=WH,tex=-1,e=1,key=None,fl=0,p=None,ry=0,rx=0,rz=0,k=1):
        if M is None: M=TRS(p or (0,0,0),ry,rx,rz,k)
        i=10000+G_[mesh] if mesh in G_ else IDX[mesh]; s.I.append((i,M,lin(A),lin(B),lin(C),tex,e,hash(key if key is not None else (mesh,len(s.I)))&0x7ffffff,fl)); return M
    def light(s,p,c,I=1,r=.12,d=(0,-1,0),cs=-2): c=lin(c); s.L.append((*p,*(v*I for v in c),r,*d,cs))
    def who(s,n,p,h=0,pose='stand',ex='neutral',say=0,k=None,**o):
        c=CAST[n]; t=s.t+hash(n)%97*.13; p=(p[0],0,p[1]) if len(p)==2 else p
        if not np.isscalar(h): h=math.degrees(math.atan2(h[0]-p[0],h[-1]-p[2]))
        S=c.get('s',1)*o.get('sc',1); wd=c.get('wide',1); br=math.sin(t*2.2)*.012; y=0; lean=o.get('lean',0); al=[0,4]; ar=[0,-4]; ll=0; lr=0; hp=o.get('hp',0)+math.sin(t*1.1)*1.5; hy=o.get('hy',0)+math.sin(t*.7)*2.5; roll=0; tw=0
        ph=o.get('ph',0); w=math.sin(ph*2*PI)
        if pose=='walk': ll=w*34; lr=-w*34; al=[-w*32,4]; ar=[w*32,-4]; y=abs(math.cos(ph*2*PI))*.045-.02
        elif pose=='run': ll=w*58; lr=-w*58; al=[-w*70-20,8]; ar=[w*70-20,-8]; y=abs(math.cos(ph*2*PI))*.13-.03; lean=lean or 12
        elif pose=='sit': ll=lr=-88; al=[-30,4]; ar=[-30,-4]; y=-.42
        elif pose=='sitfloor': ll=lr=-86; al=[-24,6]; ar=[-24,-6]; y=-.5
        elif pose=='up': q=math.sin(t*5)*6; al=[-172+q,24]; ar=[-172-q,-24]
        elif pose=='zomb': q=math.sin(t*2.4)*8; al=[-92+q,-3]; ar=[-88-q,3]; hp-=4; tw=math.sin(t*1.7)*3
        elif pose=='beg': q=math.sin(t*3)*7; al=[-150+q,20]; ar=[-154-q,-20]; hp=-32
        elif pose=='point': ar=[-92+math.sin(t*3)*2,2]
        elif pose=='pointup': ar=[-146,-24]; hp=-22
        elif pose=='wave': ar=[-150,-46+math.sin(t*9)*16]
        elif pose=='hold': al=[-68,-14]; ar=[-68,14]
        elif pose=='carry': al=[-84,2]; ar=[-84,-2]
        elif pose=='cover': al=[-104,-36]; ar=[-104,36]; hp=6
        elif pose=='shy': al=[-34,-22]; ar=[-34,22]; hp=14
        elif pose=='pull': q=math.sin(t*11)*3; al=[-72,-8]; ar=[-72,8]; lean=-24+q; ll=-20; lr=14
        elif pose=='push': al=[-86,0]; ar=[-86,0]; lean=16; ll=22; lr=-18
        elif pose=='dance': q=math.sin(t*8); al=[-90+q*60,20]; ar=[-90-q*60,-20]; y=abs(math.sin(t*8))*.14; tw=q*14; ll=q*18; lr=-q*18
        elif pose=='jump': al=[-150,30]; ar=[-150,-30]; ll=-20; lr=12
        elif pose=='shrug': al=[-40,46]; ar=[-40,-46]
        elif pose=='hips': al=[12,28]; ar=[12,-28]
        elif pose=='clap': q=abs(math.sin(t*10))*16; al=[-78,-6-q]; ar=[-78,6+q]
        elif pose=='wipe': q=math.sin(t*6); ar=[-120+q*14,q*22]; al=[-14,4]
        elif pose=='shiver': q=math.sin(t*30)*2; al=[-60,-30+q]; ar=[-60,30-q]; tw=q; hp=8
        elif pose=='crouch': ll=-70; lr=40; y=-.26; lean=18; al=[-50,0]; ar=[-50,0]
        if 'al' in o: al=o['al']
        if 'ar' in o: ar=o['ar']
        y+=o.get('y',0); B=TRS((p[0],p[1]+y*S,p[2]),h+tw,o.get('rx',0),o.get('roll',0),S)
        K=k or n; hip=B@TRS((0,.63,0)); u=hip@TRS((0,0,0),0,lean)
        sh,pa,sk=c['shirt'],c['pants'],c['skin']; fl=o.get('fl',0); cs=o.get('cs'); add=lambda m,M,a=WH,b=WH,cc=WH,tex=-1,kk='':s.add(m,M,a,b,cc,tex,1,(K,kk or m),fl|(1 if cs and (cs=='all' or (kk or m) in cs) else 0))
        for sd,a,kk in((-1,ll,'ll'),(1,lr,'lr')): add('leg',hip@TRS((sd*.155,0,0),0,a,0,(1,o.get('legk',1),1)),WH,pa,kk=kk)
        tx=text(c['txt'],256,216,fg='#cfd2d8',pad=.02) if c.get('txt') and not o.get('notxt') else -1
        add('torso',u@TRS((0,0,0),0,0,0,(wd,1+br,wd if wd<1.3 else 1.35)),sh,c.get('belt','#2a2320'),WH,tx)
        if c.get('skirt') and pose not in('sit','sitfloor'): add('skirt',hip@TRS((0,.03,0),0,0,0,(1,1,1.05)),pa)
        for sd,a,kk in((-1,al,'al'),(1,ar,'ar')): add('arm',u@TRS((sd*(.31*wd+.115),.57+br*.6,0),0,a[0],-a[1],(1,o.get('armk',1),1)),sh,WH,sk,kk=kk)
        H=u@TRS((0,.62*(1+br),0),hy,hp+0,o.get('hr',0))
        bl=0 if ex in('shock','scared','sleep','joy') else int((t+hash(n)%31*.11)%2.9<.11); mo=0
        if say: mo=[0,1,2,1,0,2,1,2][int(t*9)%8]
        add('head',H,cc=sk,tex=face(ex,mo,bl,o.get('lx',0),c.get('brow',c['hc'] if c['hair'] not in('h_hijab','h_shem','h_chef','h_cap','h_hat') else '#2a1c18'),c.get('lash',0),o.get('ly',0),c.get('age',0)))
        if c['hair']: add(c['hair'],H,c['hc'],c.get('hB',c.get('B',WH)))
        for e_ in c.get('ex',[])+o.get('xt',[]): add(e_[0],(u if e_[0] in('x_tie','x_apron','x_pack','x_coat','x_blanket') else H)@(TRS(s=(wd,1,1.35 if wd>1.3 else 1)) if e_[0]=='x_apron' else np.eye(4)),e_[1],e_[2] if len(e_)>2 else '#ffffff')
        s.last=dict(B=B,u=u,H=H,hr=u@TRS((.31*wd+.115,.57,0),0,ar[0],-ar[1])@TRS((0,-.55,0)),hl=u@TRS((-(.31*wd+.115),.57,0),0,al[0],-al[1])@TRS((0,-.55,0))); return s.last
def monster(F,p,h=0,k=1,step=None,hp=0,hy=0,jaw=0,key='m',crouch=0,A='#2a2433',lift=(0,0,0,0)):
    p=(p[0],0,p[1]) if len(p)==2 else p
    t=F.t+hash(key)%50*.1; H=6.1-crouch; bob=math.sin(t*1.6)*.06; B=TRS((p[0],p[1]+(H+bob)*k,p[2]),h,3+crouch*4,math.sin(t*.9)*1.2,k); F.add('mbody',B,key=(key,'b'))
    N=B@TRS((0,.35,1.75),hy+math.sin(t*.8)*4,hp+math.sin(t*1.3)*2); F.add('mhead',N,key=(key,'h')); F.add('mjaw',N@TRS((0,-.36,.42),0,8+jaw*26),key=(key,'j'))
    for i,(x,z) in enumerate(((-.8,1.1),(.8,1.1),(-.65,-1.35),(.65,-1.35))):
        ph=(step or 0)*2*PI+(0 if i in(0,3) else PI); sw=math.sin(ph)*(20 if step is not None else 0); li=max(0,math.cos(ph))*(24 if step is not None else 0)+lift[i]*40
        c=crouch*9; o=1 if x>0 else -1; up=(-28 if z>0 else 24)+sw-li*(1 if z>0 else .4)-(c if z>0 else -c); lo=(38 if z>0 else -34)-sw*.3+li*1.1+(c*2 if z>0 else -c*2)
        U=B@TRS((x,-.05,z),0,up-3,o*(13+c)); F.add('mup',U,key=(key,'u',i)); L=U@TRS((0,-3,0),0,lo,-o*(9+c)); F.add('mlo',L,key=(key,'l',i))
    return N
# ---------- إضاءة ----------
def sund(az,el): a,e=math.radians(az),math.radians(el); return (math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e))
LT={
 'day':dict(sd=sund(35,48),sc=('#fff0d2',2.7),sa=.02,st=('#3f86dd',1.0),sh=('#cfe6f7',.92),sg=('#8f9a78',.6),fc=('#cfe4f5',1),fd=.003,vol=.0,expo=.80,sat=1.16,con=1.04),
 'gold':dict(sd=sund(-60,16),sc=('#ffb066',3.6),sa=.03,st=('#5a78c0',.75),sh=('#ffc890',1.0),sg=('#7a5a48',.5),fc=('#ffcfa0',.9),fd=.003,vol=.22,expo=.84,sat=1.18,con=1.05),
 'gray':dict(sd=sund(30,60),sc=('#dfe6ee',.9),sa=.25,st=('#8f98a3',.85),sh=('#b4bbc4',.9),sg=('#5c6068',.5),fc=('#aab1ba',.8),fd=.010,vol=.12,expo=1.0,sat=1.05,con=1.06),
 'night':dict(sd=sund(-40,42),sc=('#8fb0ff',.55),sa=.03,st=('#0b1a44',.55),sh=('#27407c',.5),sg=('#10162c',.3),stars=1.1,fc=('#1a2c5c',.4),fd=.010,vol=.35,expo=1.45,sat=1.15,con=1.05),
 'room':dict(sd=sund(60,40),sc=('#ffe0b0',3.0),sa=.03,st=('#7fb0e6',.9),sh=('#d6e6f2',.9),sg=('#6a5a4a',.4),fc=('#d8c8b0',.5),fd=.002,vol=.5,expo=1.15,sat=1.12,con=1.04),
 'dark':dict(sd=sund(0,60),sc=('#000000',0),sa=.03,st=('#0a0f1e',.5),sh=('#121a2e',.5),sg=('#080a12',.4),fc=('#0e1526',.3),fd=.02,vol=.7,expo=1.5,sat=1.1,con=1.06),
}
# ---------- الفلم ----------
class Film:
    def __init__(s,proj,part=''):
        s.dir=f'{HERE}/{proj}'; s.S=[]; s.pre={}; s.name=part
    def lines(s,L):   # L: [[نص, لقطة, لقطة...]]
        s.L=L
    def build(s,END=None,tail=.9,only=None):
        W=json.load(open(f'{s.dir}/words{s.name}.json')); W=W.get('words',W) if isinstance(W,dict) else W; g=lambda w,k:w[{'w':0,'s':1,'e':2}[k]]
        i=0; T=[]
        for ln in s.L:
            n=len(clean(ln[0]).split()); T.append(max(0,g(W[i],'s')-.08)); i+=n
        assert i==len(W),(i,len(W)); T[0]=0; s.END=END or g(W[-1],'e')+tail; T.append(s.END); s.T=T; s.S=[]
        for k,ln in enumerate(s.L):
            sh=ln[1:]; w=[x.get('w',1) for x in sh]; a=T[k]; tot=T[k+1]-T[k]
            for x,q in zip(sh,w): b=a+tot*q/sum(w); s.S.append({**x,'a':a,'b':b}); a=b
        s.N=int(round(s.END*FPS)); return s
    def frame(s,f):
        t=f/FPS; i=len(s.S)-1
        while i>0 and s.S[i]['a']>t+1e-6: i-=1
        q=s.S[i]; u=cl((t-q['a'])/max(.01,q['b']-q['a'])); F=Frame(f,t); F.u=u; F.q=q; F.lt=t-q['a']; F.shot=i
        k=1-(1-u)**1.6 if q.get('ease',1) else u; c=q['cam']; l=q['look']; cp=mixv(c[0],c[1],k) if hasattr(c[0],'__len__') else c; lk=mixv(l[0],l[1],k) if hasattr(l[0],'__len__') else l
        F.cp=list(cp); F.lk=list(lk); F.fov=min(78,q.get('fov',42)*q.get('zf',1.2)); F.roll=q.get('roll',0); F.o=dict(LT[q.get('L','day')]); F.o.update(q.get('lt',{}))
        for g in q.get('groups',[q['set']]):
            if g in G_: F.add(g,np.eye(4),key='G'+g)
        if q['set'] in s.pre: s.pre[q['set']](F,t,u)
        for a in q.get('act',[]):
            n,p,*r=a; h=r[0] if r else 0; o=dict(r[1]) if len(r)>1 else {}; p=(p[0],0,p[1]) if len(p)==2 else p
            if 'to' in o:
                to=o.pop('to'); to=(to[0],p[1],to[1]) if len(to)==2 else to; a0,a1=o.pop('tw',(0,1)); v=cl((u-a0)/(a1-a0)); v=ez(v) if o.pop('ease',0) else v; D=math.dist(p,to); p2=mixv(p,to,v); po=o.setdefault('pose','walk')
                if v<1 and v>0 and po in('walk','run'): o['ph']=D*v/(1.25 if po=='walk' else 2.1)
                elif po in('walk','run'): o['pose']=o.pop('then','stand')
                if h is None: h=to
                if (v>=1 or v<=0) and not o.pop('h0',0): h=(p2[0]+to[0]-p[0],p2[2]+to[2]-p[2]) if not np.isscalar(h) and D>0 else h
                p=p2
            o.pop('then',None); o.pop('h0',None)
            if callable(o.get('pose')): o['pose']=o['pose'](u)
            F.who(n,p,h,k=o.pop('key',None),**o)
        if q.get('fx'): q['fx'](F,u,t)
        am=q.get('hand',.012); F.cp[0]+=nz(t*1.1,3)*am; F.cp[1]+=nz(t*1.3,8)*am; F.lk[0]+=nz(t*.9,1)*am; F.lk[1]+=nz(t*1.2,5)*am
        sk=q.get('shake')
        if sk:
            for (a,m) in sk:
                d=F.lt-a
                if 0<d<.6: z=m*(1-d/.6)**2; F.cp[0]+=math.sin(d*85)*z; F.cp[1]+=math.cos(d*70)*z
        return F
    def pack(s,f,F,cut):
        o=F.o; C=lambda k,d=('#000000',0): [v*o.get(k,d)[1] for v in lin(o.get(k,d)[0])]
        foc=o.get('focus') or math.dist(F.cp,F.lk); b=[struct.pack('2i',f,cut)]
        v=[*F.cp,*F.lk,F.roll,F.fov,foc,o.get('ap',0),*o['sd'],*C('sc'),o.get('sa',.02),*C('st'),*C('sh'),*C('sg'),o.get('stars',0),*C('fc'),o.get('fd',0),o.get('vol',0),o.get('expo',1),o.get('sat',1.1),o.get('con',1.03),*o.get('tint',(1,1,1)),F.t,o.get('grey',0),o.get('edge',0),o.get('bloom',.55),o.get('vig',.3),o.get('spp',2),o.get('split',0),o.get('x0',0),o.get('scope',0)]
        b.append(struct.pack(f'{len(v)}f',*v)); b.append(struct.pack('i',len(F.sph))); [b.append(struct.pack('4f',*x)) for x in F.sph]; b.append(struct.pack('i',len(F.L))); [b.append(struct.pack('11f',*x)) for x in F.L]; b.append(struct.pack('i',len(F.I)))
        for m,M,A,B,Cc,tx,e,k,fl in F.I: b.append(struct.pack('i21fif2i',m,*M[:3].ravel(),*A,*B,*Cc,tx,e,k,fl))
        return b''.join(b)
    def write(s,fn,frames=None):
        body=[]; last=None; frames=range(s.N) if frames is None else frames
        for f in frames: F=s.frame(f); body.append(s.pack(f,F,int(F.shot!=last or bool(F.q.get('cut1'))))); last=F.shot
        with open(fn,'wb') as o:
            o.write(struct.pack('i',len(Tex.L)))
            for im in Tex.L: o.write(struct.pack('2i',*im.size)); o.write(im.tobytes())
            o.write(struct.pack('i',len(GN)))
            for g in GN:
                o.write(struct.pack('i',len(g.L)))
                for m,M,A,B,C,tx,e in g.L: o.write(struct.pack('i21fif',m,*M[:3].ravel(),*A,*B,*C,tx,e))
            for b in body: o.write(b)
            o.write(struct.pack('i',-1))
import re
TAG=re.compile(r'\[[^\]]*\]')
def clean(t): return ' '.join(TAG.sub(' ',t).split())
def run(film,proj):   # python3 story.py stills "1,2" out.jpg | write | mids out.jpg [كل كم لقطة]
    import subprocess
    a=sys.argv[1]; d=film.dir
    if a=='write': film.write(f'{d}/film{film.name}.scn'); print(film.N,'frames',len(film.S),'shots',round(film.END,2)); return
    if a=='mids': fr=[int((q['a']*.42+q['b']*.58)*FPS) for q in film.S]; sl=sys.argv[3] if len(sys.argv)>3 else ''; fr=(([fr[i] for i in eval(sl)]) if sl.startswith('+') or sl.startswith('[') else eval(f'fr[{sl}]')) if sl else fr
    else: fr=[int(x) for x in sys.argv[2].split(',')]
    outf=sys.argv[2] if a=='mids' else sys.argv[3]; w=int(os.environ.get('SW','288')); h=w*16//9; sd=f'{d}/still{film.name}'; subprocess.run(['rm','-rf',sd]); film.write(f'{d}/still.scn',sorted(set(fr)))
    subprocess.run([HERE+'/rt',HERE+'/lib.bin',f'{d}/still.scn',sd,str(w),str(h),','.join(map(str,fr))]); ims=[Image.open(f'{sd}/f{f:05d}.jpg') for f in fr]; n=int(os.environ.get('COLS','8')); S=Image.new('RGB',(n*w,-(-len(ims)//n)*h)); dr=ImageDraw.Draw(S)
    for i,im in enumerate(ims): S.paste(im,(i%n*w,i//n*h)); dr.text((i%n*w+5,i//n*h+4),str(fr[i]),fill='yellow')
    S.save(f'{d}/{outf}',quality=88); print(outf,S.size)
