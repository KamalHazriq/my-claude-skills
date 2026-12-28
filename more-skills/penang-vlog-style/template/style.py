"""The look: film glow + grain, camcorder shots, black-and-white freezes, whip cuts, beat punches, and all animated text.
Everything works on float RGB pictures (0..1) of any size."""
import numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
RED=np.array([.90,.085,.10],np.float32);WHITE=np.array([1.,.995,.975],np.float32);AMBER=np.array([1.,.62,.16],np.float32);YEL=np.array([1.,.835,.13],np.float32)
import os
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','')
clip=lambda v:float(min(1,max(0,v)));out3=lambda t:1-(1-clip(t))**3;out5=lambda t:1-(1-clip(t))**5
# ------------------------------------------------------------------ picture
_vg={}
def film(x,i,seed,amt=1.):
    h,w=x.shape[:2];K=w/1280;s=cv2.resize(x,(w//int(4*max(1,K)),h//int(4*max(1,K))),interpolation=cv2.INTER_AREA);l=s.max(-1,keepdims=True)
    hi=s*np.clip((l-.70)/.3,0,1);b=cv2.GaussianBlur(hi,(0,0),11)*np.float32(.045);Y=cv2.resize(cv2.GaussianBlur(s@np.array([.2126,.7152,.0722],np.float32),(0,0),6),(w,h),interpolation=cv2.INTER_LINEAR)[...,None];b=cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR)*amt
    x=1-(1-np.clip(x,0,1))*(1-b);y=(x@np.array([.2126,.7152,.0722],np.float32))[...,None]
    x=x+.16*amt*np.clip(y-Y,-.25,.25)*4*y*(1-y)                      # clearer detail instead of glow; no colour is added
    x=x+.02*amt*(x-.5)*4*x*(1-x)
    if (h,w) not in _vg:
        Y,X=np.mgrid[0:h,0:w].astype(np.float32);d=((X/w-.5)**2+(Y/h-.5)**2)*2;_vg[h,w]=(1-.11*d**1.3)[...,None]
        r=np.random.default_rng(1);_vg['g',h,w]=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(900,1500)).astype(np.float32),(0,0),.8),(int(1500*K),int(900*K)),interpolation=cv2.INTER_LINEAR)
    G=_vg['g',h,w];r=np.random.default_rng(seed*7919+i);a,c=r.integers(0,G.shape[0]-h+1),r.integers(0,G.shape[1]-w+1)
    return np.clip(x*_vg[h,w]+(G[a:a+h,c:c+w]*.015*amt)[...,None]*(1.15-y),0,1)
def cam(p,stamp,W,H):
    """4:3 camcorder picture in the middle, with the real date and time in orange."""
    w=H*4//3;K=W/1280;p=cv2.resize(p.astype(np.float32),(w,H),interpolation=cv2.INTER_AREA if p.shape[1]>w else cv2.INTER_CUBIC);s=cv2.resize(p,(w//int(2.2*K+.5),H//int(1.6*K+.5)),interpolation=cv2.INTER_AREA);s=cv2.resize(s,(w,H),interpolation=cv2.INTER_LINEAR);p=.45*p+.55*s
    d=max(1,int(1.6*K));p[:,d:,0]=p[:,:-d,0].copy();p[:,:-d,2]=p[:,d:,2].copy();y=(p@np.array([.2126,.7152,.0722],np.float32))[...,None];p=np.clip(y+(p-y)*1.28,0,1);p=np.clip(p+.13*(p-.45)*4*p*(1-p),0,1);p[(np.arange(H)//max(1,int(2*K)))%2==0]*=.975
    f=np.zeros((H,W,3),np.float32);x0=(W-w)//2;f[:,x0:x0+w]=p
    a=line(stamp,SUBF,23*K,1.,1);put(f,a,x0+w-a.shape[1]-34*K,30*K-a.shape[0]*.2,AMBER,.92,sh=.5);return f
def bw(x):y=x@np.array([.30,.60,.10],np.float32);y=np.clip(y+.16*(y-.47)*4*y*(1-y),0,1);return (y[...,None]*np.array([.985,.98,1.0],np.float32)).astype(np.float32)
def zoom(x,z,dx=0,dy=0,rot=0):
    if abs(z-1)<1e-4 and not dx and not dy and not rot:return x
    h,w=x.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,z);M[:,2]+=(dx,dy);return cv2.warpAffine(x,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def whip(x,t,d=1):
    """t 0..1 = how much whip is left. Slides and smears sideways."""
    w=x.shape[1];x=np.roll(x,int(d*t**1.5*w*.55),1);k=int(t*w*.16);return cv2.blur(x,(k|1,1)) if k>2 else x
# ------------------------------------------------------------------ text
@lru_cache(512)
def glyph(t,font,size,st=1.,thick=0):
    f=ImageFont.truetype(FD+font,max(4,int(round(size))));b=f.getbbox(t);p=int(size*.35)+3;W=int(max(b[2],f.getlength(t))-min(0,b[0]))+2*p;H=int(size*1.75)+p
    im=Image.new('L',(W,H),0);ImageDraw.Draw(im).text((p-min(0,b[0]),int(size*1.15)),t,255,font=f,anchor='ls',stroke_width=0);a=np.asarray(im,np.float32)/255
    if thick:a=np.maximum(a,cv2.GaussianBlur(cv2.dilate(a,np.ones((thick*2+1,)*2)),(0,0),.5)*.95)
    if st!=1:a=cv2.resize(a,(int(W*st),H),interpolation=cv2.INTER_AREA)
    return a,p*st,f.getlength(t)*st
def layout(t,font,size,st=1.,tr=0):
    f=ImageFont.truetype(FD+font,max(4,int(round(size))));X=[];x=0
    for i,c in enumerate(t):X.append(x);x+=f.getlength(c)*st+tr+((f.getlength(t[i:i+2])-f.getlength(c)-f.getlength(t[i+1]))*st if i+1<len(t) else -tr)
    return X,x
def line(t,font,size,st=1.,tr=0,prog=None,roll=0):
    """Alpha picture of a line. prog(i)->0..1 raises letter i from behind an invisible edge."""
    X,w=layout(t,font,size,st,tr);p=int(size*.35)+3;H=int(size*1.75)+p;o=np.zeros((H,int(w+2*p*st)+4),np.float32);base=int(size*1.15);cut=base+int(size*.16)
    for i,c in enumerate(t):
        if c==' ':continue
        u=1. if prog is None else prog(i)
        if u<=0:continue
        a,px,_=glyph(c,font,size,st);x=int(round(X[i]+p*st-px));dy=int(round((1-u)*size*.95));h,g=a.shape;x0=max(0,x);x1=min(o.shape[1],x+g)
        if x1<=x0:continue
        b=np.zeros((H,g),np.float32);b[dy:]=a[:H-dy] if dy else a
        if u<1:b[cut:]=0
        o[:,x0:x1]=np.maximum(o[:,x0:x1],b[:,x0-x:x1-x])
    return o
def put(f,a,x,y,col,op=1.,sh=.55,soft=None):
    """Draw alpha picture a with its top left corner at x,y, with a soft shadow so it can be read on anything."""
    H,W=f.shape[:2];x,y=int(round(x)),int(round(y));K=W/1280;m=int(14*K);h,w=a.shape;b=cv2.copyMakeBorder(a,m,m,m,m,cv2.BORDER_CONSTANT);x-=m;y-=m
    x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w+2*m),min(H,y+h+2*m)
    if x1<=x0 or y1<=y0 or op<=0:return f
    r=f[y0:y1,x0:x1];b=b[y0-y:y1-y,x0-x:x1-x]
    if sh:s=np.clip(cv2.GaussianBlur(b,(0,0),5*K)*1.25+cv2.GaussianBlur(b,(0,0),1.6*K)*.5,0,1)[...,None]*sh*op;r=r*(1-s)
    q=b[...,None]*op;f[y0:y1,x0:x1]=r*(1-q)+col*q;return f
BLOCK=SCRIPT='Poppins-ExtraBold.ttf';SERIF=SUBF=ITAL='Poppins-Bold.ttf'       # one font family for the whole video
TITLE,TIME,BIG,SMALL,SUBS=50,23,104,36,34                                      # the only text sizes (for a 720 high picture)
def block_size(t,want,room,st=1.12,tr=0):
    w=layout(t,BLOCK,100,st,0)[1]/100;return min(want,(room-tr*len(t))/w)
def edge(f,t,d,L,R,y=.075,x='l',time=TIME):
    """PLACE NAME, always the same size and look: white name, yellow time under it. Letters rise one by one.
    y = top of the text, x = l / c / r side of the picture."""
    H,W=f.shape[:2];K=W/1280;m=48*K;end=clip((d-t)/.22);S=TITLE*K;T=TIME*K;cap=.70;op=min(1,end*1.6);fade=1-(1-end)**2;base=y*H+cap*S;n=0
    pr=lambda n0,st,du:(lambda i:min(out5((t-n0-st*i)/du),fade))
    def draw(txt,s,trk,by,p,col,font):
        hrt=txt.endswith(' <3');txt=txt[:-3] if hrt else txt;hw=s*1.15 if hrt else 0;w=layout(txt,font,s,1.,trk)[1]+hw;X=m if x=='l' else W-m-w if x=='r' else (W-w)/2
        put(f,line(txt,font,s,1.,trk,p),X-int(s*.35)-3,by-int(s*1.15),col,op,sh=.75)
        if hrt:heart(f,X+w-hw*.40,by-s*.35,s*.80*(out5((t-.45)/.3)*(1+.10*max(0,np.sin(t*7))**3)),op)
    for r in L.split(' ~ '):draw(r,S,-.012*S,base,pr(.02*n,.020,.38),WHITE,BLOCK);base+=1.02*S;n+=len(r)
    if R:draw(R,T,.4*K,base-1.02*S+.42*S+cap*T,pr(.18,.015,.35),YEL,SUBF)
    return f
def heart(f,cx,cy,s,op=1.,col=(1.,.22,.33)):
    if s<4:return f
    n=int(s*1.3)|1;q=np.linspace(-1.3,1.3,n*3);X,Y=np.meshgrid(q,-q);a=((X*X+Y*Y-1)**3-X*X*Y**3<=0).astype(np.float32);a=cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA)
    return put(f,a,cx-n/2,cy-n/2,np.array(col,np.float32),op,sh=.5)
def big(f,t,rows,sub,y=.5,hold=False):
    """The one big title: white, centred, small yellow line under it. Same size everywhere."""
    H,W=f.shape[:2];K=W/1280;S=BIG*K;L=[r.strip() for r in rows.split(' ~ ')];hh=len(L)*.72*S+(len(L)-1)*.26*S+(.95*SMALL*K+.34*S if sub else 0);by=y*H-hh/2+.72*S;n=0
    for r in L:
        w=layout(r,BLOCK,S,1.,-.012*S)[1];put(f,line(r,BLOCK,S,1.,-.012*S,lambda i:out5((t-.025*(n+i))/.42)),W/2-w/2-int(S*.35)-3,by-int(S*1.15),WHITE,1.,sh=.75);by+=.98*S;n+=len(r)
    if sub and t>.3:
        s=SMALL*K;w=layout(sub,SUBF,s,1.,.6*K)[1];put(f,line(sub,SUBF,s,1.,.6*K,lambda i:out5((t-.3-.018*i)/.38)),W/2-w/2-int(s*.35)-3,by-.98*S+.34*S+.72*s-int(s*1.15),YEL,1.,sh=.8)
    return f
def page(f,t,rows,sub,dim=.34):
    """Full-page title on the darkened picture."""
    return big(f*(1-(1-dim)*out3(t/.25)),t,rows,sub)
def script(f,t,txt,cx,cy,size,op=1.,col=None):
    """Handwriting that writes itself from left to right."""
    K=f.shape[1]/1280;a,p,w=glyph(txt,SCRIPT,size,1.);u=out3(t/.55);g=a.shape[1];e=np.clip((u*(g+.25*g)-np.arange(g)-np.linspace(0,1,1))/(.22*g),0,1).astype(np.float32);return put(f,a*e[None],cx-g/2,cy-size*1.15+size*.30,YEL if col is None else col,op,sh=.8)
def hit(f,t,name,sub,y=.47,hold=False,**k):return big(f,t,name,sub,y)
def hook(f,t,W_,cx=.5,y=.84,size=60):
    """Opening words, stacked beside the bride: every word appears exactly when it is said."""
    H,W=f.shape[:2];K=W/1280;S=size*K
    for j,(R,z) in enumerate(((W_[:-1],1.),(W_[-1:],1.28))):
        s=S*z;sp=s*.28;w=[layout(q,BLOCK,s,1.,0)[1] for q,_ in R];x=cx*W-(sum(w)+sp*(len(w)-1))/2;by=y*H+(0 if j==0 else S*1.22)
        for (q,a),v in zip(R,w):
            if t>=a-.02:put(f,line(q,BLOCK,s,1.,0),x-int(s*.35)-3,by-s*1.15+(1-out3((t-a+.034)/.12))*8*K,YEL,1.,sh=.95)
            x+=v+sp
    return f
def soft(f,t,big,sub,y=.8,size=58,cx=.5,d=1e9):
    """Small quiet title: fades in with wide letters, red handwriting under it."""
    H,W=f.shape[:2];K=W/1280;S=size*K;u=out3(t/.6);end=clip((d-t)/.5);tr=(5+3*u+.8*t)*K;w=layout(big,SERIF,S,1.,tr)[1];g=line(big,SERIF,S,1.,tr);b=(1-u)*6*K
    if b>.4:g=cv2.GaussianBlur(g,(0,0),b)
    put(f,g,W*cx-w/2-int(S*.35)-3,y*H-S*1.15+S*.36,WHITE,u*end,sh=.55)
    if sub and t>.3:script(f,(t-.3)*.8,sub,W*cx,y*H+S*1.12,S*1.35,end)
    return f
def sub(f,t,d,txt,mid=None,wide=.74,at=None):
    """Yellow subtitle. The whole line is there on the frame where the voice starts and leaves when it stops. at=(x,y) puts it somewhere else."""
    H,W=f.shape[:2];K=W/1280;S=SUBS*K;tr=.2*K;ws=txt.split();L=[txt]
    if layout(txt,SUBF,S,1.,tr)[1]>W*wide and len(ws)>1:
        k=min(range(1,len(ws)),key=lambda i:abs(len(' '.join(ws[:i]))-len(' '.join(ws[i:]))));L=[' '.join(ws[:k]),' '.join(ws[k:])]
    op=clip((d-t)/.07);u=1.                                           # full strength on the very first frame: no fade in
    for j,l in enumerate(L):
        w=layout(l,SUBF,S,1.,tr)[1];x=(at[0] if at else .5)*W-w/2;y=(at[1]*H if at else H-50*K)-(len(L)-1-j)*S*1.14;a=line(l,SUBF,S,1.,tr);o=cv2.dilate(a,np.ones((3,3)),iterations=max(1,int(round(1.3*K))))
        px,py=x-int(S*.35)-3,y-S*1.15+(1-u)*6*K;put(f,o,px,py,np.zeros(3,np.float32),op*.92,sh=.6);put(f,a,px,py,YEL,op,sh=0)
    return f
