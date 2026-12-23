import sys; sys.path.insert(0,'/home/claude/ny3'); from robot import *
W,H=1000,720; SC=2; s,c=surf(W*SC,H*SC); c.scale(SC,SC); R=random.Random(11); OD='/home/claude/ny3/addon/images/mission-ny/'
def box(x,y,w,h,col,a=1): c.rectangle(x,y,w,h); c.set_source_rgba(*col,a); c.fill()
def lg(x,y,r,a,col=(1,.95,.80)): glow(c,x,y,r,a,col)
# plaster above
c.rectangle(0,0,W,H); c.set_source(lin(0,0,0,H,(0,(.16,.18,.25)),(.5,(.33,.36,.43)),(1,(.27,.29,.36)))); c.fill()
for k in range(240):
    x,y=R.uniform(0,W),R.uniform(0,560); w=R.uniform(20,110); path(c,[(x+math.cos(a)*w*R.uniform(.6,1),y+math.sin(a)*w*.35*R.uniform(.6,1)) for a in [q*.785 for q in range(8)]]); v=R.choice((.10,.62)); c.set_source_rgba(v,v,v*1.1,R.uniform(.015,.05)); c.fill()
for k in range(16):
    x,y=R.uniform(0,W),R.uniform(120,480); c.move_to(x,y)
    for q in range(5): x+=R.uniform(-14,14); y+=R.uniform(6,20); c.line_to(x,y)
    c.set_source_rgba(.08,.09,.13,.45); c.set_line_width(1.2); c.stroke()
def stones(x0,y0,w,h,rows,col,seed,sz=(26,54)):
    R=random.Random(seed); box(x0,y0,w,h,(.08,.09,.12)); rh=h/rows; c.save(); c.rectangle(x0,y0,w,h); c.clip()
    for r in range(rows):
        x=x0-R.uniform(0,30)
        while x<x0+w:
            sw=R.uniform(*sz); v=R.uniform(.72,1.25); cl=tuple(min(1,q*v) for q in col); y=y0+r*rh; j=lambda: R.uniform(-1.6,1.6); path(c,[(x+3,y+3+j()),(x+sw*.5,y+1.6+j()),(x+sw-3,y+3+j()),(x+sw-1.5,y+rh*.5),(x+sw-3,y+rh-2.4+j()),(x+sw*.5,y+rh-1.4+j()),(x+3,y+rh-2.4+j()),(x+1.5,y+rh*.5)]); c.set_source(lin(0,y,0,y+rh,(0,tuple(min(1,q*1.45) for q in cl)),(.45,cl),(1,tuple(q*.6 for q in cl)))); c.fill(); x+=sw
    c.restore()
# rough stone wall below, brighter on its top edge
stones(0,540,W,180,8,(.25,.26,.31),3); box(0,534,W,8,(.52,.55,.62)); box(0,541,W,4,(0,0,0),.5)
def boards(x,y,w,h,seed):
    R=random.Random(seed); stones(x-24,y-24,w+48,h+48,(int(h)+48)//13,(.56,.57,.62),seed+50,(18,34)); box(x,y,w,h,(.05,.05,.08)); 
    for k in range(6): bw=w/6; bx_=x+k*bw+R.uniform(-1,1); path_=[(bx_+1,y+R.uniform(0,16)),(bx_+bw-2,y+R.uniform(0,14)),(bx_+bw-2+R.uniform(-4,4),y+h),(bx_+1+R.uniform(-4,4),y+h)]; c.move_to(*path_[0]); [c.line_to(*p) for p in path_[1:]]; c.close_path(); v=R.uniform(.8,1.15); c.set_source(lin(bx_,0,bx_+bw,0,(0,(.42*v,.36*v,.31*v)),(1,(.26*v,.22*v,.20*v)))); c.fill_preserve(); ink(c,1.8)
    for yy,a in((y+h*.30,.10),(y+h*.68,-.13)):
        c.save(); c.translate(x+w/2,yy); c.rotate(a); rnd(c,-w/2-10,-8,w+20,16,2); c.set_source(lin(0,-8,0,8,(0,(.52,.45,.38)),(1,(.32,.27,.23)))); c.fill_preserve(); ink(c,2); [ (c.arc(q,0,2,0,7),c.set_source_rgb(.10,.10,.13),c.fill()) for q in(-w/2,w/2)]; c.restore()
boards(118,330,120,132,1); 
# an upper window with a dim light
for x in(330,): stones(x-18,206,116,168,12,(.50,.52,.58),9,(18,34)); box(x,226,80,128,(.07,.08,.12)); c.rectangle(x+4,230,72,120); c.set_source(lin(0,230,0,350,(0,(.20,.26,.36)),(1,(.10,.13,.20)))); c.fill(); box(x+37,226,5,128,(.12,.13,.18)); box(x,286,80,5,(.12,.13,.18)); box(x-10,352,100,9,(.60,.62,.68))
# the big metal door, as in the film
x0,y0,w,h=520,296,330,424; box(x0-14,y0-16,w+28,h+16,(.15,.17,.22)); box(x0-14,y0-16,w+28,6,(.50,.54,.62)); c.rectangle(x0,y0,w,h); c.set_source(lin(0,y0,0,y0+h,(0,(.22,.28,.35)),(.4,(.33,.40,.48)),(1,(.24,.30,.37)))); c.fill()
for k in range(5): xx=x0+k*w/4; box(xx-5,y0,10,h,(.18,.22,.29)); box(xx-5,y0,2.4,h,(.50,.57,.66))
for k in range(1,6): yy=y0+k*h/6; box(x0,yy-4,w,8,(.18,.22,.29)); box(x0,yy-4,w,2.2,(.50,.57,.66))
box(x0+w/2-2,y0,4,h,(.05,.06,.09)); c.select_font_face('DejaVu Sans',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(46); c.move_to(x0+218,y0+120); c.set_source_rgba(.78,.82,.88,.55); c.show_text('2'); c.new_path()
for k in range(40): xx,yy=R.uniform(x0,x0+w),R.uniform(y0,y0+h); box(xx,yy,R.uniform(1,3),R.uniform(8,40),(.40,.26,.18),.18)
rnd(c,x0+w/2+10,y0+250,30,11,4); c.set_source_rgb(.62,.66,.74); c.fill_preserve(); ink(c,2)
# his street sign
rnd(c,384,404,104,36,3); c.set_source_rgb(.93,.94,.97); c.fill(); rnd(c,387,407,98,30,2); c.set_source(lin(0,407,0,437,(0,(.10,.45,.72)),(1,(.05,.32,.56)))); c.fill_preserve(); ink(c,1.4); c.set_font_size(17.5); e=c.text_extents('ČENDOVA'); c.move_to(436-e[2]/2-e[0],429); c.set_source_rgb(.96,.97,1); c.show_text('ČENDOVA'); c.new_path()
boards(884,372,92,110,5)
# wall lamps
def lamp(x,y): lg(x,y+4,190,.55); lg(x,y+4,70,.75); c.move_to(x,y+34); c.curve_to(x-20,y+34,x-26,y+20,x-24,y+4); ink(c,6,(.08,.08,.12)); rnd(c,x-13,y-16,26,36,5); c.set_source_rgb(1,.98,.88); c.fill_preserve(); ink(c,2.6); c.move_to(x-18,y-15); c.line_to(x,y-31); c.line_to(x+18,y-15); c.close_path(); c.set_source_rgb(.12,.13,.18); c.fill_preserve(); ink(c,2); box(x-14,y+17,28,5,(.12,.13,.18))
lamp(288,428); lamp(498,268); lamp(868,300)
# bins
def bin_(x,h_,w_=58,a=0):
    y=718-h_; c.save(); c.translate(x,718); c.rotate(a); c.translate(-x,-718); c.rectangle(x-w_/2,y,w_,h_); c.set_source(lin(x-w_/2,0,x+w_/2,0,(0,(.20,.22,.28)),(.35,(.56,.60,.68)),(.6,(.38,.41,.49)),(1,(.15,.16,.21)))); c.fill_preserve(); ink(c,2.4)
    for k in(.25,.5,.78): c.move_to(x-w_/2,y+h_*k); c.curve_to(x-w_/4,y+h_*k+5,x+w_/4,y+h_*k+5,x+w_/2,y+h_*k); ink(c,2,(.12,.13,.18))
    c.save(); c.translate(x,y); c.scale(1,.22); c.arc(0,0,w_/2+4,0,7); c.restore(); c.set_source(lin(0,y-8,0,y+8,(0,(.68,.72,.80)),(1,(.36,.39,.47)))); c.fill_preserve(); ink(c,2.4); c.arc(x,y-6,6,math.pi,0); ink(c,3); c.restore()
for x,h_ in((60,74),(118,70),(172,78),(930,76),(978,70)): bin_(x,h_)
for x,a in((214,.2),(242,-.4),(890,.3)): c.save(); c.translate(x,712); c.rotate(a); c.rectangle(-14,-8,28,12); c.set_source_rgb(.62,.65,.72); c.fill_preserve(); ink(c,1.6); c.restore()
# dark at the top and in the corners
c.rectangle(0,0,W,330); g=C.LinearGradient(0,0,0,330); g.add_color_stop_rgba(0,.04,.05,.12,.80); g.add_color_stop_rgba(1,.04,.05,.12,0); c.set_source(g); c.fill()
img(s).resize((W,H),Image.LANCZOS).convert('RGB').save(OD+'alley.png')
