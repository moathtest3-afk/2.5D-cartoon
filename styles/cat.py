"""a small ginger alley cat running at us, drawn 2D face on a 3D body"""
from lib import *
import cairosvg
def face(path):
    s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><g fill="#a8501a" opacity=".9"><path d="M500,300 q-14,70 0,120 q14,-50 0,-120Z M430,315 q-10,60 14,100 q8,-50 -14,-100Z M570,315 q10,60 -14,100 q-8,-50 14,-100Z"/></g><ellipse cx="500" cy="640" rx="120" ry="78" fill="#fff4e2"/>'
    for x in (400,600): s+=f'<ellipse cx="{x}" cy="520" rx="66" ry="72" fill="#1b1012"/><ellipse cx="{x}" cy="520" rx="58" ry="64" fill="#e9f29a"/><ellipse cx="{x}" cy="520" rx="58" ry="64" fill="none" stroke="#7fa83a" stroke-width="9"/><ellipse cx="{x+4}" cy="524" rx="15" ry="22" fill="#120a0a"/><circle cx="{x-18}" cy="496" r="11" fill="#fff"/>'
    s+='<path d="M482,604 h36 l-18,18Z" fill="#c9525a" stroke="#1b1012" stroke-width="5" stroke-linejoin="round"/><path d="M452,650 Q500,628 548,650 Q556,712 500,716 Q444,712 452,650Z" fill="#5a1418" stroke="#1b1012" stroke-width="7"/><path d="M466,655 l9,20 l9,-23Z M516,652 l9,23 l9,-20Z" fill="#fff"/><path d="M470,700 Q500,676 530,700 Q518,712 500,712 Q482,712 470,700Z" fill="#e07a80"/>'
    for sg in (-1,1):
        for d in (-14,6,26): s+=f'<path d="M{500+sg*105},{632+d*.6} L{500+sg*235},{612+d*1.7}" stroke="#fff4e2" stroke-width="5" stroke-linecap="round"/>'
    cairosvg.svg2png((s+'</svg>').encode(),write_to=path,output_width=1024)
_cm={}
def _mats():
    p=f'{HERE}/tex/cat_face.png'; face(p)
    fur=pbr('catfur','#d0722c',0.5,coat=0.25,coatr=0.25,sss=0.15,sssc=0.02,bump=(120,0.2,0.004,4)); n,l=nodes(fur); tc=n.new('ShaderNodeTexCoord'); w=n.new('ShaderNodeTexWave'); w.bands_direction='Y'; w.inputs['Scale'].default_value=5.5; w.inputs['Distortion'].default_value=2.2; rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=0.62; rp.color_ramp.elements[0].color=srgb('#d8792f'); rp.color_ramp.elements[1].position=0.70; rp.color_ramp.elements[1].color=srgb('#9a4717'); l.new(tc.outputs['Object'],w.inputs[0]); l.new(w.outputs[0],rp.inputs[0]); l.new(rp.outputs[0],P(fur).inputs['Base Color'])
    wh=pbr('catwhite','#f4e8d4',0.5,coat=0.25,sss=0.15,sssc=0.02); hd=pbr('cathead','#d8792f',0.45,coat=0.35,coatr=0.2,sss=0.15,sssc=0.02); n,l=nodes(hd); uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; t=imgtex(hd,p,uv.outputs[0],ext='CLIP'); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=srgb('#d8792f'); l.new(t.outputs['Alpha'],mx.inputs['Factor']); l.new(t.outputs['Color'],mx.inputs[7]); l.new(mx.outputs[2],P(hd).inputs['Base Color'])
    return fur,wh,hd
def build(loc=(0,0,0),rot=0,scale=1.0,col=None,phase=None):
    """phase None: the still pose; 0..1: a point in the gallop"""
    e=empty('cat',col=col); K=[]
    if not _cm or 'catfur' not in D.materials: _cm.update(zip('fur wh hd'.split(),_mats()))
    fur,wh,hd=_cm['fur'],_cm['wh'],_cm['hd']
    nu,nv=80,50; u,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); d=np.stack([np.sin(u)*np.cos(v),-np.cos(u)*np.cos(v),np.sin(v)],-1); uvm=np.stack([0.5+u/np.pi,0.5+v/np.pi],-1); uvm[np.abs(u)>np.pi/2]=(0.01,0.01); HC=np.array([0,-0.205,0.225])
    K.append(mesh('ch',(d*np.array([0.108,0.092,0.092])+HC).reshape(-1,3),grid_faces(nu,nv),hd,uv=uvm.reshape(-1,2),col=col))
    for s in (-1,1):
        o=lathe('cear',[(0.036,0),(0.030,0.022),(0.015,0.055),(0.003,0.074)],fur,24,col=col); o.location=HC+np.array([s*0.062,0.02,0.062]); o.rotation_euler=(0.5,s*0.62,0); o.scale=(1,0.5,1); K.append(o)
    if phase is None:
        K.append(tube('cb',catmull([(0,-0.13,0.185),(0,-0.02,0.215),(0,0.12,0.200),(0,0.20,0.175)],10),np.interp(np.linspace(0,1,31),[0,0.4,1],[0.062,0.078,0.066]),fur,28,col=col))
        for s,fw,ln in((-1,-0.33,0.02),(1,-0.27,0.055)):
            K.append(tube('fl',catmull([(s*0.045,-0.12,0.155),(s*0.060,-0.20,0.095),(s*0.062,fw,ln)],8),[0.030]*8+[0.024]*9,fur,16,col=col)); K.append(sphere('paw',0.029,wh,(s*0.062,fw-0.008,ln),20,(1,1.25,0.8),col=col))
            K.append(tube('bl',catmull([(s*0.055,0.17,0.17),(s*0.085,0.26,0.13),(s*0.080,0.36+s*0.04,0.055)],8),[0.040]*6+[0.026]*11,fur,16,col=col))
        K.append(tube('tail',catmull([(0,0.21,0.20),(0.01,0.29,0.30),(-0.02,0.30,0.44),(0.03,0.27,0.56)],12),np.interp(np.linspace(0,1,37),[0,0.3,0.75,1],[0.026,0.052,0.056,0.012]),fur,20,col=col))
    else:
        T=2*math.pi*phase; c_=math.cos(T); ar_=max(0,-c_); st=max(0,c_); hop=0.055*max(0,math.sin(T))
        K.append(tube('cb',catmull([(0,-0.13-0.03*st+0.03*ar_,0.185+hop),(0,-0.02,0.215+0.045*ar_-0.012*st+hop),(0,0.12,0.200+0.045*ar_-0.012*st+hop),(0,0.20+0.05*st-0.05*ar_,0.175+hop)],10),np.interp(np.linspace(0,1,31),[0,0.4,1],[0.062,0.078,0.066]),fur,28,col=col))
        for s in(-1,1):
            q=T+s*0.35; fy=-0.215-0.150*math.cos(q); fz=0.022+0.105*max(0,math.sin(q+0.5))+hop*0.6; K.append(tube('fl',catmull([(s*0.045,-0.12,0.155+hop),(s*0.058,(-0.12+fy)/2-0.02*math.sin(q),(0.155+fz)/2+0.01+hop*0.5),(s*0.060,fy,fz)],8),[0.030]*8+[0.024]*9,fur,16,col=col)); K.append(sphere('paw',0.029,wh,(s*0.060,fy-0.008,fz),20,(1,1.25,0.8),col=col))
            q=T+math.pi*0.92+s*0.35; by=0.300-0.190*math.cos(q); bz=0.022+0.115*max(0,math.sin(q+0.4))+hop*0.6; K.append(tube('bl',catmull([(s*0.055,0.17,0.17+hop),(s*0.082,(0.17+by)/2+0.06,(0.17+bz)/2+0.015),(s*0.076,by,bz)],8),[0.040]*6+[0.026]*11,fur,16,col=col))
        w=lambda k:0.05*math.sin(T-k); K.append(tube('tail',catmull([(0,0.21,0.20+hop),(0.01+w(1)*0.5,0.31,0.29+hop),(w(2),0.38,0.42+hop+0.3*w(2)),(w(3)*1.4,0.42,0.54+hop+0.4*w(3))],12),np.interp(np.linspace(0,1,37),[0,0.3,0.75,1],[0.026,0.052,0.056,0.012]),fur,20,col=col))
        for o in K:
            if o.name.startswith(('ch','cear')): o.location.z+=hop+0.012*math.sin(T+1)
    parent(K,e); e.location=loc; e.rotation_euler=(0,0,rot); e.scale=(scale,)*3; return e
