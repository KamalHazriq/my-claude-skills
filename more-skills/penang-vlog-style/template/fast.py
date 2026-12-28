"""Speed only, used for the 4K final: the same maths as style.py and wall.py, done in thin strips on all processor cores.
The look is decided in those files, not here."""
import numpy as np,cv2,style as fx,wall,grade as g
from concurrent.futures import ThreadPoolExecutor
POOL=ThreadPoolExecutor(10);ROWS=48;LUM=np.array([.2126,.7152,.0722],np.float32);GW=g.W.astype(np.float32);_buf={}
def buf(name,shape,dt=np.float32):
    k=(name,shape);b=_buf.get(k)
    if b is None:b=_buf[k]=np.empty(shape,dt)
    return b
def strips(h,f):list(POOL.map(lambda a:f(a,min(h,a+ROWS)),range(0,h,ROWS)))
def film(x,i,seed,amt=1.):
    h,w=x.shape[:2];K=w/1280
    if (h,w) not in fx._vg:fx._film(np.zeros((h,w,3),np.float32),0,0)
    s=cv2.resize(x,(w//int(4*max(1,K)),h//int(4*max(1,K))),interpolation=cv2.INTER_AREA);l=s.max(-1,keepdims=True)
    hi=s*np.clip((l-.70)/.3,0,1);b=cv2.GaussianBlur(hi,(0,0),11)*np.float32(.045);b=(b*amt).astype(np.float32);Y=cv2.resize(cv2.GaussianBlur(s@LUM,(0,0),6),(w,h),dst=buf('yb',(h,w)),interpolation=cv2.INTER_LINEAR)
    B=cv2.resize(b,(w,h),dst=buf('b',(h,w,3)),interpolation=cv2.INTER_LINEAR);G=fx._vg['g',h,w];V=fx._vg[h,w];r=np.random.default_rng(seed*7919+i);a,c=r.integers(0,G.shape[0]-h+1),r.integers(0,G.shape[1]-w+1);o=buf('film',(h,w,3))
    def f(p,q):
        z=1-(1-np.clip(x[p:q],0,1))*(1-B[p:q]);y=(z@LUM)[...,None]
        z=z+.16*amt*np.clip(y-Y[p:q,:,None],-.25,.25)*4*y*(1-y);z=z+.02*amt*(z-.5)*4*z*(1-z)
        np.clip(z*V[p:q]+(G[a+p:a+q,c:c+w]*.015*amt)[...,None]*(1.15-y),0,1,out=o[p:q])
    strips(h,f);return o
def bw(x):
    o=buf('bw',x.shape);C=np.array([.985,.98,1.0],np.float32);D=np.array([.30,.60,.10],np.float32)
    def f(p,q):y=x[p:q]@D;y=np.clip(y+.16*(y-.47)*4*y*(1-y),0,1);o[p:q]=y[...,None]*C
    strips(len(x),f);return o
def cam(p,stamp,W,H):
    w=H*4//3;K=W/1280;p=cv2.resize(np.ascontiguousarray(p),(w,H),interpolation=cv2.INTER_AREA if p.shape[1]>w else cv2.INTER_CUBIC);s=cv2.resize(p,(w//int(2.2*K+.5),H//int(1.6*K+.5)),interpolation=cv2.INTER_AREA);s=cv2.resize(s,(w,H),interpolation=cv2.INTER_LINEAR)
    d=max(1,int(1.6*K));x0=(W-w)//2;F=buf('cam',(H,W,3));dark=((np.arange(H)//max(1,int(2*K)))%2==0)
    def f(a,b):
        z=.45*p[a:b]+.55*s[a:b];z[:,d:,0]=z[:,:-d,0].copy();z[:,:-d,2]=z[:,d:,2].copy();y=(z@LUM)[...,None];z=np.clip(y+(z-y)*1.28,0,1);z=np.clip(z+.13*(z-.45)*4*z*(1-z),0,1);z[dark[a:b]]*=.975
        F[a:b]=0;F[a:b,x0:x0+w]=z
    strips(H,f);a=fx.line(stamp,fx.SUBF,23*K,1.,1);fx.put(F,a,x0+w-a.shape[1]-34*K,30*K-a.shape[0]*.2,fx.AMBER,.92,sh=.5);return F
def wfix(x):
    x=x.astype(np.float32,copy=False);h,w=x.shape[:2];s=cv2.resize(x,(192,round(192*h/w)),interpolation=cv2.INTER_AREA);r,gg,b=[s[...,i] for i in range(3)];l=s@GW
    warm=(r>gg*1.17)|((r>b*1.22)&(gg>b*1.10));blue=(b>r*1.9);m=((l>.26)&~warm&~blue).astype(np.float32)*np.clip((l-.26)/.2,0,1)+1e-4*(l>.12)
    B=lambda v:cv2.GaussianBlur(v,(0,0),8);m=m.astype(np.float32);c=np.dstack([B(m*s[...,i]) for i in range(3)])/np.maximum(B(m),1e-7)[...,None]
    t=np.array([1.,1.,1.],np.float32)*(c@GW)[...,None]/np.maximum(c,1e-3);t=np.clip(1+(t-1)*.95,.62,1.65);T=cv2.resize(cv2.GaussianBlur(t,(0,0),5),(w,h),interpolation=cv2.INTER_CUBIC);o=buf('wall',(h,w,3))
    def f(p,q):
        x_=x[p:q];t=T[p:q];hi=np.clip((x_.min(-1,keepdims=True)-.93)/.07,0,1);y=np.clip(x_*(t*(1-hi)+hi)*1.05,0,1);yy=(y@GW)[...,None];ch=y.max(-1,keepdims=True)-y.min(-1,keepdims=True)
        k=.6*g.ss(.40,.62,yy)*(1-g.ss(.08,.20,ch));y=yy+(y-yy)*(1-k)
        pk=np.clip((y[...,0]-y[...,1])/.03,0,1)*np.clip((y[...,2]-y[...,1]+.035)/.03,0,1)*np.clip((.30-ch[...,0])/.08,0,1)*np.clip((yy[...,0]-.42)/.12,0,1);y=yy+(y-yy)*(1-.8*pk[...,None])
        cy=np.clip((y[...,1]-y[...,0])/.03,0,1)*np.clip((y[...,2]-y[...,0])/.03,0,1)*np.clip((.42-ch[...,0])/.08,0,1)*np.clip((yy[...,0]-.36)/.12,0,1);y=yy+(y-yy)*(1-.85*cy[...,None])
        c=np.clip(yy+(y-yy)*(1-.30*np.clip((ch-.42)/.25,0,1)),0,1);o[p:q]=g.look(c.astype(np.float32))
    strips(h,f);return o
def to16(y):
    o=buf('u16',y.shape,np.uint16)
    def f(p,q):o[p:q]=np.clip(y[p:q],0,1)*65535+.5
    strips(len(y),f);return o
def from16(b,h,w):
    a=np.frombuffer(b,np.uint16).reshape(h,w,3);o=buf('in',(h,w,3))
    def f(p,q):o[p:q]=a[p:q]*np.float32(1/65535)
    strips(h,f);return o
def install():
    fx._film=fx.film;fx.film=film;fx.bw=bw;fx.cam=cam;wall.fix=wfix
