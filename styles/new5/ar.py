"""Arabic text with correct joining -> outlines (for signs, printed pages and 3D letters)"""
import uharfbuzz as hb, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import RecordingPen, DecomposingRecordingPen
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'; _c={}
def _font(f):
    if f not in _c:
        p=FD+f if not f.startswith('/') else f; b=hb.Blob.from_file_path(p); face=hb.Face(b); _c[f]=(hb.Font(face),TTFont(p),face.upem)
    return _c[f]
def shape(text,font='cairo800.ttf',size=100,direction='rtl'):
    hf,tf,upm=_font(font); bf=hb.Buffer(); bf.add_str(text); bf.guess_segment_properties(); bf.direction=direction; hb.shape(hf,bf,{'kern':True,'liga':True})
    gs=tf.getGlyphSet(); k=size/upm; x=0; out=[]
    for i,p in zip(bf.glyph_infos,bf.glyph_positions): out.append((tf.getGlyphName(i.codepoint),x+p.x_offset,p.y_offset)); x+=p.x_advance
    return gs,out,k,x*k
def path(text,x=0,y=0,font='cairo800.ttf',size=100,anchor='middle'):
    """svg path data, y down, baseline at y"""
    gs,gl,k,w=shape(text,font,size); ox=x-(w/2 if anchor=='middle' else (w if anchor=='end' else 0)); pen=SVGPathPen(gs,lambda v:f'{v:.2f}')
    for n,gx,gy in gl: gs[n].draw(TransformPen(pen,(k,0,0,-k,ox+gx*k,y-gy*k)))
    return pen.getCommands(),w
def polys(text,font='cairo800.ttf',size=1.0,anchor='middle',n=8):
    """list of (outer, [holes]) in x right / y up units"""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    gs,gl,k,w=shape(text,font,size); ox=-(w/2 if anchor=='middle' else 0); cs=[]
    for nme,gx,gy in gl:
        pen=DecomposingRecordingPen(gs); gs[nme].draw(TransformPen(pen,(k,0,0,k,ox+gx*k,gy*k))); cur=[]
        from fontTools.pens.basePen import decomposeQuadraticSegment
        for op,a in pen.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='curveTo':
                p0,p1,p2,p3=cur[-1],*a
                for j in range(1,n+1): t=j/n; cur.append(tuple((1-t)**3*p0[q]+3*(1-t)**2*t*p1[q]+3*(1-t)*t*t*p2[q]+t**3*p3[q] for q in(0,1)))
            elif op=='qCurveTo':
                for c,e in decomposeQuadraticSegment(a):
                    p0=cur[-1]
                    for j in range(1,n+1): t=j/n; cur.append(tuple((1-t)**2*p0[q]+2*(1-t)*t*c[q]+t*t*e[q] for q in(0,1)))
            elif op in('closePath','endPath') and len(cur)>2: cs.append(cur); cur=[]
    # even-odd by signed area: same-winding glyph parts are merged, opposite ones are holes
    P=[Polygon(c).buffer(0) for c in cs]; A=[sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c))) for c in cs]
    sg=1 if sum(A)>0 else -1; g=unary_union([p for p,a in zip(P,A) if a*sg>0]).difference(unary_union([p for p,a in zip(P,A) if a*sg<0]))
    gs_=[g] if g.geom_type=='Polygon' else list(g.geoms); return [(list(q.exterior.coords)[:-1],[list(i.coords)[:-1] for i in q.interiors]) for q in gs_ if q.area>1e-7],w
