"""Dresses SuperTux's own Tux frames like Killer Tux from Cenek Strichel's film: mask, headband, straps, belt, two swords."""
import sys,os,glob,math,re,json
import numpy as np, cairocffi as C
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0,'/tmp')
from det import det
B='/home/claude/st/src/data/images/creatures/tux/'; OUT=sys.argv[1]
S=4
RED=(.64,.46,.29); RED_D=(.42,.29,.18); RED_L=(.82,.64,.44); INK=(.05,.05,.08)
SAME={'big/stand-7':'big/stand-6','big/idle-10':'big/idle-9','small/stand-7':'small/stand-6','small/idle-9':'small/idle-8'}
# back of the head seen: x,y,radius,angle of "up"
BACK={'small/grow-3':(31,27,11,0),'small/grow-4':(32,20,11,0),'big/backflip-4':(42,61,10.5,180),'big/backflip-5':(45,45,11,150),'big/slide_jump-0':(45,45,11,150),'big/slide_jump-1':(41,61,10.5,180)}
NOPE=re.compile(r'(big/backflip-[123]$|slide_jump-[234]$|small/slide_jump-[01]$)')
SIDE={'small/grow-0':(36,53,.35),'small/idle-6':(30,34,-.05),'small/idle-10':(30,34,-.05),'big/slide_jump-5':(33,29,.12),'big/buttjump-6':(40,44,.55),'big/buttjump-7':(41,59,.15)}
for q,(x,y) in {'2':(46,54),'3':(44,52),'4':(44,51)}.items(): BACK['big/duck-'+q]=(x,y,9,75)
def arr(sf):
    a=np.frombuffer(sf.get_data(),np.uint8).reshape(sf.get_height(),sf.get_stride()//4,4)[:,:sf.get_width()]
    return a[:,:,[2,1,0,3]].astype(float)/255   # premultiplied
def surf(w,h):
    s=C.ImageSurface(C.FORMAT_ARGB32,w*S,h*S); c=C.Context(s); c.scale(S,S); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); return s,c
def tail(c,x,y,ang,L,w,ph,col):
    P=[]
    for i in range(9):
        t=i/8; o=math.sin(t*4.2+ph)*2.1*t; P.append((x+math.cos(ang)*L*t-math.sin(ang)*o,y+math.sin(ang)*L*t+math.cos(ang)*o,w*(.55+.6*t)))
    nx,ny=-math.sin(ang),math.cos(ang)
    c.move_to(P[0][0]+nx*P[0][2]/2,P[0][1]+ny*P[0][2]/2)
    for p in P[1:]: c.line_to(p[0]+nx*p[2]/2,p[1]+ny*p[2]/2)
    for p in P[::-1]: c.line_to(p[0]-nx*p[2]/2,p[1]-ny*p[2]/2)
    c.close_path(); c.set_source_rgb(*INK); c.set_line_width(1.9); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
def sword(c,x,y,ang,L,scab=0):
    """hilt end at distance L from (x,y) in direction ang; scabbard goes the other way"""
    c.save(); c.translate(x,y); c.rotate(ang)
    if scab:
        c.move_to(-scab,0); c.line_to(L-8,0); c.set_source_rgb(*INK); c.set_line_width(4.6); c.stroke()
        c.move_to(-scab,0); c.line_to(L-8,0); c.set_source_rgb(.27,.21,.20); c.set_line_width(2.8); c.stroke()
    c.move_to(0,0); c.line_to(L-8,0); c.set_source_rgb(*INK); c.set_line_width(4.4); c.stroke()
    c.move_to(0,0); c.line_to(L-8,0); c.set_source_rgb(.27,.21,.20); c.set_line_width(2.6); c.stroke()
    c.move_to(L-7.5,0); c.line_to(L,0); c.set_source_rgb(*INK); c.set_line_width(4.6); c.stroke()
    c.move_to(L-7,0); c.line_to(L-.2,0); c.set_source_rgb(.74,.69,.60); c.set_line_width(2.7); c.stroke()
    c.set_source_rgb(.25,.25,.33); c.set_line_width(.9)
    for i in range(3): c.move_to(L-6+i*2,-1.2); c.line_to(L-5+i*2,1.2)
    c.stroke()
    c.move_to(L-8,-3); c.line_to(L-8,3); c.set_source_rgb(*INK); c.set_line_width(3.4); c.stroke()
    c.move_to(L-8,-2.7); c.line_to(L-8,2.7); c.set_source_rgb(.84,.76,.50); c.set_line_width(1.7); c.stroke(); c.restore()
def up(a,W,H): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((W*S,H*S),Image.BICUBIC)).astype(float)/255
def over(dst,src):  # premultiplied
    return src+dst*(1-src[:,:,3:4])
def head(k):
    im=np.asarray(Image.open(B+k+'.png').convert('RGBA')).astype(int); d=det(B+k+'.png')
    r,g,b,A=im.transpose(2,0,1); yel=(A>150)&(r>150)&(g>90)&(b<110)&(r-b>80); l,n=nd.label(yel,np.ones((3,3)))
    if not d: return None
    _,e,bc,m,nn=d; E=np.array([e[1],e[0]]); i=min(range(1,n+1),key=lambda i:np.hypot(*(np.argwhere(l==i).mean(0)-bc)))
    pts=np.argwhere(l==i)[:,::-1]; pts=pts[np.hypot(*(pts-E).T)<21]; tip=pts[np.argmax(np.hypot(*(pts-E).T))]
    wh=(A>200)&(r>205)&(g>205)&(b>205); lw,nw=nd.label(wh,np.ones((3,3)))
    ew=[np.argwhere(lw==j+1).mean(0)[::-1] for j in range(nw) if 3<=(lw==j+1).sum()<=45]
    # two eyes = facing us
    for o in ew:
        dd=np.hypot(*(o-E))
        if 8.5<dd<13.5 and abs(o[1]-E[1])<4 and re.search('skid-[01]|gameover|walljump-[123]|buttjump-9|backflip-0|slide_jump-[45]|grow-',k):
            a,b2=(E,o) if E[0]<o[0] else (o,E); f=(b2-a)/np.hypot(*(b2-a)); return ('front',(a+b2)/2,f,dd)
    v=tip-E; f=v/np.hypot(*v); a=math.radians(-20); f=np.array([f[0]*math.cos(a)-f[1]*math.sin(a),f[0]*math.sin(a)+f[1]*math.cos(a)])
    ang=math.atan2(f[1],f[0]); ang=max(-.55,min(ang*.8,.75)); return ('side',E,np.array([math.cos(ang),math.sin(ang)]),0)
def straps(img,A,W,H,k,hd):
    r,g,b=img[:,:,0],img[:,:,1],img[:,:,2]; mx=img[:,:,:3].max(2); mn=img[:,:,:3].min(2)
    w=(A>.6)&(mx>.47)&((mx-mn)<.30)&(b>=r-.03); w=nd.binary_opening(w,np.ones((2,2))); l,n=nd.label(w)
    if n==0: return None
    sz=nd.sum(w,l,range(1,n+1)); j=int(np.argmax(sz))+1
    if sz[j-1]<(70 if H>65 else 45): return None
    m=nd.binary_fill_holes(l==j); yel=(A>.5)&(r>.5)&(b<.45)&(r-b>.25); m&=~yel; P=np.argwhere(m)[:,::-1].astype(float); c0=P.mean(0); u=np.array([0.,-1.])
    if hd is not None: v=np.array(hd)-c0; u=v/np.hypot(*v)
    lie=re.search('swim|crawl|slide$|slide-',k)
    if not lie and not re.search('backflip|slide_jump|gameover|buttjump',k): u=np.array([u[0]*.45,u[1]-.3]); u/=np.hypot(*u)
    R=np.array([-u[1],u[0]]); q=P-c0; a=q@R; d=-(q@u); a0,a1,d0,d1=np.percentile(a,1),np.percentile(a,99),np.percentile(d,1),np.percentile(d,99); ww=a1-a0; hh=d1-d0; cx=(a0+a1)/2
    if ww<7 or hh<7: return None
    sf,c=surf(W,H); pt=lambda x,y: tuple(c0+R*(cx+x*ww/2)-u*(d0+y*hh)); th=3.0 if H>65 else 2.4
    def line(p,wd):
        for w_,cl in((wd+1.7,INK),(wd,RED),(wd*.30,RED_L)):
            c.move_to(*pt(*p[0])); c.curve_to(*pt(*p[1]),*pt(*p[2]),*pt(*p[3])) if len(p)==4 else c.line_to(*pt(*p[1])); c.set_source_rgb(*cl); c.set_line_width(w_); c.stroke()
    line([(-1.15,.02),(-.3,.30),(.35,.52),(1.15,.74)],th); line([(1.15,.02),(.4,.26),(-.35,.52),(-1.15,.74)],th)
    line([(-1.9,.70),(-.7,.86),(.5,.88),(1.5,.74)],th+.6); x,y=pt(.12,.84); c.save(); c.translate(x,y); c.rotate(math.atan2(R[1],R[0])); z=2.5 if H>65 else 2; c.rectangle(-z,-z,2*z,2*z); c.set_source_rgb(.86,.72,.40); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(.9); c.stroke(); c.restore()
    near=nd.gaussian_filter(nd.binary_dilation(m,np.ones((3,3)),iterations=1 if H>65 else 1).astype(float),.45)*A*(~yel)
    # the belt goes on round his dark side, but not over the feet, the beak or the outline
    yy,xx=np.mgrid[0:H,0:W]; dd=-((xx+.5-c0[0])*u[0]+(yy+.5-c0[1])*u[1]); aa=(xx+.5-c0[0])*R[0]+(yy+.5-c0[1])*R[1]
    side=(A>.9)&(~yel)&(dd>d0+hh*.62)&(dd<d0+hh*1.02)&(aa<a1+2)&(aa>a0-ww*.55)&(nd.distance_transform_edt(A>.5)>1.6); near=np.maximum(near,side*.96)
    return arr(sf)*up(near,W,H)[:,:,None]
def paint(k):
    img=np.asarray(Image.open(B+k+'.png').convert('RGBA')).astype(float)/255; flip=k=='small/grow-5'
    if flip: img=img[:,::-1]
    H,W=img.shape[:2]
    m=re.search(r'(\d+)$',k); i=int(m.group(1)) if m else 0; ph=i*.95
    rgb=img[:,:,:3].copy(); A=img[:,:,3]; mx=rgb.max(2); mn=rgb.min(2)
    dark=np.clip((.42-mx)/.12,0,1)*np.clip((.2-(mx-mn))/.08,0,1)   # feathers get a cold, night-blue tone
    lum=np.clip((mx-.10)/.22,0,1)[:,:,None]; rgb0=rgb; rgb=rgb*(1-dark[:,:,None])+dark[:,:,None]*np.clip(rgb*np.array([1.26,1.28,1.38])+lum*np.array([.062,.066,.080]),0,1)
    back=surf(W,H); front=surf(W,H); yy,xx=np.mgrid[0:H*S,0:W*S]/S+.5/S
    band=None; mask=up(A,W,H)
    climb='climb' in k
    src=SAME.get(k,k); h=None
    if climb:
        r,g,b=[(img[:,:,j]*255) for j in range(3)]; yel=(A>.6)&(r>150)&(g>90)&(b<110)&(r-b>80); l,n=nd.label(yel,np.ones((3,3)))
        t=[np.argwhere(l==j+1) for j in range(n)]; t=[q for q in t if q[:,0].max()<H*.6]
        if t: q=min(t,key=lambda q:q[:,0].min()); h=('back',np.array([q[:,1].mean()+.5,q[:,0].max()+10.]),np.array([1.,0.]),11)
    elif k in BACK: x,y,rr,an=BACK[k]; an=math.radians(an); h=('back',np.array([x,y],float),np.array([math.cos(an),math.sin(an)]),rr)
    elif k in SIDE: x,y,an=SIDE[k]; h=('side',np.array([x,y],float),np.array([math.cos(an),math.sin(an)]),0)
    elif not NOPE.search(k): h=head(src)
    if h:
        kind,E,f,rr=h; n=np.array([f[1],-f[0]]); s=(xx-E[0])*f[0]+(yy-E[1])*f[1]; t=(xx-E[0])*n[0]+(yy-E[1])*n[1]
        bc,fc=back[1],front[1]; fa=math.atan2(f[1],f[0])
        lie=re.search('swim|crawl|slide',k)
        if flip: E,f=np.array([W-E[0]-1.,E[1]]),np.array([math.cos(.12),math.sin(.12)]); n=np.array([f[1],-f[0]]); s=(xx-E[0])*f[0]+(yy-E[1])*f[1]; t=(xx-E[0])*n[0]+(yy-E[1])*n[1]; kind='side'; fa=.12
        if kind=='side':
            c0=5.2+.010*(s+4)**2*-1; reach=(s>(-13 if lie else -17))&(s<9)
            kn=E+f*(-8.6 if 'kick' in k else -12.2)+n*3.2; ta=fa+math.pi+(.12 if lie else .22)
            # sword on the back
            sh=E-f*9-n*10
            if not re.search('kick',k) and not lie: sword(bc,*(E-f*4-n*(21 if H>65 else 15)),fa+math.pi+1.02,25 if H>65 else 21); sword(bc,*(E-f*7-n*(20 if H>65 else 15)),fa+math.pi+.56,24 if H>65 else 20)
        elif kind=='front':
            c0=5.4-.012*s**2; reach=abs(s)<16; kn=E-f*11+n*3; ta=fa+math.pi-.35
            sword(bc,*(E-f*8-n*9),fa+math.pi+.62,18); sword(bc,*(E+f*8-n*9),fa-.62,18)
        else:
            c0=0-.0*s; c0=-.02*s**2*-1-1; reach=abs(s)<rr+1.5; kn=E-n*0; ta=fa+math.pi/2+.35
        L=9 if W>=60 else 7.5
        wide=2.0; e=lambda d:np.clip(d*S*.7+.5,0,1)
        inside=mask*reach
        ink=e(wide+.75-abs(t-c0))*inside; red=e(wide-abs(t-c0))*inside
        sh=np.clip((t-c0)/wide,-1,1)
        col=np.array(RED)[None,None]*(1-np.clip(-sh,0,1)[:,:,None]*.45)+np.clip(sh,0,1)[:,:,None]*.22*np.array([1,.6,.5])
        band=(ink,red,col)
        if kind=='back':
            tail(fc,*kn,ta,11,3,ph,RED_D); tail(fc,*kn,ta-.7,12,3,ph+1,RED)
            fc.arc(kn[0],kn[1],2.4,0,7); fc.set_source_rgb(*INK); fc.fill(); fc.arc(kn[0],kn[1],1.6,0,7); fc.set_source_rgb(*RED_L); fc.fill()
            if climb: c2=surf(W,H); sword(c2[1],E[0]-1,E[1]+20 if H>65 else E[1]+14,-math.pi*.30,17 if H>65 else 13,9 if H>65 else 6)
        else:
            q=fc if lie else bc; tail(q,*kn,ta-.32,L-1.5,2.8,ph+1.1,RED_D); tail(q,*kn,ta+.12,L,3,ph,RED)
        # scowl
        lids=np.zeros_like(s)
        if kind=='side' and k not in SAME and k not in SIDE: lids=e(t-(.9-.42*(s-1.5)))*(t<5)*(s>-5.5)*(s<8)
        elif kind=='front':
            for sg in(-1,1): q=s*sg-rr/2; lids=np.maximum(lids,e(t-(.7+.42*q))*(t<5)*(abs(q)<5.2))
        lid=lids*mask
        eyes_=[E] if kind=='side' else [E-f*rr/2,E+f*rr/2] if kind=='front' else []
        dk=np.zeros_like(s)
        for q in eyes_:
            s2=(xx-q[0])*f[0]+(yy-q[1])*f[1]; t2=(xx-q[0])*n[0]+(yy-q[1])*n[1]; dk=np.maximum(dk,e(1-np.sqrt(((s2-(1.2 if kind=='side' else 0))/8.6)**2+((t2-.4)/6.2)**2)*1.0)*1.0)
        dk=np.clip(dk*4,0,1)
    big=np.dstack([up(rgb[:,:,j]*A,W,H) for j in range(3)]+[mask]); big[:,:,:3]=np.minimum(big[:,:,:3],big[:,:,3:4])
    out=np.zeros_like(big); add=arr(back[0]); fr=arr(front[0])
    ov=np.zeros_like(big); 
    if h:
        def lay(d,m,c): return np.dstack([c*m[:,:,None] if isinstance(c,np.ndarray) and c.ndim==3 else np.ones(m.shape+(3,))*np.array(c)*m[:,:,None],m])+d*(1-m[:,:,None])
        if kind!='back' : ov=lay(ov,lid,(.10,.11,.17))
        if kind=='back' and climb: ov=over(ov,arr(c2[0]))
        ov=lay(ov,band[0],INK); ov=lay(ov,band[1],band[2]); ov=over(ov,fr)
    dn=lambda a:a.reshape(H,S,W,S,4).mean((1,3))
    if h and kind!='back': rgb=rgb*(1-.62*(dn(np.dstack([dk]*4))[:,:,3]*dark)[:,:,None])
    st=straps(img,A,W,H,k,(E-(f*4+n*2)) if h else None)
    base=np.dstack([rgb*A[:,:,None],A])   # the original pixels stay sharp
    base=over(base,dn(st)) if st is not None else base; r=over(over(dn(add),base),dn(ov)); a=r[:,:,3:4]; r[:,:,:3]=np.where(a>0,r[:,:,:3]/np.maximum(a,1e-6),0)
    if flip: r=r[:,::-1]
    Image.fromarray((np.clip(r,0,1)*255+.5).astype(np.uint8)).save(os.path.join(OUT,k+'.png'))
if __name__=='__main__':
    ks=[f[len(B):-4] for d in('big','small') for f in glob.glob(B+d+'/*.png')]
    for d in('big','small'): os.makedirs(os.path.join(OUT,d),exist_ok=True)
    for k in ks: paint(k)
    print(len(ks))
