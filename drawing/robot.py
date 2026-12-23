# The Windows robot, redrawn from Cenek Strichel's film: barrel body, one blue eye, back spikes, bendy arms, claw feet
import sys,os,math,random; sys.path.insert(0,'/home/claude/ny3'); from tuxart import *
CW,CH,G=220,200,194
M0,M1,M2=(.80,.83,.89),(.50,.53,.61),(.22,.24,.31); GL=(.30,.66,1.)
def rnd(c,x,y,w,h,r): c.new_sub_path(); [c.arc(x+(w-r if k in(0,1) else r),y+(r if k in(0,3) else h-r),r,(k-1)*math.pi/2,k*math.pi/2) for k in range(4)]; c.close_path()
def tubepath(c,pts,w0,w1,col0=M0,col1=M2,n=26):
    """a bendy metal arm: rings along a curve, thick to thin"""
    P=[]
    for i in range(len(pts)-1):
        g=lambda k: pts[max(0,min(len(pts)-1,k))]; p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n; P.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    P.append(pts[-1]); N=len(P); c.set_line_cap(C.LINE_CAP_ROUND)
    for ex,cl,of in((2.4,INK,0),(0,M1,0),(-.45,M0,-.2),(-.80,(.95,.97,1),-.24)):
        for i in range(N-1):
            t=i/N; w=w0+(w1-w0)*t; ww=w+2*ex if ex>=0 else w*(1+ex); dx,dy=P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L; s=of*w*(1 if ny<0 else -1) if of else 0; s=-abs(of)*w*(1 if ny>0 else -1)
            c.move_to(P[i][0]+nx*s*(of!=0),P[i][1]+ny*s*(of!=0)); c.line_to(P[i+1][0]+nx*s*(of!=0),P[i+1][1]+ny*s*(of!=0)); c.set_source_rgb(*cl); c.set_line_width(max(ww,.8)); c.stroke()
    for i in range(5,N-3,7):
        t=i/N; w=(w0+(w1-w0)*t)/2; dx,dy=P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]; L=math.hypot(dx,dy) or 1; c.move_to(P[i][0]-dy/L*w,P[i][1]+dx/L*w); c.line_to(P[i][0]+dy/L*w,P[i][1]-dx/L*w); c.set_source_rgba(.10,.11,.16,.75); c.set_line_width(1.1); c.stroke()
    return math.atan2(P[-1][1]-P[-4][1],P[-1][0]-P[-4][0])
def claw(c,x,y,a,open_=.5,s=1.):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    for q in(-1,1,0):
        c.save(); c.rotate(q*open_); path(c,[(0,-3.6),(10,-4.6),(21,-1),(11,3),(0,3.6)]); c.set_source(lin(0,-5,0,4,(0,M0),(1,M1))); c.fill_preserve(); ink(c,1.7); c.restore()
    c.arc(0,0,6,0,7); c.set_source_rgb(*M1); c.fill_preserve(); ink(c,1.8); c.arc(0,0,2.2,0,7); c.set_source_rgb(*M2); c.fill(); c.restore()
def seg(c,x0,y0,x1,y1,w):      # one part of a leg, like a little ladder
    L=math.hypot(x1-x0,y1-y0); c.save(); c.translate(x0,y0); c.rotate(math.atan2(y1-y0,x1-x0)); rnd(c,0,-w/2,L,w,3); c.set_source(lin(0,-w/2,0,w/2,(0,M0),(.5,M1),(1,M2))); c.fill_preserve(); ink(c,1.9)
    if L>17: rnd(c,6,-w*.22,L-12,w*.44,1.5); c.set_source_rgb(.10,.11,.16); c.fill(); c.move_to(L/2,-w*.22); c.line_to(L/2,w*.22); c.set_source_rgb(*M1); c.set_line_width(2.4); c.stroke()
    c.restore()
def leg(c,hx,hy,fx,fy,far=0,bend=9,toe=0):
    d=.72 if far else 1; kx,ky=(hx+fx)/2+bend,(hy+fy)/2-3
    c.push_group(); seg(c,hx,hy,kx,ky,13); seg(c,kx,ky,fx+3,fy-9,11); c.arc(kx,ky,6.5,0,7); c.set_source_rgb(*M1); c.fill_preserve(); ink(c,1.9); c.arc(kx,ky,2.4,0,7); c.set_source_rgb(*M2); c.fill()
    c.save(); c.translate(fx,fy); c.rotate(toe)
    for pts in([(4,-8),(18,-7),(25,0),(6,0)],[(-2,-10),(-18,-8),(-27,0),(-8,0)],[(-4,-10),(8,-10),(9,0),(-7,0)]): path(c,pts); c.set_source(lin(0,-11,0,0,(0,M0),(1,M1))); c.fill_preserve(); ink(c,1.9)
    c.arc(2,-10,5.6,0,7); c.set_source_rgb(*M1); c.fill_preserve(); ink(c,1.8); c.restore(); p=c.pop_group(); c.set_source(p); c.paint()
    if far: c.set_source_rgba(.05,.06,.12,.42); c.mask(p)
def glow(c,x,y,r,a=.6,col=GL):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.4,*col,a*.4); g.add_color_stop_rgba(1,*col,0); c.arc(x,y,r,0,7); c.set_source(g); c.fill()
def pod(c,x,y,r,lit=1):       # the short tubes with blue light in them
    rnd(c,x-r,y-r,r*3.0,r*2,r*.7); c.set_source(lin(0,y-r,0,y+r,(0,M0),(.5,M1),(1,M2))); c.fill_preserve(); ink(c,1.9); c.save(); c.translate(x,y); c.scale(.72,1); c.arc(0,0,r*.86,0,7); c.restore(); c.set_source_rgb(.09,.10,.15); c.fill_preserve(); ink(c,1.4); c.save(); c.translate(x,y); c.scale(.72,1); c.arc(0,0,r*.60,0,7); c.restore(); c.set_source_rgb(*((.35,.70,1) if lit else (.55,.20,.15))); c.fill(); glow(c,x,y,r*1.7,.45 if lit else .15)
def oil(c,x,y,r): c.move_to(x,y-r*2); c.curve_to(x+r*1.3,y-r*.2,x+r,y+r,x,y+r); c.curve_to(x-r,y+r,x-r*1.3,y-r*.2,x,y-r*2); c.set_source_rgb(.06,.06,.10); c.fill_preserve(); c.set_source_rgb(.40,.42,.60); c.set_line_width(1); c.stroke()
def robot(y=0,lean=0,la=(60,20),ra=(60,20),step=0,face='mad',leak=0,tool=None,crouch=0,t=0,shake=0,nod=0):
    """looks left. la/ra: near and far arm, upper and lower part in degrees, 0 = down, 90 = forward (left)"""
    s,c=surf(CW*3,CH*3); c.scale(3,3); c.set_line_join(C.LINE_JOIN_ROUND); cx=116+shake; hip=G-58+crouch*.55+y; top=hip-83
    rl=math.radians(-lean); c.save()
    def up(): c.save(); c.translate(cx,hip); c.rotate(rl); c.translate(-cx,-hip)
    ft=[]
    for q,sg in((1,-1),(0,1)):
        fx=cx+(-22 if q==0 else 26); lf=0
        if step>=0: a=step*math.pi/4; fx=cx+(-14 if q==0 else 18)-sg*math.cos(a)*17; lf=max(0,sg*math.sin(a))*13
        ft.append((q,fx,lf))
    q,fx,lf=ft[0]; leg(c,cx+13,hip-2,fx,G-1-lf,1,9+crouch*.35)
    def arm(sx,sy,an,near):
        a1,a2=[math.radians(v) for v in an]; L=35; ex,ey=sx-math.sin(a1)*L,sy+math.cos(a1)*L; hx,hy=ex-math.sin(a2)*L,min(ey+math.cos(a2)*L,G-16); c.push_group(); a=tubepath(c,[(sx,sy),(ex,ey),(hx,hy)],15 if near else 13,9 if near else 8)
        if near and tool: tool_(c,hx,hy,(tool,t))
        claw(c,hx,hy,a,.62 if face in('rage','pain') else .42,1. if near else .9); p=c.pop_group(); c.set_source(p); c.paint()
        if not near: c.set_source_rgba(.05,.06,.12,.40); c.mask(p)
        return hx,hy
    bx,by=cx+2,top+18; up(); arm(bx+34,by+16,ra,False); c.restore()
    # hip: a wheel, with the blue tubes above it
    q,fx,lf=ft[1]; leg(c,cx-11,hip,fx,G-lf,0,9+crouch*.35)
    up(); rnd(c,cx-17,hip-34,34,26,6); c.set_source(lin(cx-17,0,cx+17,0,(0,M1),(.4,M0),(1,M2))); c.fill_preserve(); ink(c,2)
    if face not in('bsod',): glow(c,cx,hip-36,24,.55)
    c.arc(cx+3,hip-4,17,0,7); c.set_source(lin(0,hip-21,0,hip+13,(0,M0),(1,M1))); c.fill_preserve(); ink(c,2.3)
    for r_ in(12,7.5): c.arc(cx+3,hip-4,r_,0,7); ink(c,1.5)
    c.arc(cx+3,hip-4,3.4,0,7); c.set_source_rgb(*M2); c.fill()
    lit=face!='bsod' and not(face=='glitch' and t%2); pod(c,cx+4,hip-34,8,lit); pod(c,cx-26,hip-23,8.5,lit); pod(c,cx-16,hip-36,8.5,lit)
    # the barrel
    c.save(); c.translate(bx,by); c.rotate(math.radians(-8+nod))
    for k,(x,h_) in enumerate(((-2,17),(14,21),(30,19),(44,13))):      # spikes
        c.save(); c.translate(x,-31+k*k*.9); c.rotate(-.12+k*.17); path_=[(-6,4),(-5,-h_),(5,-h_-2),(7,4)]; c.move_to(*path_[0]); [c.line_to(*p) for p in path_[1:]]; c.close_path(); c.set_source(lin(-6,0,7,0,(0,M0),(1,M2))); c.fill_preserve(); ink(c,2); c.restore()
    c.move_to(46,-22); c.line_to(66,-15); c.curve_to(71,-4,70,14,63,22); c.line_to(44,27); c.close_path(); c.set_source(lin(0,-24,0,28,(0,M1),(1,M2))); c.fill_preserve(); ink(c,2.3)     # the back, with its grille
    c.save(); c.translate(63.5,3); c.rotate(-.10); c.scale(.42,1); c.arc(0,0,17,0,7); c.restore(); c.set_source_rgb(.09,.10,.15); c.fill_preserve(); ink(c,1.6); [ (c.move_to(58,k),c.line_to(69,k-1)) for k in(-6,1,8)]; c.set_source_rgb(*M1); c.set_line_width(2); c.stroke()
    shape=[(-50,-21),(-30,-31),(0,-35),(30,-31),(50,-22),(54,2),(48,27),(26,34),(-6,35),(-34,31),(-51,22),(-56,0)]; path(c,shape); c.set_source(lin(0,-36,0,36,(0,(.90,.92,.96)),(.22,M0),(.58,M1),(1,M2))); c.fill_preserve(); c.save(); c.clip()
    for x in(-24,18,37):
        for w,cl in((4.6,(.16,.17,.23)),(1.4,(.86,.89,.95))): c.move_to(x+(0 if w>2 else -3),-40); c.curve_to(x-9+(0 if w>2 else -3),-14,x-9+(0 if w>2 else -3),14,x+(0 if w>2 else -3),40); c.set_source_rgb(*cl); c.set_line_width(w); c.stroke()
    for x,y0 in((-8,-24),(8,-25),(-8,25),(8,26),(27,-22),(27,24)): c.arc(x-5,y0,1.7,0,7); c.set_source_rgb(.15,.16,.22); c.fill()
    R=random.Random(4); 
    for k in range(9): x,y_=R.uniform(-20,45),R.uniform(-22,26); c.move_to(x,y_); c.line_to(x+R.uniform(4,11),y_+R.uniform(-4,4))
    c.set_source_rgba(.10,.11,.16,.35); c.set_line_width(1); c.stroke(); c.restore(); path(c,shape); ink(c,2.8)
    # the eye
    ex,ey=-44,-1; blue=face in('bsod','glitch')
    if lit or blue: glow(c,ex,ey,44,.45,(.12,.22,1.) if blue else GL)
    def el(r,k=.80): c.save(); c.translate(ex,ey); c.scale(k,1); c.arc(0,0,r,0,7); c.restore()
    el(25.5); c.set_source(lin(0,ey-26,0,ey+26,(0,M0),(1,M2))); c.fill_preserve(); ink(c,2.6); el(20.5); c.set_source_rgb(.07,.08,.13); c.fill()
    el(18.4); g=C.RadialGradient(ex-4,ey-6,1,ex,ey,20)
    for p,cl in(((0,(.30,.40,1)),(1,(.02,.03,.66))) if blue else ((0,(.90,.97,1)),(.35,(.45,.78,1)),(1,(.06,.28,.78)))): g.add_color_stop_rgb(p,*cl)
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    if face=='bsod' or (face=='glitch' and t%2==0):
        c.set_source_rgb(.88,.88,.92); c.rectangle(ex-5,ey-12,10,3.6); c.fill()
        for k in range(7): c.rectangle(ex-11+(k%3==2)*2,ey-6+k*3,(21,18,20,15,19,12,8)[k],1.35); c.set_source_rgb(1,1,1); c.fill()
    elif face=='glitch':
        R=random.Random(t)
        for k in range(9): c.rectangle(ex-16+R.random()*14,ey-16+R.random()*32,8+R.random()*20,1.4+R.random()*3); c.set_source_rgba(*((1,.25,.5),(.2,1,.9),(1,1,1))[k%3],.9); c.fill()
    elif face=='dizzy':
        for k in range(44): a=k*.42+t*1.6; c.line_to(ex+math.cos(a)*k*.30*.8,ey+math.sin(a)*k*.34)
        c.set_source_rgb(1,1,1); c.set_line_width(2.4); c.stroke()
    else:
        d=1.5 if face=='down' else 0; c.save(); c.translate(ex-4,ey+d*4); c.scale(.8,1); c.arc(0,0,6.6,0,7); c.restore(); c.set_source_rgb(.02,.07,.26); c.fill(); c.arc(ex-7,ey-7,3.2,0,7); c.set_source_rgba(1,1,1,.9); c.fill()
    lid=lambda y0,y1,y2,y3: (c.move_to(ex-24,y0),c.line_to(ex+24,y1),c.line_to(ex+24,y3),c.line_to(ex-24,y2),c.close_path(),c.set_source_rgb(.30,.32,.40),c.fill_preserve(),ink(c,2))
    if face in('mad','rage'): k=5 if face=='rage' else 0; lid(ey+k*.7+1-6,ey-15+k,ey-30,ey-30); face=='rage' and lid(ey+11,ey+13,ey+30,ey+30)
    if face=='pain': lid(ey-9,ey-2,ey-30,ey-30); lid(ey+7,ey+3,ey+30,ey+30)
    if face=='down': lid(ey-3,ey-4,ey-30,ey-30)
    c.restore(); el(20.5); ink(c,1.6); c.restore()
    if leak:
        ox,oy=cx-6,hip-10; n=4 if leak==1 else 6
        for k in range(n): q=(k/n+t/6.)%1; oil(c,ox-8-q*36,oy-14*math.sin(q*2.4)+q*q*(G-oy-8),2.4+1.5*(k%2))
        if t%2==0:
            for a in(.3,1.5,2.6): c.move_to(ox+math.cos(a)*9,oy-math.sin(a)*9); c.line_to(ox+math.cos(a+.2)*20,oy-math.sin(a+.2)*20)
            c.set_source_rgb(1,.88,.35); c.set_line_width(2.4); c.stroke()
    arm(bx-14,by+27,la,True); c.arc(bx-14,by+25,10,0,7); c.set_source(lin(0,by+15,0,by+35,(0,M0),(1,M2))); c.fill_preserve(); ink(c,2.1); c.arc(bx-14,by+25,4,0,7); c.set_source_rgb(*M2); c.fill(); c.restore(); c.restore()
    if face=='bsod' and t%2==0:
        for k in range(3): c.arc(cx-8+k*18,top-22-k%2*7,7+k,0,7); c.set_source_rgba(.60,.62,.70,.45); c.fill()
    return img(s).resize((CW,CH),Image.LANCZOS)

def tool_(c,x,y,q): TOOL(c,x,y,*q)
TOOL=None
