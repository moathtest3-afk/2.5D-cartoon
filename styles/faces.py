"""New faces for the same hero.   python faces.py f=1..4 F=16     use(k) before act.Boy(), nose(boy,k) after it"""
import face
INK='#2a1a15'; _svg=face.face_svg
def blink(cid,cx,cy,w,h,lid,skin,ink,th=9):
    """the lid comes down over whatever is inside the eye"""
    if lid<=0: return ''
    y=cy-h/2+lid*h; return f'<path d="M{cx-w},{cy-h} H{cx+w} V{y-h*0.04} Q{cx},{y+h*0.10} {cx-w},{y-h*0.04}Z" fill="{skin}"/><path d="M{cx-w*0.6},{y-h*0.03} Q{cx},{y+h*0.09} {cx+w*0.6},{y-h*0.03}" stroke="{ink}" stroke-width="{th}" fill="none" stroke-linecap="round"/>'
SK='#cc8a63'
def closed(cx,cy,w,th): return f'<path d="M{cx-w*0.42},{cy+6} Q{cx},{cy+w*0.30} {cx+w*0.42},{cy+6}" stroke="{INK}" stroke-width="{th}" fill="none" stroke-linecap="round"/>'
def e1(cx,cy,w,h,gx,gy,lid=0,flip=1,**k):
    """shiny dark beads, no white"""
    if lid>0.85: return closed(cx,cy,w*0.8,13)
    a,b=w*0.31,h*0.37*(1-0.9*lid); x=cx+gx*w*0.17; y=cy+gy*h*0.12+lid*h*0.12; hx=x-a*0.30+gx*5
    return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#1c100d"/><ellipse cx="{x}" cy="{y+b*0.42}" rx="{a*0.70}" ry="{b*0.44}" fill="#6b3a1e" opacity=".9"/><ellipse cx="{x}" cy="{y+b*0.62}" rx="{a*0.44}" ry="{b*0.20}" fill="#c47f3d" opacity=".85"/><ellipse cx="{hx}" cy="{y-b*0.42}" rx="{a*0.33}" ry="{b*0.27}" fill="#fff"/><circle cx="{x+a*0.40}" cy="{y+b*0.30}" r="{a*0.14}" fill="#fff" opacity=".85"/>'
def e2(cx,cy,w,h,gx,gy,lid=0,flip=1,**k):
    """film eyes: round, big warm iris, soft lid instead of an ink outline"""
    if lid>0.9: return closed(cx,cy,w*1.05,9)
    a,b=w*0.52,h*0.47; r=w*0.375; x=cx+gx*w*0.17; y=cy+gy*h*0.13; c=f'q{int(cx)}'
    o=f'<clipPath id="{c}"><ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}"/></clipPath><ellipse cx="{cx}" cy="{cy-5}" rx="{a+9}" ry="{b+9}" fill="#a9623f" opacity=".55"/><ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}" fill="#fdf6ea"/><g clip-path="url(#{c})">'
    o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4a2412"/><circle cx="{x}" cy="{y}" r="{r*0.90}" fill="#7d4520"/><ellipse cx="{x}" cy="{y+r*0.38}" rx="{r*0.70}" ry="{r*0.46}" fill="#c98240" opacity=".9"/><circle cx="{x}" cy="{y}" r="{r*0.50}" fill="#140a08"/><ellipse cx="{cx}" cy="{cy-b*1.02}" rx="{a*1.2}" ry="{b*0.40}" fill="#6b3f3a" opacity=".38"/><circle cx="{x-r*0.36}" cy="{y-r*0.40}" r="{r*0.27}" fill="#fff"/><circle cx="{x+r*0.42}" cy="{y+r*0.38}" r="{r*0.12}" fill="#fff" opacity=".85"/>'
    return o+blink(c,cx,cy,w*1.1,h,lid,SK,'#5a2f20',8)+f'</g><path d="M{cx-a-2},{cy-b*0.12} C{cx-a},{cy-b*0.80} {cx-a*0.5},{cy-b-4} {cx},{cy-b-4} C{cx+a*0.5},{cy-b-4} {cx+a},{cy-b*0.80} {cx+a+2},{cy-b*0.12}" stroke="#3a1d15" stroke-width="9" fill="none" stroke-linecap="round"/>'
def e3(cx,cy,w,h,gx,gy,lid=0,flip=1,**k):
    """classic comedy: plain white balls close together, small pupils"""
    cx=500+(cx-500)*0.80
    if lid>0.9: return closed(cx,cy,w*1.1,11)
    a,b=w*0.56,h*0.56; r=w*0.17; x=cx+gx*w*0.27; y=cy+gy*h*0.25; c=f'r{int(cx)}'
    return f'<clipPath id="{c}"><ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}"/></clipPath><ellipse cx="{cx}" cy="{cy}" rx="{a+4}" ry="{b+4}" fill="#8a4c33" opacity=".75"/><ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}" fill="#fffaf2"/><g clip-path="url(#{c})"><circle cx="{x}" cy="{y}" r="{r}" fill="#1c100d"/><circle cx="{x-r*0.30}" cy="{y-r*0.36}" r="{r*0.28}" fill="#fff"/>'+blink(c,cx,cy,w*1.15,h*1.15,lid,SK,'#5a2f20',9)+'</g>'
def e4(cx,cy,w,h,gx,gy,lid=0,flip=1,**k):
    """almond eyes with a heavy lid and strong lashes"""
    if lid>0.9: return closed(cx,cy,w*1.15,12)
    s=flip; w*=1.12; h*=0.80; L=cx-s*w/2; R=cx+s*w/2; r=h*0.43; x=cx+gx*w*0.18; y=cy+gy*h*0.12; c=f's{int(cx)}'
    up=f'C{cx-s*w*0.36},{cy-h*0.46} {cx+s*w*0.10},{cy-h*0.66} {R},{cy-h*0.12}'; lo=f'C{cx+s*w*0.36},{cy+h*0.40} {cx-s*w*0.16},{cy+h*0.54} {L},{cy+h*0.16}'; sh=f'M{L},{cy+h*0.16} {up} {lo}Z'
    o=f'<path d="M{L+s*4},{cy-h*0.22} C{cx-s*w*0.30},{cy-h*0.72} {cx+s*w*0.12},{cy-h*0.86} {R-s*2},{cy-h*0.36}" stroke="#9a573b" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/><clipPath id="{c}"><path d="{sh}"/></clipPath><path d="{sh}" fill="#fdf4e6"/><g clip-path="url(#{c})"><circle cx="{x}" cy="{y}" r="{r}" fill="#2b140b"/><circle cx="{x}" cy="{y}" r="{r*0.88}" fill="#5e3318"/><ellipse cx="{x}" cy="{y+r*0.40}" rx="{r*0.62}" ry="{r*0.40}" fill="#b06f34" opacity=".9"/><circle cx="{x}" cy="{y}" r="{r*0.46}" fill="#120807"/><path d="{sh}" transform="translate(0 {-h*0.62})" fill="#5e3a3a" opacity=".35"/><circle cx="{x-r*0.34}" cy="{y-r*0.36}" r="{r*0.27}" fill="#fff"/>'
    return o+blink(c,cx,cy,w,h,lid,SK,INK,11)+f'</g><path d="M{L},{cy+h*0.16} {up} l{s*13},-9 C{cx+s*w*0.16},{cy-h*0.84} {cx-s*w*0.38},{cy-h*0.60} {L},{cy+h*0.16}Z" fill="{INK}"/>'
def brow(th_,w_,col,dy=0,sq=1.0):
    def f(cx,cy,w,ang,th=27,flip=1,arch=10):
        w=w*w_; cy+=dy; a=f'<path d="M{cx-w/2},{cy+4} Q{cx},{cy-arch-th*0.5} {cx+w/2},{cy+4}" stroke="{col}" stroke-width="{th_}" fill="none" stroke-linecap="round"/>'; return f'<g transform="rotate({ang*sq} {cx} {cy})">{a}</g>'
    return f
FACES={1:dict(eye=e1,brow=brow(17,0.62,INK,8),nose=0.86,sc=1.0),2:dict(eye=e2,brow=brow(19,0.88,'#3a2018',-4),nose=0.95,sc=1.10),3:dict(eye=e3,brow=brow(26,0.80,INK,-12),nose=1.35,sc=1.0),4:dict(eye=e4,brow=brow(24,1.12,INK,10),nose=0.92,sc=1.0)}
def use(k):
    F=FACES[k]; face.eye=F['eye']; face.brow=F['brow']
    def svg(**q):
        q['ew']=q.get('ew',104)*F['sc']; q['eh']=q.get('eh',128)*F['sc']; s=_svg(**q); import re
        return re.sub(r'<path d="M\d+,630 l10,-15"[^>]*/><path d="M\d+,630 l10,-15"[^>]*/>','',s)      # no hatching on the cheeks
    face.face_svg=svg; return F
def nose(k):
    import bpy
    for o in bpy.data.objects:
        if o.name.startswith('nose'): o.scale=[v*FACES[k]['nose'] for v in o.scale]
if __name__=='__main__':
    from lib import *; import act, film, figures_scene as a_scene; from film import *
    k=arg('f',1); reset(); use(k); boy=act.Boy(); nose(k); dry(boy.M); a_scene.lights(); s=setup(1080,1920,arg('spp',6),bounces=2); fast(s,arg('spp',6)); cam=setcam(cam_at(0)[:3],LENS,cam_at(0)[3]); p=act.perf
    for i in [int(x) for x in arg('F','16,72').split(',')]:
        t=i/FPS; x,y,z,sh=cam_at(t); cam.location=(x,y,z); cam.data.shift_y=sh; act.perf=(lambda t_,d=0:{**p(t_,d),'mouth':'smile','gx':0.05,'gy':0.0,'lid':0,'yaw':4,'browi':2,'browy':0}) if i==16 else p
        boy.pose(t,i//2,facedir=f'v{k}'); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/face{k}_{i:03d}.exr')
