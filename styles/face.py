"""The hero's drawn 2D face. 1000x1000 = the front half of the head, 180 x 180 degrees (equirect)."""
import cairosvg, sys, os
INK='#1b1012'
def eye(cx,cy,w,h,gx,gy,lid=0.0,iris='#7a4a22',flip=1,open_=1.0):
    r=w*0.33; ix=cx+gx*w*0.24; iy=cy+gy*h*0.20; cid=f'c{int(cx)}{int(cy)}'
    top=cy-h/2+lid*h
    shape=f'M{cx-w/2},{cy+h*0.06} C{cx-w/2},{cy-h*0.42} {cx-w*0.30},{cy-h/2} {cx},{cy-h/2} C{cx+w*0.30},{cy-h/2} {cx+w/2},{cy-h*0.42} {cx+w/2},{cy+h*0.06} C{cx+w/2},{cy+h*0.40} {cx+w*0.28},{cy+h/2} {cx},{cy+h/2} C{cx-w*0.28},{cy+h/2} {cx-w/2},{cy+h*0.40} {cx-w/2},{cy+h*0.06}Z'
    o=f'<clipPath id="{cid}"><path d="{shape}"/></clipPath><path d="{shape}" fill="#fffaf0"/><g clip-path="url(#{cid})">'
    o+=f'<ellipse cx="{cx}" cy="{cy-h*0.62}" rx="{w*0.75}" ry="{h*0.34}" fill="#8e7f95" opacity=".45"/>'
    o+=f'<circle cx="{ix}" cy="{iy}" r="{r*1.0}" fill="{INK}"/><circle cx="{ix}" cy="{iy}" r="{r*0.88}" fill="{iris}"/><ellipse cx="{ix}" cy="{iy+r*0.42}" rx="{r*0.62}" ry="{r*0.38}" fill="#d08a3c" opacity=".85"/><circle cx="{ix}" cy="{iy}" r="{r*0.50}" fill="#0d0708"/>'
    o+=f'<ellipse cx="{ix-r*0.34}" cy="{iy-r*0.42}" rx="{r*0.30}" ry="{r*0.34}" fill="#fff"/><circle cx="{ix+r*0.40}" cy="{iy+r*0.36}" r="{r*0.13}" fill="#fff" opacity=".9"/>'
    if lid>0: o+=f'<path d="M{cx-w},{cy-h} H{cx+w} V{top-h*0.05} Q{cx},{top+h*0.09} {cx-w},{top-h*0.05}Z" fill="#cf8d66"/><path d="M{cx-w*0.56},{top-h*0.035} Q{cx},{top+h*0.075} {cx+w*0.56},{top-h*0.035}" stroke="{INK}" stroke-width="13" fill="none" stroke-linecap="round"/>'
    o+='</g>'
    # lashes: heavy upper line that tapers, light lower line
    o+=f'<path d="M{cx-w/2-4*1},{cy+h*0.10} C{cx-w/2-3},{cy-h*0.46} {cx-w*0.31},{cy-h/2-5} {cx},{cy-h/2-5} C{cx+w*0.31},{cy-h/2-5} {cx+w/2+3},{cy-h*0.46} {cx+w/2+4},{cy+h*0.10} C{cx+w/2-5},{cy-h*0.36} {cx+w*0.27},{cy-h/2+9} {cx},{cy-h/2+9} C{cx-w*0.27},{cy-h/2+9} {cx-w/2+5},{cy-h*0.36} {cx-w/2-4},{cy+h*0.10}Z" fill="{INK}"/>'
    s=flip; ex=cx+s*w/2
    o+=f'<path d="M{ex-s*9},{cy-h*0.27} L{ex+s*13},{cy-h*0.20} L{ex-s*1},{cy-h*0.05}Z" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    o+=f'<path d="M{cx-w*0.30},{cy+h/2-1} Q{cx},{cy+h/2+7} {cx+w*0.30},{cy+h/2-1}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".75"/>'
    return o
def brow(cx,cy,w,ang,th=27,flip=1,arch=10):
    return f'<g transform="rotate({ang} {cx} {cy})"><path d="M{cx-flip*w/2},{cy+4} Q{cx-flip*w*0.05},{cy-arch-th} {cx+flip*w/2},{cy+2} Q{cx},{cy-arch+th*0.25} {cx-flip*w/2},{cy+4+th*0.55}Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>'
MOUTHS={
 'flat':'<path d="M470,658 Q500,664 530,656" stroke="#5a1f1c" stroke-width="8.5" fill="none" stroke-linecap="round"/>',
 'oh':'<path d="M484,652 Q500,642 516,652 Q523,676 500,680 Q477,676 484,652Z" fill="#4a1214" stroke="#1b1012" stroke-width="6"/>',
 'yelp':'<path d="M462,646 Q500,624 538,646 Q556,706 500,716 Q444,706 462,646Z" fill="#4a1214" stroke="#1b1012" stroke-width="6.5"/><path d="M476,650 Q500,638 524,650 L520,660 Q500,652 480,660Z" fill="#fffaf0"/><path d="M474,698 Q500,674 526,698 Q516,710 500,710 Q484,710 474,698Z" fill="#d6605a"/>',
 'wobble':'<path d="M456,666 Q468,652 480,663 T504,662 T528,663 T546,656" stroke="#5a1f1c" stroke-width="8.5" fill="none" stroke-linecap="round"/>',
 'uneasy':'<path d="M462,664 Q481,651 497,661 T534,657" stroke="#5a1f1c" stroke-width="8.5" fill="none" stroke-linecap="round"/><path d="M486,682 Q500,688 513,681" stroke="#b9694d" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>',
 'gasp':'<path d="M476,652 Q500,634 524,652 Q532,692 500,698 Q468,692 476,652Z" fill="#4a1214" stroke="#1b1012" stroke-width="6"/><path d="M484,684 Q500,668 516,684 Q510,694 500,694 Q490,694 484,684Z" fill="#d6605a"/>',
 'grin':'<path d="M424,628 Q500,660 580,622 Q574,716 502,722 Q432,716 424,628Z" fill="#4a1214" stroke="#1b1012" stroke-width="7" stroke-linejoin="round"/><path d="M432,634 Q500,662 573,628 Q572,650 566,656 Q500,680 440,660 Q434,650 432,634Z" fill="#fffaf0"/><path d="M462,706 Q500,676 542,704 Q524,718 502,718 Q478,717 462,706Z" fill="#d6605a"/>',
 'smile':'<path d="M448,648 Q500,684 552,644" stroke="#5a1f1c" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M441,641 q6,8 11,9 M559,637 q-5,8 -11,9" stroke="#5a1f1c" stroke-width="7" fill="none" stroke-linecap="round"/>',
}
def face_svg(gx=0.8,gy=-0.05,mouth='uneasy',brows=(-13,13),browy=0,eh=128,ew=104,lid=0,blush=1.0):
    ey=520; L,R=412,588
    s='<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000"><defs><radialGradient id="bl"><stop offset="0" stop-color="#e2563f" stop-opacity=".55"/><stop offset=".55" stop-color="#e2563f" stop-opacity=".26"/><stop offset="1" stop-color="#e2563f" stop-opacity="0"/></radialGradient></defs>'
    s+=f'<g opacity="{blush}"><ellipse cx="352" cy="622" rx="70" ry="48" fill="url(#bl)"/><ellipse cx="648" cy="622" rx="70" ry="48" fill="url(#bl)"/></g>'
    for x in (330,352,374): s+=f'<path d="M{x-5},{630} l10,-15" stroke="#a8412f" stroke-width="4.5" stroke-linecap="round" opacity=".55"/><path d="M{1000-x-5},{630} l10,-15" stroke="#a8412f" stroke-width="4.5" stroke-linecap="round" opacity=".55"/>'
    s+=eye(L,ey,ew,eh,gx,gy,lid,flip=-1)+eye(R,ey,ew,eh,gx,gy,lid,flip=1)
    s+=brow(L-4,ey-eh/2-44+browy,104,brows[0],flip=-1)+brow(R+4,ey-eh/2-44+browy,104,brows[1],flip=1)
    s+=MOUTHS[mouth]+'</svg>'
    return s
EXPR={'uneasy':dict(gx=0.95,gy=-0.02,mouth='uneasy',brows=(-25,25),browy=-6,eh=136,ew=106),
 'thrill':dict(gx=0.12,gy=0.10,mouth='grin',brows=(-7,7),browy=-20,eh=138,ew=108),
 'wonder':dict(gx=0.35,gy=-0.5,mouth='gasp',brows=(-14,14),browy=-18,eh=138,ew=106),
 'calm':dict(gx=0.0,gy=0,mouth='smile',brows=(2,-2),browy=0)}
def png(expr,path,size=2048):
    cairosvg.svg2png(face_svg(**(EXPR[expr] if isinstance(expr,str) else expr)).encode(),write_to=path,output_width=size,output_height=size)
if __name__=='__main__':
    for e in EXPR: png(e,f'tex/face_{e}.png')
    from PIL import Image
    o=Image.new('RGB',(1600,400),'#d79a70')
    for i,e in enumerate(EXPR): im=Image.open(f'tex/face_{e}.png').resize((400,400)); o.paste(im,(i*400,0),im)
    o.save('out/_faces.jpg')
