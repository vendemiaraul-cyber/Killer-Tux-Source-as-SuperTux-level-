# Killer Tux, redrawn from Cenek Strichel's film: brown headband, black mask, crossed straps, two swords
import cairocffi as C, math, numpy as np
from PIL import Image
INK=(.07,.07,.10); BODY=((.36,.38,.46),(.17,.18,.24)); STRAP=(.52,.38,.25); STRAP_D=(.33,.23,.15); YEL=((.98,.84,.22),(.80,.58,.08))
def surf(w,h): s=C.ImageSurface(C.FORMAT_ARGB32,w,h); return s,C.Context(s)
def img(s): a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(s.get_height(),s.get_width(),4).astype(np.float32); al=a[:,:,3:]; c=np.where(al>0,a[:,:,:3]*255/np.maximum(al,1),0); return Image.fromarray(np.dstack([c[:,:,2],c[:,:,1],c[:,:,0],al[:,:,0]]).clip(0,255).astype(np.uint8),'RGBA')
def lin(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgb(p,*q) for p,q in st]; return g
def ink(c,w=2.2,col=INK): c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def path(c,pts,close=True):   # smooth closed line through points
    n=len(pts); c.move_to(*pts[0])
    for i in range(n if close else n-1):
        g=lambda k: pts[k%n] if close else pts[max(0,min(n-1,k))]
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    if close: c.close_path()
def foot(c,x,y,a=0):
    c.save(); c.translate(x,y); c.rotate(a); path(c,[(-10,-7),(2,-12),(13,-9),(22,-5),(21,0),(4,0),(-10,0)]); c.set_source(lin(0,-12,0,0,(0,YEL[0]),(1,YEL[1]))); c.fill_preserve(); ink(c,2); 
    for k in(9,14): c.move_to(k,-3); c.line_to(k+2,-.5)
    ink(c,1.3); c.restore()
def sword(c,x,y,a,L=58):
    c.save(); c.translate(x,y); c.rotate(a); c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(0,0); c.line_to(0,-L*.62); ink(c,5.4); c.move_to(0,0); c.line_to(0,-L*.62); c.set_source_rgb(.30,.24,.22); c.set_line_width(3); c.stroke()
    c.move_to(-5,-L*.62); c.line_to(5,-L*.62); ink(c,5); c.move_to(-4.4,-L*.62); c.line_to(4.4,-L*.62); c.set_source_rgb(.80,.74,.52); c.set_line_width(2.4); c.stroke()
    c.move_to(0,-L*.66); c.line_to(0,-L); ink(c,6.4); c.move_to(0,-L*.66); c.line_to(0,-L); c.set_source_rgb(.62,.58,.52); c.set_line_width(4); c.stroke()
    for k in range(4): yy=-L*(.70+k*.08); c.move_to(-2,yy); c.line_to(2,yy-2)
    c.set_source_rgb(.18,.15,.16); c.set_line_width(1.3); c.stroke(); c.restore()
def wing(c,x,y,a,front=True,L=36):
    """a: degrees, 0 hangs down, 90 points forward (right), -90 back"""
    c.save(); c.translate(x,y); c.rotate(math.radians(-a)); path(c,[(-6,-4),(5,-5),(9,8),(7,L*.62),(1,L),(-5,L*.72),(-8,10)]); d=1 if front else .72
    c.set_source(lin(-8,0,9,0,(0,tuple(v*d for v in BODY[1])),(.6,tuple(v*d*1.12 for v in BODY[0])),(1,tuple(v*d*.8 for v in BODY[0])))); c.fill_preserve(); ink(c,2.2); c.restore()
def tux(c,lean=0,sq=1.,f1=(-9,0,0),f2=(9,0,0),w1=8,w2=-14,beak=0,eye='mad',look=0,head=0,swords=True,bob=0):
    """feet stand on (0,0); about 100 high. f1/f2: x, height, angle of the far and the near foot. w1/w2: far and near wing"""
    foot(c,f1[0]+4,-f1[1],f1[2]); foot(c,f2[0]-2,-f2[1],f2[2])
    c.save(); c.translate(0,-7-bob); c.rotate(math.radians(lean)); c.scale(1/sq**.5,sq)
    if swords: sword(c,-14,-34,-.66,56); sword(c,-14,-36,-.26,62)
    wing(c,13,-52,w1,False)
    # body and head in one soft shape, as in the film
    path(c,[(-22,-4),(-29,-24),(-25,-46),(-17,-62),(-14,-78),(-7,-92),(6,-96),(17,-91),(21,-79),(19,-64),(23,-48),(28,-26),(22,-4),(0,1)])
    c.set_source(lin(-28,-60,26,-30,(0,tuple(v*.75 for v in BODY[1])),(.25,BODY[1]),(.62,BODY[0]),(1,BODY[1]))); c.fill_preserve(); c.save(); c.clip()
    path(c,[(4,-60),(16,-63),(24,-46),(29,-24),(24,-3),(9,-1),(-1,-12),(-3,-32),(0,-50)]); c.set_source(lin(-3,0,30,0,(0,(.74,.76,.82)),(.35,(.97,.97,.98)),(1,(.80,.81,.87)))); c.fill()
    path(c,[(2,-34),(14,-29),(27,-32)],False); c.set_source_rgba(.5,.52,.62,.55); c.set_line_width(1.6); c.stroke()
    def band(p,w=5.2):
        for ww,cl in((w+2,STRAP_D),(w,STRAP),(1.1,(.72,.55,.38))): path(c,p,False); c.set_source_rgb(*cl); c.set_line_width(ww); c.stroke()
    band([(-24,-58),(-8,-46),(10,-32),(26,-14)]); band([(25,-56),(12,-42),(0,-26),(-14,-12)]); band([(-32,-16),(-12,-10),(8,-9),(30,-15)],6.4)
    c.rectangle(6,-14,8,9); c.set_source_rgb(.78,.66,.40); c.fill_preserve(); ink(c,1.3)
    c.restore(); path(c,[(-22,-4),(-29,-24),(-25,-46),(-17,-62),(-14,-78),(-7,-92),(6,-96),(17,-91),(21,-79),(19,-64),(23,-48),(28,-26),(22,-4),(0,1)]); ink(c,2.6)
    c.save(); c.translate(0,-66); c.rotate(math.radians(head)); c.translate(0,66)
    # mask, headband
    path(c,[(-6,-84),(6,-86),(21,-84),(22,-74),(12,-70),(0,-72)]); c.set_source_rgb(.06,.06,.09); c.fill()
    for ww,cl in((6.6,INK),(4.6,STRAP),(1,(.74,.57,.40))): path(c,[(-13,-86),(0,-89.5),(12,-90),(19.5,-87)],False); c.set_source_rgb(*cl); c.set_line_width(ww); c.stroke()
    path(c,[(-12,-87),(-21,-83),(-25,-76),(-19,-79),(-20,-72),(-12,-83)]); c.set_source_rgb(*STRAP); c.fill_preserve(); ink(c,1.5)
    for ex,r in((5.5,5.6),(17,4.6)):
        c.save(); c.translate(ex,-79); c.scale(1,1.12); c.arc(0,0,r*(1.25 if eye=='wide' else 1),0,7); c.restore()
        if eye=='shut': c.new_path(); c.move_to(ex-r,-78); c.curve_to(ex-2,-75,ex+2,-75,ex+r,-78); ink(c,2,(.85,.86,.9)); continue
        c.set_source_rgb(.95,.96,.98); c.fill_preserve(); ink(c,1.4)
        if eye=='dizzy': 
            for k in range(22): a=k*.6+look; c.line_to(ex+math.cos(a)*k*.2,-79+math.sin(a)*k*.2)
            ink(c,1.2); continue
        c.arc(ex+1.6+look,-78.6,r*(.34 if eye=='wide' else .46),0,7); c.set_source_rgb(.10,.13,.20); c.fill(); c.arc(ex+.9+look,-80,1,0,7); c.set_source_rgb(1,1,1); c.fill()
    if eye=='mad':
        c.move_to(-1,-86.5); c.line_to(12,-80.5); c.line_to(9,-86.5); c.close_path(); c.set_source_rgb(.06,.06,.09); c.fill_preserve(); ink(c,2); c.move_to(20,-86); c.line_to(12.5,-80.5); c.line_to(15,-86.5); c.close_path(); c.fill_preserve(); ink(c,2)
    # beak
    if beak:
        path(c,[(4,-72),(14,-69),(30,-70),(27,-60-beak*.2),(15,-58-beak*.4),(5,-64)]); c.set_source_rgb(.20,.05,.05); c.fill_preserve(); ink(c,1.6); path(c,[(4,-66),(9,-61-beak*.5),(18,-58-beak*.5),(28,-62-beak*.3),(17,-61-beak*.2)]); c.set_source_rgb(*YEL[1]); c.fill_preserve(); ink(c,1.8)
    path(c,[(1,-71),(8,-76),(17,-77),(27,-74),(34,-69),(27,-66),(15,-65),(5,-66)] if beak else [(1,-70),(8,-75),(17,-76),(27,-73),(34,-67),(28,-62),(15,-60),(5,-63)]); c.set_source(lin(0,-77,0,-60,(0,YEL[0]),(1,YEL[1]))); c.fill_preserve(); ink(c,2)
    if not beak: path(c,[(4,-66),(16,-65),(32,-67)],False); ink(c,1.3,(.45,.30,.05))
    c.restore(); wing(c,-9,-54,w2,True,39); c.restore()
def frame(W,H,x,y,h,rot=0,**k):
    s,c=surf(W*3,H*3); c.scale(3,3); c.translate(x,y)
    if rot: c.translate(0,-h/2); c.rotate(math.radians(rot)); c.translate(0,h/2)
    c.scale(h/100,h/100); tux(c,**k); return img(s).resize((W,H),Image.LANCZOS)
