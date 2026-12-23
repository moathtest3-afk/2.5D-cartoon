from paper import *; import cairosvg, face
F=0.045                                   # pop-up crease
T='#1f8f8c'; GOLD='#d9a441'; CREAM='#f1e4c6'; NIGHT='#1b2a52'; WOOD='#96592f'; SAND='#d9ae6c'; TERRA='#c26a43'; ROSE='#cf8a6b'; RED='#b3202a'; GREEN='#3f7a4c'
Z0=0.16
def lamps(loc,e,c='#ffb760',s=0.05): return light('POINT',loc,e,c,s)
# ---------------- shapes
def sky():
    g=np.random.default_rng(6); A=archp(0,Z0,3.10,5.0,0.20,40); holes=[]; mo=Point(0.52,3.86).buffer(0.86)
    for i in range(150):
        x,z=g.uniform(-1.4,1.4),g.uniform(1.6,5.0); 
        if not A.buffer(-0.30).contains(Point(x,z)) or mo.contains(Point(x,z)): continue
        r=g.choice([0.011,0.016,0.024,0.040],p=[0.45,0.33,0.15,0.07]); h=star8(x,z,r*1.5,rot=g.uniform(0,40)) if r>0.03 else blob(x,z,r,n=10)
        if all(h.distance(q)>0.03 for q in holes): holes.append(h)
    card(A.difference(unary_union(holes)),1.30,NIGHT,0.02,fold=F,trans=0.10); m=emis('back','#ffe3a0',2.2); o=card(A.buffer(-0.06),1.40,'#ffffff',0.004,mat=m,core=False,fold=F); o.visible_diffuse=False; o.visible_glossy=False
    # frame: two nested lace arches
    O=archp(0,Z0,3.34,5.16,0.20,44); I=archp(0,Z0-0.1,2.74,4.92,0.20,44); ring=O.difference(I); cut=[]; mid=archp(0,Z0-0.05,3.04,5.04,0.20,60).exterior; L=mid.length; n=54
    for i in range(n):
        p=mid.interpolate((i+0.5)/n*L)
        if p.y<Z0+0.10: continue
        cut.append(star8(p.x,p.y,0.068) if i%2 else blob(p.x,p.y,0.024,n=12))
    card(ring.difference(unary_union(cut)),1.10,'#c98f3a',0.022,fold=F,trans=0.08); 
    gl=card(O.buffer(-0.04).difference(I.buffer(0.04)),1.16,'#ffffff',0.004,mat=emis('lace','#ffcf7a',1.7),core=False,fold=F); gl.visible_diffuse=False; gl.visible_glossy=False
    I2=archp(0,Z0-0.1,2.56,4.80,0.20,60); edge=I2.exterior; sc=[]; n=70
    for i in range(n): p=edge.interpolate((i+0.5)/n*edge.length); sc.append(blob(p.x,p.y,0.055,n=16))
    card(archp(0,Z0,2.80,4.94,0.20,60).difference(I2).union(unary_union([s for s in sc if s.centroid.y>Z0+0.05])).difference(archp(0,Z0-0.2,2.46,4.85,0.20,60)).buffer(0),1.02,'#8d2f2c',0.018,fold=F,trans=0.12)
def moon():
    c=(0.52,3.86); k=0.0
    card(blob(*c,0.60,n=90),0.86,'#fff0c4',0.02,trans=0.72,core=False); lamps((c[0],1.03,c[1]),9,'#ffdf9a',0.12)
    g=np.random.default_rng(3); cr=[]
    for x,z,r in((-0.20,0.18,0.13),(0.16,0.05,0.18),(-0.10,-0.22,0.11),(0.30,-0.22,0.08),(0.02,0.38,0.07),(-0.36,-0.06,0.07),(0.36,0.26,0.05)): cr.append(af.translate(smooth(blob(0,0,r,r*0.86).union(blob(r*0.4,r*0.3,r*0.6)),0.02),c[0]+x,c[1]+z))
    card(unary_union(cr).intersection(blob(*c,0.57)),0.838,'#e9c987',0.010,trans=0.5)
    for a in (-0.22,0.25): thread((c[0]+a,0.86,c[1]+0.55),(c[0]+a,0.86,7.5))
def cloud(cx,cz,w,y,color,seed,q=True,strings=True):
    g=np.random.default_rng(seed); n=5; xs=np.linspace(-0.40,0.40,n)*w; rs_=np.array([0.13,0.20,0.25,0.19,0.12])*w*g.uniform(0.85,1.1,n); u=unary_union([blob(cx+x,cz+r*0.55,r) for x,r in zip(xs,rs_)]+[sbox(cx-0.47*w,cz-0.045*w,cx+0.47*w,cz+0.10*w)]); u=smooth(u,0.02).intersection(sbox(cx-w,cz-0.045*w,cx+w,cz+w))
    card(u,y,color,0.018,wave=(0.02,2.2,seed)); card(af.scale(u,0.86,0.74,origin=(cx,cz-0.04*w)),y-0.045,lighten(color,0.35),0.014,wave=(0.02,2.2,seed))
    if q:
        for x,r in list(zip(xs,rs_))[1:4]: quill(cx+x,cz+r*0.42,r*0.50,y-0.055,0.05,lighten(color,0.75),2.4,g.uniform(0,6),1 if g.random()<0.5 else -1,th=0.008)
    if strings:
        for s in(-0.3,0.3): thread((cx+s*w,y,cz+0.22*w),(cx+s*w,y,7.5))
def skyline():
    g=np.random.default_rng(9)
    for y,base,col,sd in((0.92,1.42,'#4a5a86',1),(0.80,1.08,'#5d6a8f',5)):
        g=np.random.default_rng(sd); P_=[sbox(-1.5,Z0,1.5,base-0.25)]; x=-1.5
        while x<1.45:
            w=g.uniform(0.16,0.34); h=base+g.uniform(-0.22,0.12); P_.append(sbox(x,Z0,x+w,h))
            r=g.random()
            if r<0.30: P_.append(af.translate(af.scale(DOME,w*0.62,w*0.62,origin=(0,0)),x+w/2,h-0.01))
            elif r<0.48: P_+=[sbox(x+w*0.4,h,x+w*0.4+0.045,h+0.42),blob(x+w*0.4+0.022,h+0.44,0.035)]
            elif r<0.70: P_+=[sbox(x+k*w/4,h,x+k*w/4+w/8,h+0.04) for k in range(4)]
            x+=w+0.004
        u=unary_union(P_).buffer(0.001); ho=[sbox(a,b,a+0.028,b+0.045) for a,b in zip(g.uniform(-1.35,1.35,34),g.uniform(0.75,base-0.12,34))]; card(u.difference(unary_union(ho)),y,col,0.016,fold=F,trans=0.18); lamps((0.6 if sd==1 else -0.6,y+0.07,0.95),1.6,'#ffb760')
_h=catmull([(0.50,0.0),(0.625,0.20),(0.615,0.46),(0.42,0.78),(0.15,1.02),(0.0,1.26)],14); DOME=Polygon(np.concatenate([_h,_h[::-1]*np.array([-1,1])]))
def crescent(cx,cz,r): return blob(cx,cz,r,n=40).difference(blob(cx,cz+r*0.42,r*0.80,n=40))
def mosque(cx=-0.34,y=0.52):
    w=1.36; h=1.62; b=sbox(cx-w/2,Z0,cx+w/2,h); mer=[Polygon([(x-0.045,h-0.01),(x+0.045,h-0.01),(x+0.045,h+0.045),(x,h+0.105),(x-0.045,h+0.045)]) for x in np.linspace(cx-w/2+0.05,cx+w/2-0.05,13)]; iw=archp(cx,Z0,0.46,0.86,0.22); sd=[archp(cx+s*0.46,Z0+0.30,0.24,0.50,0.2) for s in(-1,1)]
    card(b.union(unary_union(mer)).difference(unary_union([iw]+sd)),y,SAND,0.02,fold=F); fr=archp(cx,Z0,0.62,0.98,0.22).difference(iw); card(fr,y-0.028,T,0.014,fold=F); card(archp(cx,Z0,0.545,0.92,0.22).difference(archp(cx,Z0,0.485,0.88,0.22)),y-0.045,GOLD,0.008,fold=F,metal=0.6,rough=0.45)
    for s in(-1,1): card(archp(cx+s*0.46,Z0+0.26,0.33,0.60,0.2).difference(sd[0 if s<0 else 1]),y-0.026,'#a04f33',0.012,fold=F)
    card(sbox(cx-w/2-0.02,h-0.13,cx+w/2+0.02,h-0.05).difference(unary_union([star8(x,h-0.09,0.022) for x in np.linspace(cx-w/2+0.06,cx+w/2-0.06,16)])),y-0.030,T,0.012,fold=F)
    card(iw.buffer(0.012),y+0.030,'#15484f',0.010,trans=0.05); card(unary_union([star8(cx+(i-1.5)*0.105,Z0+0.09+j*0.105+(i%2)*0.052,0.026) for i in range(4) for j in range(7)]).intersection(iw.buffer(-0.02)),y+0.018,'#e0b45a',0.006,core=False)
    card(sbox(cx-w/2+0.02,Z0,cx+w/2-0.02,h-0.16),y+0.055,'#ffc766',0.008,trans=0.85,core=False); lamps((cx-0.3,y+0.13,0.72),4.5); lamps((cx+0.3,y+0.13,0.72),4.5)
    dr=sbox(cx-0.50,h+0.02,cx+0.50,h+0.27); wn=[archp(x,h+0.06,0.072,0.16,0.2,8) for x in np.linspace(cx-0.42,cx+0.42,8)]; card(dr.difference(unary_union(wn)),y+0.03,'#e6c17f',0.018,fold=F); card(sbox(cx-0.48,h+0.03,cx+0.48,h+0.25),y+0.07,'#ffc766',0.006,trans=0.85,core=False); lamps((cx,y+0.13,h+0.14),2.2)
    zz=h+0.25; D_=af.translate(DOME,cx,zz); card(D_,y+0.02,T,0.022,fold=F*0.6,trans=0.12); hw=lambda z:np.interp(z,_h[:,1],_h[:,0])
    for k in(-0.80,-0.55,-0.28,0,0.28,0.55,0.80): zs=np.linspace(0.02,1.12,24); card(LineString([(cx+k*hw(z),zz+z) for z in zs]).buffer(0.0085),y-0.002,GOLD,0.010,metal=0.6,rough=0.42,core=False)
    zg=[(cx+hw(0.22)*q,zz+(0.20 if i%2 else 0.34)) for i,q in enumerate(np.linspace(-0.985,0.985,27))]; card(LineString(zg).buffer(0.018,join_style=2).intersection(D_),y-0.012,CREAM,0.010); card(sbox(cx-0.7,zz+0.075,cx+0.7,zz+0.135).intersection(D_),y-0.012,'#16686b',0.010); card(sbox(cx-0.7,zz+0.40,cx+0.7,zz+0.435).intersection(D_),y-0.012,GOLD,0.010,metal=0.6,rough=0.42)
    tz=zz+1.24; card(unary_union([sbox(cx-0.008,tz-0.02,cx+0.008,tz+0.15),blob(cx,tz+0.03,0.026),blob(cx,tz+0.085,0.019),crescent(cx,tz+0.185,0.055)]),y+0.01,GOLD,0.012,metal=0.7,rough=0.38,core=False)
    for mx,mh,my in((cx-0.86,3.72,y+0.06),(cx+0.98,3.10,y+0.09)):
        s=Polygon([(mx-0.098,Z0),(mx+0.098,Z0),(mx+0.078,mh*0.70),(mx-0.078,mh*0.70)]); bal=Polygon([(mx-0.078,mh*0.70-0.10),(mx+0.078,mh*0.70-0.10),(mx+0.155,mh*0.70+0.02),(mx+0.155,mh*0.70+0.09),(mx-0.155,mh*0.70+0.09),(mx-0.155,mh*0.70+0.02)]); up=sbox(mx-0.058,mh*0.70+0.05,mx+0.058,mh*0.90); cap=af.translate(af.scale(DOME,0.145,0.20,origin=(0,0)),mx,mh*0.90-0.005)
        wn=[archp(mx,z,0.052,0.13,0.2,8) for z in np.arange(0.85,mh*0.62,0.42)]+[archp(mx,mh*0.735+0.05,0.056,0.16,0.2,8)]
        card(s.union(up).difference(unary_union(wn)),my,'#e2bd7b',0.018); card(s.buffer(-0.01),my+0.05,'#ffc766',0.006,trans=0.85,core=False); card(bal.difference(unary_union([sbox(mx-0.135+k*0.047,mh*0.70+0.035,mx-0.135+k*0.047+0.022,mh*0.70+0.075) for k in range(6)])),my-0.022,'#b9793c',0.014); card(cap,my-0.006,T,0.018); card(unary_union([sbox(mx-0.006,mh*0.90+0.22,mx+0.006,mh*0.90+0.36),crescent(mx,mh*0.90+0.385,0.034)]),my,GOLD,0.010,metal=0.7,rough=0.38,core=False)
        for i,z in enumerate(np.arange(0.62,mh*0.66,0.42)): card(sbox(mx-0.10,z,mx+0.10,z+0.075).difference(unary_union([blob(mx+k*0.05,z+0.037,0.014,n=8) for k in(-1,0,1)])),my-0.016,(T,'#a04f33')[i%2],0.010)
        lamps((mx,my+0.12,mh*0.45),1.2); lamps((mx,my+0.10,mh*0.80),0.5)
def lat(x0,z0,x1,z1,c=0.050):
    """holes of a diagonal lattice"""
    H=[]; R=sbox(x0,z0,x1,z1)
    for i in range(int((x1-x0)/c)+2):
        for j in range(int((z1-z0)/c)+2):
            for o in(0,0.5): d=Polygon([(0,-c*0.36),(c*0.36,0),(0,c*0.36),(-c*0.36,0)]); q=af.translate(d,x0+(i+o)*c,z0+(j+o)*c).intersection(R); 
            H+= [af.translate(d,x0+(i+o)*c,z0+(j+o)*c) for o in(0,0.5) if R.contains(af.translate(d,x0+(i+o)*c,z0+(j+o)*c))]
    return H
PAL=['#ffb84d','#e8452c','#3bb39a','#ffcf5a','#3f79d6','#f08a2e']
def house(x0,w,h,y,wall,wood,seed,shan=(0.52,0.44),nb=3,side=0,door_=True,fold=0.0,shift=0):
    g=np.random.default_rng(seed); x1=x0+w; cx=x0+w/2; rf=[sbox(x0+k*w/7+0.004,h,x0+k*w/7+w/7-0.03,h+0.055) for k in range(7)]; ho=[]
    if door_: dx=cx+g.uniform(-0.12,0.12)*w; ho.append(archp(dx,Z0,0.25,0.50,0.14))
    ws=[archp(x,Z0+0.30,0.11,0.21,0.1,10) for x in(x0+0.14,x1-0.14) if not door_ or abs(x-dx)>0.24]; ho+=ws
    card(sbox(x0,Z0,x1,h).union(unary_union(rf)).difference(unary_union(ho)),y,wall,0.022,fold=fold)
    br=[]                                                    # glued brick chips
    for i in range(26):
        bx_,bz=g.uniform(x0+0.05,x1-0.12),Z0+0.05+0.055*g.integers(1,int((h-Z0)/0.055)-1); q=sbox(bx_,bz,bx_+0.075,bz+0.030)
        if all(q.distance(k)>0.02 for k in ho): br.append(q)
    card(unary_union(br),y-0.017,lighten(wall,0.22) if g.random()<0.5 else '#b98247',0.006,core=False)
    if door_:
        D1=archp(dx,Z0,0.25,0.50,0.14); card(archp(dx,Z0,0.34,0.565,0.14).difference(D1),y-0.020,wood,0.012); card(D1,y+0.035,'#256a68',0.010); card(unary_union([sbox(dx-0.004,Z0,dx+0.004,Z0+0.46)]+[blob(dx+s*(0.035+0.04*k),Z0+z,0.007,n=8) for s in(-1,1) for k in(0,1) for z in(0.10,0.22,0.34)]),y+0.026,GOLD,0.005,metal=0.7,rough=0.4,core=False)
    for q in ws: b=q.bounds; card(unary_union([sbox(b[0]-0.02,b[1]-0.03,b[2]+0.02,b[1]-0.005)]),y-0.022,wood,0.014)
    # shanasheel: three stacked sheets stand proud of the wall
    zb=Z0+(h-Z0)*(1-shan[1])-0.06; zt=h-0.02; ex=0.055; a,b=x0-ex*(side<=0),x1+ex*(side>=0); W=b-a; bw=W/nb; yy=y-0.085; zr=zb+0.24*(zt-zb)+0.03; zc=zt-0.10
    sk=[blob(a+W*(i+.5)/(nb*3),zb-0.005,W/(nb*3)/2*0.98,0.035,n=18) for i in range(nb*3)]; body=sbox(a,zb,b,zt).union(unary_union(sk)); W_=[]; L_=[]
    for i in range(nb): xa,xb=a+bw*i+0.028,a+bw*(i+1)-0.028; W_.append(archp((xa+xb)/2,zr+0.03,xb-xa,zc-zr-0.045,0.14,16)); L_+=lat(xa,zb+0.045,xb,zr-0.012,0.044)
    card(body.difference(unary_union(W_+L_)),yy,wood,0.020); card(sbox(a+0.01,zb+0.02,b-0.01,zt-0.03),yy+0.066,'#8a5a34',0.010)
    for i,q in enumerate(W_):
        X0,zz0,X1,zz1=q.bounds; r=(X1-X0)/2; mx=(X0+X1)/2; zs=zz1-r*1.14; pn=[]
        card(q.buffer(0.012),yy+0.030,'#ffcf7a',0.006,trans=0.9,core=False)
        n=4
        for k in range(n):
            t0,t1=math.pi*k/n,math.pi*(k+1)/n; pn.append((Polygon([(mx,zs)]+[(mx+1.3*r*math.cos(t),zs+1.3*r*math.sin(t)) for t in np.linspace(t0,t1,8)]).buffer(-0.006).intersection(q.buffer(0.01)),PAL[(k+i*2+seed)%6]))
        for p,cc in pn: card(p,yy+0.020,cc,0.005,trans=0.88,core=False)
        mu=[sbox(X0,zs-0.008,X1,zs+0.008),sbox(mx-0.006,zz0,mx+0.006,zs),sbox(X0,(zz0+zs)/2-0.006,X1,(zz0+zs)/2+0.006)]+[LineString([(mx,zs),(mx+r*1.2*math.cos(math.pi*k/n),zs+r*1.2*math.sin(math.pi*k/n))]).buffer(0.006) for k in range(1,n)]; card(unary_union(mu).intersection(q.buffer(0.006)),yy+0.010,wood,0.008,core=False)
    card(sbox(a-0.02,zr-0.012,b+0.02,zr+0.020),yy-0.020,lighten(wood,0.20),0.014); card(sbox(a-0.02,zb+0.004,b+0.02,zb+0.034),yy-0.020,lighten(wood,0.20),0.014); cr=[blob(a-0.02+(W+0.04)*(i+.5)/(nb*3),zt+0.012,(W+0.04)/(nb*3)/2*0.96,0.036,n=16) for i in range(nb*3)]; card(sbox(a-0.035,zc+0.012,b+0.035,zt+0.012).union(unary_union(cr)).difference(unary_union([blob(a+W*(i+.5)/(nb*4),(zc+zt)/2+0.012,0.013,n=8) for i in range(nb*4)])),yy-0.028,lighten(wood,0.12),0.016)
    for s in(a+0.08,b-0.08): card(Polygon([(s-0.02,zb-0.02),(s+0.02,zb-0.02),(s+0.012,zb-0.16),(s-0.012,zb-0.16)]),y-0.045,wood,0.05)
    [lamps((q.centroid.x,yy+0.048,q.centroid.y),1.25,'#ffb85e',0.02) for q in W_]; lamps((cx,y+0.11,Z0+0.35),1.5)
    card(sbox(x0+0.02,Z0,x1-0.02,h-0.2),y+0.060,'#ffbe62',0.006,trans=0.85,core=False)
def palm(x,h,y,seed,lean=0.12,s=1.0):
    g=np.random.default_rng(seed); t=np.linspace(0,1,20); px=x+lean*t**1.7; pz=Z0+(h-Z0)*t; w=0.050*s*(1-0.35*t)+0.022*np.exp(-t*9); tr=Polygon(np.concatenate([np.stack([px-w,pz],-1),np.stack([px+w,pz],-1)[::-1]])); card(tr,y,'#8a5a34',0.022)
    card(unary_union([Polygon([(np.interp(q,t,px)-np.interp(q,t,w),Z0+(h-Z0)*q),(np.interp(q,t,px),Z0+(h-Z0)*q-0.035),(np.interp(q,t,px)+np.interp(q,t,w),Z0+(h-Z0)*q),(np.interp(q,t,px),Z0+(h-Z0)*q-0.017)]) for q in np.arange(0.06,0.97,0.075/(h-Z0))]),y-0.016,'#5f3b20',0.006,core=False)
    cx,cz=px[-1],pz[-1]; an=[200,178,155,128,100,75,48,25,2,-20]
    for i,a in enumerate(an):
        L=s*g.uniform(0.62,0.80); a=math.radians(a+g.uniform(-6,6)); n=17; u=np.linspace(0,1,n); mx=cx+L*u*math.cos(a); mz=cz+L*u*math.sin(a)-0.50*L*u**2.1*(0.9 if math.sin(a)>-0.1 else 0.35); d=np.gradient(np.stack([mx,mz],-1),axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); nn=np.stack([-d[:,1],d[:,0]],-1); up=[];dn=[]
        for k in range(n-1):
            l=0.17*s*math.sin(math.pi*min(1,(u[k]*0.92+0.08))**0.75)+0.01; p=np.array([mx[k],mz[k]]); q=np.array([mx[k+1],mz[k+1]]); up+=[p+nn[k]*0.008,p+nn[k]*l*0.95+d[k]*l*0.75]; dn+=[p-nn[k]*0.008,p-nn[k]*l*0.95+d[k]*l*0.75]
        tip=np.array([mx[-1],mz[-1]]); f=Polygon(np.concatenate([up,[tip],dn[::-1]])).buffer(0); card(f,y-0.03-0.012*(i%4)+0.02*(i%2),(GREEN,'#2f6340','#5b9156')[i%3],0.009,wave=(0.03,3.0,i),step=0.1,bev=0.0)
    for s_ in(-1,1): card(unary_union([blob(cx+s_*0.055*s+g.normal(0,0.022),cz-0.10*s-0.018*k+g.normal(0,0.01),0.017*s,n=10) for k in range(8)]),y-0.075,'#c8702a',0.02)
def wave(y,base,amp,lam,ph,col,x0=-1.62,x1=1.62,z0=Z0-0.04,foam=True,seed=0,q=True,fold=0.02):
    g=np.random.default_rng(seed); th=np.arange((x0-0.3)*2*np.pi/lam,(x1+0.3)*2*np.pi/lam,0.16); st=0.62; k=2*np.pi/lam; am=amp*(1+0.28*np.sin(th*0.37+ph)); x=th/k-st*am*np.sin(th+ph)*1.25; z=base+am*np.cos(th+ph); o=np.maximum.accumulate(x); keep=np.concatenate([[True],np.diff(o)>1e-5]); top=np.stack([x,z],-1)[keep]
    body=Polygon([(x0-0.4,z0)]+[tuple(p) for p in top]+[(x1+0.4,z0)]).buffer(0).intersection(sbox(x0,z0,x1,9)); card(body,y,col,0.016,wave=(0.035,2.0,ph),fold=fold)
    if foam:
        l=LineString(top); f=l.buffer(0.024).difference(af.translate(l,0,-0.055).buffer(0.040)).intersection(sbox(x0,0,x1,9)); card(f,y-0.020,'#dff0ea',0.010,wave=(0.035,2.0,ph),fold=fold); l2=af.translate(l,0.02,-0.115); card(l2.buffer(0.009).intersection(sbox(x0+0.05,0,x1-0.05,9)),y-0.014,lighten(col,0.45),0.006,wave=(0.035,2.0,ph),fold=fold,core=False)
    if q:
        c=np.arange(math.ceil((x0*k+ph)/(2*np.pi)),(x1*k+ph)/(2*np.pi))
        for i in c:
            X=(2*np.pi*i-ph)/k; Zc=base+amp*(1+0.28*math.sin((2*np.pi*i-ph)*0.37+ph))
            if x0+0.1<X<x1-0.1: r=amp*g.uniform(0.42,0.60); quill(X-0.01,Zc-r*0.95,r,y-0.022-abs(X)*fold,0.055,g.choice(['#e8f4ee','#bfe0dc']),2.1,math.pi/2,-1,th=0.008)
def boat_and_boy(cx=0.24,y=-0.52,s=1.20,z=0.30,rock=-3.0):
    """everything is drawn at unit size, then scaled and rocked together"""
    G=lambda g:af.translate(af.scale(af.rotate(g,rock,origin=(0,0)),s,s,origin=(0,0)),cx,z); K=lambda g,dy,c,th=0.014,**k:card(G(g),y+dy,c,th,**k); pt=lambda x,zz:(lambda q:(q.x,q.y))(G(Point(x,zz)))
    def Q(x,zz,r,dy,dep,c,t,a,d,th=0.008): X,Z=pt(x,zz); quill(X,Z,r*s,y+dy,dep,c,t,a,d,th=th)
    # back of the boat
    K(blob(0,0.335,0.60,0.105),0.13,'#3b2418'); K(blob(0,0.335,0.60,0.105).difference(blob(0,0.332,0.535,0.075)),0.115,'#8a5a33')
    # scarf tails fly behind him
    def ribbon(P_,w0,w1): p=catmull(P_,14); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); nn=np.stack([-d[:,1],d[:,0]],-1); w=np.linspace(w0,w1,len(p))[:,None]; return Polygon(np.concatenate([p+nn*w,(p-nn*w)[::-1]])).buffer(0),p,nn
    tex=f'{HERE}/tex/shmagh_card.png'
    for P_,w0,w1,dy,ph in(([(0.06,1.06),(0.26,1.16),(0.48,1.08),(0.72,1.20),(0.98,1.12)],0.055,0.092,0.070,0.3),([(0.05,1.02),(0.22,1.02),(0.40,0.91),(0.60,0.95),(0.78,0.84)],0.050,0.080,0.095,1.6)):
        r,p,nn=ribbon(P_,w0,w1); K(r,dy,RED,0.011,wave=(0.075,5.2,ph,0.0),step=0.05,tex=tex,ext='REPEAT',texbox=(cx,z,cx+0.95,z+0.95)); e=p[-1]; d=p[-1]-p[-2]; d/=np.linalg.norm(d)
        for k in np.linspace(-0.9,0.9,9): q=e+nn[-1]*w1*k; K(LineString([q,q+d*0.050+np.array([0,-0.008])]).buffer(0.0045),dy+0.075/s*math.sin(5.2*(cx+s*q[0])*1+ph)*-1.0*s*0,'#f1e4c6',0.006,core=False)
    # hair behind the head
    hc=(0.0,1.315); K(unary_union([blob(hc[0]+0.36*math.cos(a)*1.02,hc[1]+0.05+0.33*math.sin(a),0.105) for a in np.linspace(-0.45,math.pi+0.45,13)]+[blob(hc[0],hc[1]+0.05,0.36)]),0.050,'#1f1412')
    # far arm holds an oar
    oar=LineString([(0.50,0.02),(0.20,1.30)]).buffer(0.016); K(oar,0.030,'#a8713c'); K(af.rotate(af.translate(af.scale(blob(0,0,1),0.060,0.17),0.545,-0.13),13,origin=(0.545,-0.13)),0.026,'#8d5a2c')
    def sl(P_,w0,w1): r,p,nn=ribbon(P_,w0,w1); return r,p,nn
    r2,p2,n2=sl([(0.13,0.90),(0.27,0.80),(0.345,0.74)],0.075,0.070); K(r2,0.018,'#efe4cd'); 
    for k in(-0.55,0.0,0.55): K(LineString(p2+n2*0.072*k).buffer(0.0085),0.008,'#2f5d86',0.006,core=False)
    K(blob(0.345,0.735,0.056).union(blob(0.325,0.785,0.026)),0.006,'#dd9f78')
    # robe with stripes glued on
    L=[(-0.085,1.02),(-0.175,0.955),(-0.205,0.80),(-0.235,0.55),(-0.285,0.28),(-0.32,0.12)]; l=catmull(L,8); rb=Polygon(np.concatenate([l,(l*np.array([-1,1]))[::-1]])); K(rb,-0.004,'#efe4cd',0.016)
    for k in np.linspace(-0.88,0.88,9): K(LineString([(k*np.interp(zz,l[::-1,1],-l[::-1,0]),zz) for zz in np.linspace(0.13,1.0,14)]).buffer(0.0125).intersection(rb.buffer(-0.004)),-0.017,'#2f5d86',0.006,core=False)
    for k in np.linspace(-0.77,0.77,8): K(LineString([(k*np.interp(zz,l[::-1,1],-l[::-1,0]),zz) for zz in np.linspace(0.13,0.98,14)]).buffer(0.0042).intersection(rb.buffer(-0.004)),-0.016,'#8fb0c2',0.005,core=False)
    for zz in(0.80,0.70): K(blob(0,zz,0.014,n=14),-0.026,'#fbf4e4',0.008,core=False)
    # near arm lifts the lantern
    r1,p1,n1=sl([(-0.125,0.905),(-0.30,0.845),(-0.40,0.985),(-0.445,1.11)],0.078,0.066); K(r1,-0.034,'#efe4cd')
    for k in(-0.55,0.0,0.55): K(LineString(p1+n1*0.072*k).buffer(0.0085),-0.046,'#2f5d86',0.006,core=False)
    hx,hz=-0.462,1.165; K(blob(hx,hz,0.058),-0.040,'#dd9f78'); lz=hz-0.40; lx=hx-0.010
    K(LineString([(lx-0.085,lz+0.17)]+[(lx+0.085*math.cos(a),lz+0.205+0.185*math.sin(a)) for a in np.linspace(math.pi,0,16)]+[(lx+0.085,lz+0.17)]).buffer(0.0065),-0.050,'#5a3a1a',0.008,core=False)
    fb=unary_union([Polygon([(lx-0.095,lz-0.075),(lx+0.095,lz-0.075),(lx+0.075,lz-0.030),(lx-0.075,lz-0.030)]),sbox(lx-0.082,lz-0.035,lx-0.062,lz+0.165),sbox(lx+0.062,lz-0.035,lx+0.082,lz+0.165),Polygon([(lx-0.090,lz+0.155),(lx+0.090,lz+0.155),(lx+0.045,lz+0.215),(lx-0.045,lz+0.215)]),sbox(lx-0.028,lz+0.21,lx+0.028,lz+0.24),sbox(lx-0.008,lz-0.03,lx+0.008,lz+0.16)]); K(fb,-0.066,'#7a4d20',0.014); K(sbox(lx-0.070,lz-0.035,lx+0.070,lz+0.16),-0.044,'#ffcf6e',0.006,trans=0.9,core=False)
    fl=Polygon(catmull([(0,-0.028),(0.026,0.004),(0.012,0.050),(0,0.085),(-0.012,0.050),(-0.026,0.004)],8,True)); o=K(af.translate(fl,lx,lz+0.03),-0.054,'#fff0b0',0.006,core=False,mat=emis('pflame','#ffd070',26)); X,Z=pt(lx,lz+0.06); light('POINT',(X,y-0.17,Z),3.4,'#ffad4d',0.05); light('POINT',(X,y+0.02,Z),1.6,'#ffad4d',0.03)
    # wraps of the scarf
    for zz,w,h_,dy in((1.045,0.205,0.075,-0.052),(0.985,0.190,0.066,-0.068)):
        w_=Polygon(catmull([(-w,zz+0.02),(-w*0.5,zz-h_*0.75),(0,zz-h_),(w*0.5,zz-h_*0.75),(w,zz+0.02),(w*0.6,zz+h_*0.72),(0,zz+h_*0.45),(-w*0.6,zz+h_*0.72)],8,True)); K(w_,dy,RED,0.016,tex=tex,ext='REPEAT',texbox=(cx,z,cx+0.95,z+0.95))
    # face: skin disc with the drawn 2D face printed on it
    hr=0.262; hp=Polygon(catmull([(-hr*1.02,1.325),(-hr*0.99,1.21),(-hr*0.62,1.095),(0,1.058),(hr*0.62,1.095),(hr*0.99,1.21),(hr*1.02,1.325),(hr*0.72,1.50),(0,1.565),(-hr*0.72,1.50)],8,True)); ears=unary_union([blob(sg*hr*1.00,1.255,0.040,0.050) for sg in(-1,1)]); K(ears,-0.030,'#c9845d'); fp=f'{HERE}/tex/face_card.png'; hx0,hz0=pt(0,1.285)
    K(hp,-0.062,'#dd9f78',0.018,tex=fp,texbox=(hx0-hr*1.5*s,hz0-hr*1.5*s,hx0+hr*1.5*s,hz0+hr*1.5*s)); K(Polygon(catmull([(-0.026,1.225),(0,1.208),(0.026,1.225),(0.018,1.250),(-0.018,1.250)],6,True)),-0.078,'#dc9f78',0.012,core=False)
    # rolled-paper curls
    g=np.random.default_rng(8); PT=[]
    for i in range(2600):
        a=g.uniform(-0.42,math.pi+0.42); rr=math.sqrt(g.uniform(0.30,1.12)); x,zz=0.415*rr*math.cos(a),1.350+0.375*rr*math.sin(a); r=g.uniform(0.050,0.074) if i<500 else g.uniform(0.030,0.050)
        if zz<1.415+0.30*abs(x)-0.95*max(0,abs(x)-0.225)*1.9 and abs(x)<0.30: continue
        if zz<1.17: continue
        if all(math.hypot(x-q[0],zz-q[1])>(r+q[2])*0.80 for q in PT): PT.append((x,zz,r))
    for x,zz,r in PT: Q(x,zz,r,-0.066-0.02*g.random(),0.085,g.choice(['#2a1b16','#3a251c','#221511','#4a2f22']),g.uniform(2.0,2.9),g.uniform(0,6),g.choice([-1,1]),0.010)
    # front of the boat: woven strips
    top=[(0.60*math.cos(a),0.335+0.105*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,26)]; bw=Polygon(top+[tuple(p) for p in catmull([(0.60,0.335),(0.575,0.17),(0.46,0.02),(0.25,-0.06),(0,-0.08),(-0.25,-0.06),(-0.46,0.02),(-0.575,0.17),(-0.60,0.335)],6)]).buffer(0); K(bw,-0.115,'#7a4c28',0.018)
    for j,q in enumerate((0.18,0.40,0.62,0.84)):
        z0_=0.335-0.105-(0.40-0.105)*q; w_=0.60*(1-0.42*q**2.2); arc=LineString([(w_*math.cos(a),0.335-0.40*q*0.98+0.105*(1-q*0.55)*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,30)])
        for k in range(11):
            seg=arc.interpolate((k+(j%2)*0.5)/11,True); e2=arc.interpolate(min(1,(k+(j%2)*0.5+0.62)/11),True)
            K(LineString([seg,arc.interpolate(min(1,(k+(j%2)*0.5+0.31)/11),True),e2]).buffer(0.026,cap_style=2).intersection(bw.buffer(-0.006)),-0.132,('#a66c39','#c08a4e')[(k+j)%2],0.008,core=False)
    K(LineString(top).buffer(0.026),-0.140,'#4e2f1b',0.018)
def fish(cx,cz,y,s=0.42,rot=38):
    b=Polygon(catmull([(-0.52,0.0),(-0.30,0.15),(0.05,0.20),(0.36,0.13),(0.52,0.0),(0.36,-0.12),(0.05,-0.18),(-0.30,-0.11)],8,True)); ta=Polygon([(-0.46,0.03),(-0.80,0.25),(-0.70,0.0),(-0.80,-0.23),(-0.46,-0.03)]); G=lambda g:af.translate(af.rotate(af.scale(g,s,s,origin=(0,0)),rot,origin=(0,0)),cx,cz)
    card(G(ta.union(Polygon([(-0.16,0.17),(0.02,0.34),(0.24,0.17)])).union(Polygon([(-0.10,-0.15),(-0.02,-0.30),(0.12,-0.15)]))),y+0.012,'#d2543a',0.010); card(G(b),y,'#e6f0ee',0.014); sc=[LineString([(x+0.05*math.cos(a),zz+0.055*math.sin(a)) for a in np.linspace(math.pi/2,3*math.pi/2,9)]).buffer(0.010) for i,x in enumerate(np.arange(-0.34,0.26,0.085)) for zz in np.arange(-0.09,0.13,0.075)+(i%2)*0.037]; card(G(unary_union(sc).intersection(b.buffer(-0.02))),y-0.012,'#5fa9b4',0.005,core=False); card(G(blob(0.36,0.035,0.036,n=16)),y-0.013,'#fff7e6',0.006); card(G(blob(0.367,0.035,0.018,n=12)),y-0.019,'#1a1010',0.005,core=False)
def stork(cx,cz,y,s,flip=1,seed=0):
    G=lambda g:af.translate(af.scale(g,s*flip,s,origin=(0,0)),cx,cz); b=Polygon(catmull([(-0.42,0.02),(-0.10,0.12),(0.22,0.09),(0.40,0.16),(0.62,0.16),(0.66,0.10),(0.42,0.06),(0.22,-0.06),(-0.10,-0.08)],8,True)); card(G(b),y,'#f7f1e2',0.012); card(G(Polygon([(0.62,0.165),(0.98,0.10),(0.63,0.105)])),y-0.004,'#c8402c',0.009); card(G(unary_union([LineString([(-0.36,0.0),(-0.78,-0.05)]).buffer(0.014),LineString([(-0.34,-0.03),(-0.76,-0.11)]).buffer(0.014)])),y+0.004,'#c8402c',0.008,core=False); card(G(blob(0.59,0.135,0.014,n=10)),y-0.010,'#1a1010',0.005,core=False)
    for dy,rx,c in((-0.015,0.50,'#fbf6ea'),(0.015,-0.42,'#e9e2d0')):
        w=Polygon(catmull([(0.20,0.02),(0.16,0.36),(-0.04,0.78),(-0.22,0.98),(-0.30,0.86),(-0.34,0.66),(-0.32,0.45),(-0.26,0.22),(-0.18,0.02)],8,True)); bl=w.intersection(Polygon([(-0.6,1.1),(0.3,1.1),(0.06,0.64),(-0.16,0.36),(-0.19,0.0),(-0.6,0)])); L_=lambda g:af.scale(g,s*flip,s,origin=(0,0)); card(L_(w),y+dy,c,0.010,rotx=rx,at=(cx,cz+0.02*s)); 
        for q,co,d2 in((w,None,0),(bl,'#231c22',-0.010)):
            if co: card(L_(q),y+dy+d2,co,0.006,rotx=rx,core=False,at=(cx,cz+0.02*s))
    thread((cx,y,cz+0.05*s),(cx,y,7.5))
# ---------------- the book and the desk
def page_png(p):
    W,H=2000,1500; F_=f'{HERE}/fonts/'; s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eedfbd"/>'; g=np.random.default_rng(1)
    for i in range(60): s+=f'<circle cx="{g.uniform(0,W):.0f}" cy="{g.uniform(0,H):.0f}" r="{g.uniform(20,170):.0f}" fill="#b98d4a" opacity="{g.uniform(.015,.05):.3f}"/>'
    LN=['كان يا ما كان، في قديم الزمان، ولد من بغداد','ما يخاف من الظلمة، لأن فانوسه ما ينطفي.','كل ليلة يصعد گفته الصغيرة ويمشي ويّا دجلة،','يعدّ الشبابيك المضوية وحدة وحدة،','ويسمع من كل شباك حچاية.','وبليلة من الليالي، شاف ضوه غريب','نازل من ورا القبة الزرگة…','رفع فانوسه، وشد يشماغه، وگال:','«هالحچاية ما محد حچاها گبلي.»','ومن هنا تبدي قصتنا.']
    for side in(0,1):
        x0=60+side*1000; x1=x0+880; s+=f'<rect x="{x0}" y="60" width="880" height="{H-120}" fill="none" stroke="#9c2f2a" stroke-width="7"/><rect x="{x0+18}" y="78" width="844" height="{H-156}" fill="none" stroke="#c9973c" stroke-width="12"/><rect x="{x0+36}" y="96" width="808" height="{H-192}" fill="none" stroke="#1f6d70" stroke-width="4"/>'
        for cx,cy in((x0+27,87),(x1-27,87),(x0+27,H-87),(x1-27,H-87)): s+=f'<g transform="translate({cx} {cy})"><rect x="-34" y="-34" width="68" height="68" fill="#1f6d70" stroke="#c9973c" stroke-width="5"/><rect x="-34" y="-34" width="68" height="68" fill="none" stroke="#c9973c" stroke-width="5" transform="rotate(45)"/><circle r="13" fill="#c9973c"/></g>'
        mx=(x0+x1)/2
        for k,t in enumerate(LN if side else LN[::-1][:0]+LN[4:]+LN[:4]): d,w=ar.path(t,x1-86,250+k*118,font=F_+'Amiri-Regular.ttf',size=64,anchor='end'); s+=f'<path d="{d}" fill="#2b1a12"/>'
    cairosvg.svg2png((s+'</svg>').encode(),write_to=p,output_width=2400)
def book():
    X,Y0,Y1=1.86,-1.62,1.62; p=f'{HERE}/tex/page.png'; page_png(p); pm=paper('#eedfbd',0.12,tex=p,name='page'); sm=pbr('stack','#dcc9a0',0.85); n,l=nodes(sm); tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); mm=n.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=1500; si=n.new('ShaderNodeMath'); si.operation='SINE'; mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[3].default_value=0.55; mr.inputs[4].default_value=1.05; vm=n.new('ShaderNodeVectorMath'); vm.operation='SCALE'; vm.inputs[0].default_value=srgb('#e2d0a8')[:3]; l.new(tc.outputs['Object'],sx.inputs[0]); l.new(sx.outputs[2],mm.inputs[0]); l.new(mm.outputs[0],si.inputs[0]); l.new(si.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],vm.inputs['Scale']); l.new(vm.outputs[0],P(sm).inputs['Base Color'])
    zp=lambda x:0.075+0.085*np.exp(-((np.abs(x)-0.42)/0.62)**2)-0.075*np.exp(-(np.abs(x)/0.085)**2)
    xs=np.linspace(-X,X,161); G=np.stack([np.stack([xs,np.full(161,y),zp(xs)],-1) for y in np.linspace(Y0,Y1,20)],1); o=surf('page',G,pm); uv=np.stack(np.meshgrid(np.linspace(0,1,161),np.linspace(0,1,20),indexing='ij'),-1).reshape(-1,2); idx=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',idx); o.data.uv_layers['uv'].data.foreach_set('uv',uv[idx].reshape(-1).astype(np.float32))
    for y in(Y0,Y1): surf('front',np.stack([np.stack([xs,np.full(161,y+(0.012 if y<0 else -0.012)*(1-q)),zp(xs)*q+0.02*(1-q)],-1) for q in np.linspace(0,1,6)],1),sm)
    for x in(-X,X): ys=np.linspace(Y0,Y1,10); surf('side',np.stack([np.stack([np.full(10,x-0.02*np.sign(x)*(1-q)),ys,np.full(10,zp(x)*q+0.02*(1-q))],-1) for q in np.linspace(0,1,6)],1),sm)
    # loose top leaves, slightly lifted
    lm=texset('leather','brown_leather',2.2,tint='#c4574a',coat=0.25,coatr=0.3)
    for s in(-1,1): box('board',(X+0.10,Y1-Y0+0.20,0.035),lm,0.012,3,(s*(X+0.10)/2,0,0.012)); 
    for s in(-1,1):
        for t in(-1,1): c=mesh('corner',[(s*(X+0.105),t*(Y1+0.105),0.034),(s*(X-0.19),t*(Y1+0.105),0.034),(s*(X+0.105),t*(Y1-0.19),0.034)],[(0,1,2)],pbr('brassc','#c98f3a',0.3,metal=1.0,bump=(30,0.3,0.004,4)),smooth=False); solid(c,0.012,0)
    # printed river
    x=np.linspace(-1.35,1.35,40); up=np.stack([x,0.15+0.05*np.sin(x*4)],-1); lo=np.stack([x*0.92,np.full(40,Y0+0.02)],-1)[::-1]; r=Polygon(np.concatenate([up,lo])); cu=card(r,0,'#1d6a7c',0.006,core=False,jit=0); me=cu.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); D.objects.remove(cu)
    xs2=np.linspace(-1.30,1.30,90); G=np.stack([np.stack([xs2*(1-0.03*np.sin(y*7)),np.full(90,y),zp(xs2)+0.006],-1) for y in np.linspace(Y0-0.004,0.2,24)],1); surf('river',G,paper('#1b6274',0.05))
    # paper streams run over the edge of the book and curl up on the desk
    g=np.random.default_rng(5); cols=['#1b6274','#2a8a93','#5fb3b0','#123f58','#8fd0c6','#2a8a93','#1b6274','#dff0ea','#123f58','#5fb3b0']
    for i,xx in enumerate(np.linspace(-1.12,1.12,10)):
        xx+=g.uniform(-0.05,0.05); w=g.uniform(0.055,0.105); e=g.uniform(0.10,0.55); z0=float(zp(xx)); pth=catmull([(xx,-1.10,z0+0.014),(xx+0.01,-1.45,z0+0.030),(xx+0.02,-1.70,z0-0.005),(xx+0.03,-1.84,0.055),(xx+0.05,-2.02,0.018),(xx+0.09*g.normal(),-2.10-e,0.016)],10); a=np.linspace(-math.pi/2,math.pi*2.7,46); q=0.085*g.uniform(0.75,1.15)*(1-0.17*(a+math.pi/2)/math.pi); E_=pth[-1]; cur=np.stack([np.full(46,E_[0]),E_[1]-q*np.cos(a),E_[2]+q[0]+q*np.sin(a)],-1); cur=cur-cur[0]+E_; pth=np.concatenate([pth,cur[1:]]); o=surf('stream',np.stack([pth+np.array([k*w,0,0]) for k in(-1,-0.5,0,0.5,1)],1),paper(cols[i],0.15)); solid(o,0.007)
def tea(x,y,s=1.0,steam=True):
    gl=pbr('glass','#ffffff',0.0,trans=1,ior=1.45,spec=0.5); pr=[(0.0001,0.030),(0.12,0.030),(0.150,0.05),(0.172,0.12),(0.168,0.22),(0.140,0.34),(0.122,0.44),(0.132,0.54),(0.162,0.66),(0.178,0.74)]; ot=[(0.0001,0.0),(0.125,0.0),(0.150,0.012),(0.184,0.10),(0.182,0.22),(0.154,0.34),(0.136,0.44),(0.146,0.54),(0.175,0.66),(0.190,0.745)]; pi,po=catmull(pr,6),catmull(ot,6); g=lathe('istikan',np.concatenate([po,pi[::-1]]),gl,72,loc=(x,y,0.055)); t=[p for p in pi if p[1]<0.60]; tm=pbr('teal','#8a1f05',0.02,trans=1,ior=1.33); n,l=nodes(tm); P(tm).inputs['Base Color'].default_value=srgb('#d87a34'); P(tm).inputs['Emission Color'].default_value=srgb('#8a3208'); P(tm).inputs['Emission Strength'].default_value=0.13; t=[(max(r-0.0015,1e-4),z+0.001) for r,z in t]; tt=lathe('tea',np.array(t+[(0.0001,t[-1][1]+0.0005)]),tm,64,loc=(x,y,0.055))
    por=pbr('porc','#fbf7ee',0.12,coat=1,coatr=0.05); sa=lathe('saucer',catmull([(0.0001,0.022),(0.14,0.022),(0.16,0.030),(0.27,0.062),(0.345,0.092),(0.352,0.090),(0.28,0.048),(0.17,0.006),(0.15,0.0),(0.0001,0.0)],5),por,80,loc=(x,y,0.004))
    r_=pbr('redp','#b3202a',0.2,coat=1); go=pbr('goldp','#d9a441',0.25,metal=1)
    for i in range(18): a=i*2*math.pi/18; o=sphere('dot',0.021,r_ if i%2 else go,(x+0.285*math.cos(a),y+0.285*math.sin(a),0.071),12); o.scale=(1,1,0.28); o.rotation_euler=(0,-0.30,a)
    for q in(g,tt,sa): q.scale=(s,)*3
    sp=[tube('stem',catmull([(x+0.16,y-0.22,0.075),(x+0.32,y-0.30,0.115),(x+0.52,y-0.38,0.060)],10),0.0105,go,10,sx=0.5)]; b=sphere('bowl',0.050,go,(x+0.10,y-0.19,0.072),20); b.scale=(1.25,0.8,0.35); b.rotation_euler=(0,0,-0.4)
    cube=box('sugar',(0.085,0.085,0.075),pbr('sugar','#fffaf0',0.9,sss=0.5,sssc=0.03,bump=(120,0.7,0.006,3)),0.008,2,(x-0.245,y-0.10,0.095)); cube.rotation_euler=(0.05,0.03,0.5)
def scissors(x,y,rot):
    st=pbr('steel','#c9ced2',0.22,metal=1.0,bump=(160,0.08,0.002,2)); ha=pbr('handle','#b3202a',0.35,coat=0.6); e=empty('sc',(x,y,0.03),(0,0,rot)); K=[]
    for s,a in((1,0.16),(-1,-0.16)):
        bl=Polygon([(-0.028,0),(0.030,0),(0.026,0.55),(0.0,0.98),(-0.012,0.98),(-0.028,0.45)]); o=fan2d('bl',list(af.rotate(af.scale(bl,s,1,origin=(0,0)),math.degrees(a),origin=(0,0)).exterior.coords)[:-1],st,0.014,0.003); o.location=(0,0,0.008*s); K.append(o)
        c=np.array([0.17*-math.sin(a)*-1*s*0+(-s*0.155),-0.42]); K.append(tube('ring',[(c[0]+0.105*math.cos(t),c[1]+0.145*math.sin(t),0.008*s) for t in np.linspace(0,2*math.pi,36)],0.026,ha,12,cap=False)); K.append(tube('sh',catmull([(0.0,0.02,0.008*s),(-s*0.03,-0.14,0.008*s),(-s*0.085,-0.30,0.008*s)],8),0.028,ha,12,sx=0.8))
    K.append(lathe('piv',[(1e-4,0.03),(0.022,0.03),(0.026,0.024),(0.026,0)],st,24)); parent(K,e)
def desk():
    o=mesh('desk',[(-9,-7,0),(9,-7,0),(9,7,0),(-9,7,0)],[(0,1,2,3)],texset('deskm','wood_table_worn',1,tint='#c98a62',coat=0.12,coatr=0.35),uv=[(0,0),(3.2,0),(3.2,2.5),(0,2.5)],smooth=False); tea(1.27,-2.52,1.16); scissors(-1.42,-2.45,math.radians(-52))
    g=np.random.default_rng(3)
    for i in range(26):                                  # off-cuts
        x,y=g.uniform(-1.9,1.0),g.uniform(-3.2,-1.95); c=g.choice([RED,T,GOLD,CREAM,NIGHT,TERRA,'#5fb3b0']); k=g.integers(3)
        if k==0: q=star8(0,0,g.uniform(0.03,0.055))
        elif k==1: q=Polygon([(0,0),(g.uniform(.05,.12),g.uniform(-.02,.03)),(g.uniform(.02,.07),g.uniform(.05,.10))])
        else: q=sbox(-0.09,-0.010,0.09,0.012)
        o=card(q,0,c,0.007,core=False); o.matrix_world=Matrix.Translation((x,y,0.008))@Euler((g.normal(0,0.10),g.normal(0,0.10),g.uniform(0,6.28))).to_matrix().to_4x4()
    e,new=gltf('stationery_supplies',4.6,(-1.75,-3.05,0.0),(0,0,0.0))
    for o in new:
        if o.type=='MESH' and not any(k in o.name for k in('pencil_old','pencil_new_a')): D.objects.remove(o)
def bokeh():
    g=np.random.default_rng(14); cs=['#ffb45a','#ffd08a','#ff9340','#ffe2b0','#7fd0d8','#ffb45a']
    for i in range(74):
        o=sphere('bk',g.uniform(0.045,0.085),emis(f'bk{i}',cs[g.integers(6)],g.uniform(6,20)),(g.uniform(-5.5,5.5),g.uniform(9,15),g.uniform(-0.2,8.5)),12); o.visible_diffuse=False; o.visible_glossy=False
    m=pbr('wallb','#33261f',0.9); mesh('wallb',[(-14,17,-4),(14,17,-4),(14,17,13),(-14,17,13)],[(0,1,2,3)],m,smooth=False)
    for i in range(24): x=-6+i*0.52; h=g.uniform(1.1,1.7); box('bkbook',(0.42,1.0,h),pbr(f'bb{i}',g.choice(['#6b2a1c','#1f4a4e','#a8743a','#2b3558','#7d5a35']),0.7),0.03,2,(x,13.5,1.2+h/2+(0 if i%2 else 0.0)))
    box('shelf',(16,1.4,0.16),pbr('shelf','#4a2a17',0.6),0.02,2,(0,13.5,1.1)); light('AREA',(-4,11,8),420,'#ff9a4a',3,(-1,14,2)); light('AREA',(5,11,6),200,'#4f86c8',3,(4,15,3))
def prep_tex():
    import cv2
    t=cv2.imread(f'{HERE}/tex/shmagh.png'); cv2.imwrite(f'{HERE}/tex/shmagh_card.png',cv2.resize(t,(512,512),interpolation=cv2.INTER_AREA)[:,:]); face.EXPR['paper']=dict(gx=0.10,gy=-0.30,mouth='smile',brows=(-4,4),browy=-14,eh=136,ew=108); face.png('paper',f'{HERE}/tex/_f.png',1400); f=cv2.imread(f'{HERE}/tex/_f.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; h=f.shape[0]
    k=0.32*1.5; a=int(h*(0.5-k)); b=int(h*(0.5+k)); f=f[a:b,a:b]; c=np.array([0x78,0x9f,0xdd],np.float32)/255; o=c*(1-f[...,3:])+f[...,:3]*f[...,3:]; cv2.imwrite(f'{HERE}/tex/face_card.png',(o*255).astype(np.uint8))
def build(only=None):
    prep_tex(); q=only or 'all'; A=lambda k:q=='all' or k in q
    if A('sky'): sky(); moon()
    if A('cloud'): cloud(-0.80,4.02,0.74,0.72,'#8fa3c4',3); cloud(0.98,3.22,0.74,0.66,'#a9b7cf',4); cloud(-0.22,4.66,0.46,0.80,'#7f93b8',6)
    if A('city'):
        skyline(); mosque(); house(-1.52,0.88,2.18,0.20,TERRA,WOOD,3,nb=3); house(0.70,0.84,1.92,0.16,'#d3a15d','#85492a',7,nb=3); house(1.18,0.46,1.52,-0.02,ROSE,'#96602f',5,nb=2,door_=False); house(-1.60,0.42,1.40,-0.02,'#c9975a','#7a4629',9,nb=2,door_=False)
        palm(-0.58,1.52,0.02,2,-0.08,0.66); palm(1.12,2.66,0.36,5,0.14,0.80); palm(-1.14,2.92,0.40,8,-0.12,0.72)
        st=[sbox(-1.62,Z0-0.02,1.62,0.40)]; bk=[sbox(x+(0.07 if j%2 else 0),0.19+j*0.052,x+0.115+(0.07 if j%2 else 0),0.19+j*0.052+0.036) for j in range(4) for x in np.arange(-1.6,1.55,0.145)]; card(unary_union(st),-0.14,'#8d6a43',0.02,fold=0.02); card(unary_union(bk).intersection(sbox(-1.6,0,1.6,0.40)),-0.157,'#b08a58',0.007,fold=0.02,core=False)
    if A('water'):
        wave(-0.28,0.46,0.055,0.50,0.4,'#2a8a93',seed=1); wave(-0.44,0.40,0.070,0.62,2.0,'#1b6f80',seed=2,q=False); wave(-0.80,0.36,0.085,0.70,1.1,'#185a70',seed=3); wave(-1.00,0.28,0.070,0.55,3.0,'#2f97a0',seed=4,x0=-1.5,x1=1.5); wave(-1.20,0.215,0.060,0.62,0.2,'#123f58',seed=5,x0=-1.42,x1=1.42)
        fish(1.13,0.86,-0.74,0.42,40); card(unary_union([blob(0.96+a,0.60+b,r,n=12) for a,b,r in((0,0,0.018),(0.07,-0.05,0.012),(-0.05,0.07,0.013),(0.30,-0.02,0.015),(0.36,0.06,0.010))]),-0.76,'#dff0ea',0.01,core=False)
    if A('hero'): boat_and_boy()
    if A('birds'): stork(-0.98,3.42,0.20,0.40,1); stork(0.10,2.72,0.30,0.30,-1)
    if A('book'): book(); desk()
    if A('bokeh'): bokeh()
def lights():
    world('photo_studio_loft_hall',arg('w',0.30),rot=60,tint='#c9d6ff'); light('AREA',(-4.4,-5.4,7.8),arg('key',1250),'#ffecd2',1.0,(0,-0.3,1.5)); light('AREA',(5.4,-3.6,5.0),arg('fill',190),'#9dbbff',2.6,(0,0,1.7)); light('AREA',(2.6,4.6,7.2),arg('rim',330),'#b5ccff',1.6,(0,0.4,2.6)); light('AREA',(0.4,-7.5,2.6),arg('front',125),'#fff0dc',2.6,(0,0,1.7)); lamps((0,0.0,0.30),1.2,'#6fe0e0',0.1); light('SPOT',(0.15,-4.6,2.3),58,'#ffe0bd',0.35,(0.25,-0.6,1.80),spot=9,blend=0.9)
def cam(f=None): return camera((0.62,-11.4,5.5),(0.0,0.0,2.22),58,fstop=f or arg('f',0.42),focus=(0.02,-0.55,1.7))
if __name__=='__main__':
    reset(); t=time.time(); build(arg('only') or None); print('built',round(time.time()-t,1),len(D.objects)); lights(); cam(); setup(arg('W',405),arg('H',720),arg('spp',20),bounces=5); bpy.context.scene.render.film_transparent=False; render_exr(arg('out','out/b.exr'))
