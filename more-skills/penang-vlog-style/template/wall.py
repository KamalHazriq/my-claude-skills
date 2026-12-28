"""Morning clips 0119-0122: the wall is really white, but the light on it is cyan in one place and pink in another.
So measure the wall colour locally, everywhere in the picture and on every frame, and cancel it."""
import numpy as np,cv2,grade as g
def fix(x):
    x=x.astype(np.float32);h,w=x.shape[:2];s=cv2.resize(x,(192,round(192*h/w)),interpolation=cv2.INTER_AREA);r,gg,b=[s[...,i] for i in range(3)];l=s@g.W.astype(np.float32)
    warm=(r>gg*1.17)|((r>b*1.22)&(gg>b*1.10));blue=(b>r*1.9);m=((l>.26)&~warm&~blue).astype(np.float32)*np.clip((l-.26)/.2,0,1)+1e-4*(l>.12)
    B=lambda v:cv2.GaussianBlur(v,(0,0),8);c=np.dstack([B(m*s[...,i]) for i in range(3)])/np.maximum(B(m),1e-7)[...,None]
    t=np.array([1.,1.,1.],np.float32)*(c@g.W.astype(np.float32))[...,None]/np.maximum(c,1e-3);t=np.clip(1+(t-1)*.95,.62,1.65);t=cv2.GaussianBlur(t,(0,0),5);t=cv2.resize(t,(w,h),interpolation=cv2.INTER_CUBIC)
    hi=np.clip((x.min(-1,keepdims=True)-.93)/.07,0,1);y=np.clip(x*(t*(1-hi)+hi)*1.05,0,1);yy=(y@g.W.astype(np.float32))[...,None];ch=y.max(-1,keepdims=True)-y.min(-1,keepdims=True)
    k=.6*g.ss(.40,.62,yy)*(1-g.ss(.08,.20,ch));y=yy+(y-yy)*(1-k)
    pk=np.clip((y[...,0]-y[...,1])/.03,0,1)*np.clip((y[...,2]-y[...,1]+.035)/.03,0,1)*np.clip((.30-ch[...,0])/.08,0,1)*np.clip((yy[...,0]-.42)/.12,0,1);y=yy+(y-yy)*(1-.8*pk[...,None])   # pink stains on the wall (skin is never pink-blue)
    cy=np.clip((y[...,1]-y[...,0])/.03,0,1)*np.clip((y[...,2]-y[...,0])/.03,0,1)*np.clip((.42-ch[...,0])/.08,0,1)*np.clip((yy[...,0]-.36)/.12,0,1);y=yy+(y-yy)*(1-.85*cy[...,None])   # last cyan bits
    st=1-.30*np.clip((ch-.42)/.25,0,1);return g.look(np.clip(yy+(y-yy)*st,0,1)).astype(np.float32)
