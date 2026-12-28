"""Colour: one base curve for the flat 10-bit clips + a small scene adjustment + one light look.
Offsets are added BEFORE the curve (in a log image, adding = changing light colour / exposure)."""
import numpy as np
PX=np.array([0,.05,.08,.12,.16,.25,.40,.55,.65,.75,.85,.94,1.0]); PY=np.array([.004,.014,.028,.060,.103,.222,.432,.640,.748,.826,.896,.958,.986])
def _pchip(x):
    h=np.diff(PX);d=np.diff(PY)/h;m=np.empty_like(PX);m[0]=d[0];m[-1]=d[-1]
    w1=2*h[1:]+h[:-1];w2=h[1:]+2*h[:-1];m[1:-1]=(w1+w2)/(w1/d[:-1]+w2/d[1:])
    i=np.clip(np.searchsorted(PX,x)-1,0,len(h)-1);t=(x-PX[i])/h[i]
    return (2*t**3-3*t**2+1)*PY[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*PY[i+1]+(t**3-t**2)*h[i]*m[i+1]
W=np.array([.2126,.7152,.0722])
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def sat(c,s):
    y=(c@W)[...,None]; o=y+(c-y)*s
    ch=np.ptp(c,axis=-1,keepdims=True); k=1-.5*ss(.35,.75,ch)       # already-strong colours get less boost
    return y+(c-y)*(1+(s-1)*k)
def base(x): return np.clip(sat(_pchip(np.clip(x,0,1)),1.22),0,1)
def look(c):
    """One look for everything: clean dark parts (no blue shadows), a little more life in skin and food, then contrast. No tint is added."""
    c=np.asarray(c);T=c.dtype if c.dtype==np.float32 else np.float64;y=(c@W.astype(T))[...,None];r,gg,b=c[...,:1],c[...,1:2],c[...,2:]
    d=r-b;h=(gg-b)/np.maximum(d,1e-3);m=ss(.06,.16,d)*ss(.10,.28,h)*(1-ss(.72,.92,h))                        # skin and food: red > green > blue
    k=(1-.50*(1-ss(.05,.24,y))*(1-m))*(1+.12*m);c=y+(c-y)*k+.012*m
    return np.clip(c+.15*(c-.42)*4*c*(1-c),0,1).astype(T)
# scene: (R,G,B offset, exposure offset, extra saturation)
# measured in every clip: walls, tables and shirts that are really white must look white
SC={};LIFT={};DEEP={};WALL=[]   # filled from trip.json by build.py
def wall_gain(x,box=(.45,.12,.72,.40),target=(1.012,1.0,.985),amount=.80):
    """For a white wall, so measure it on each frame and cancel its colour."""
    h,w=x.shape[:2]; a,b,c,d=box; m=np.median(x[int(b*h):int(d*h):4,int(a*w):int(c*w):4].reshape(-1,3),0)
    g=np.array(target)*(m@W)/np.maximum(m,1e-3); return np.clip(1+(g-1)*amount,.75,1.30)
def apply_wall(x,g):
    hi=ss(.90,1.0,x.min(-1,keepdims=True)); y=np.clip(x*(g*(1-hi)+hi),0,1)
    ch=np.ptp(y,axis=-1,keepdims=True); lum=(y@W)[...,None]          # bright, nearly-white areas (wall): soften leftover tint
    k=.65*ss(.45,.65,lum)*(1-ss(.10,.24,ch)); y=lum+(y-lum)*(1-k); return look(np.clip(y,0,1))
def apply(x,clip,flat,params=None):
    r,g,b,e,s=params or SC.get(clip,(0,0,0,0,1))
    keep=1-ss(.86,.97,x.min(-1,keepdims=True))                      # pure white stays pure white
    x=np.clip(x+(np.array([r,g,b])+e)*keep,0,1)
    c=base(x) if flat else x
    if clip in DEEP:lo,hi,p=DEEP[clip];c=np.clip(sat(np.clip((x-lo)/(hi-lo),0,1)**p,1.18),0,1)      # bright stage: keep the detail in the light parts so the couple stands out
    c=np.clip(sat(c,s),0,1)
    if clip in LIFT:c=c**LIFT[clip]
    return look(c)
def cube(path,f,n=33):
    a=np.linspace(0,1,n);B,G,R=np.meshgrid(a,a,a,indexing='ij');o=f(np.stack([R,G,B],-1).reshape(-1,3))
    with open(path,'w') as h: h.write(f'LUT_3D_SIZE {n}\n'); h.writelines('%.6f %.6f %.6f\n'%tuple(v) for v in o)
