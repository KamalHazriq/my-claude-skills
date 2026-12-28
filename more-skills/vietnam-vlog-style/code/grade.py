"""Cinematic grade: match every clip first (exposure, black/white, white balance), then one shared film look. Output: one .cube per clip."""
import numpy as np,subprocess as sp,sys
HDR="scale=720:1280:flags=area,zscale=t=linear:npl=340,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=mobius:param=0.4:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
LW=np.array([.2126,.7152,.0722])
def frames(p,ss,d,hdr=False,n=5,vf=''):
  O=[]
  for i in range(n):
    r=sp.run(['ffmpeg','-v','error','-nostdin','-threads','2','-ss',f'{ss+d*(i+.5)/n:.2f}','-i',p,'-frames:v','1','-vf',(HDR if hdr else '')+vf+'scale=90:160','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if len(r)==90*160*3:O.append(np.frombuffer(r,np.uint8).reshape(-1,3)/255.)
  return np.concatenate(O)
def params(x):
  y=x@LW;lo,md,hi=np.percentile(y,[1,50,99]);night=md<.30
  s=x.max(1)-x.min(1);m=(s<.13)&(y>.2)&(y<.9);w=np.ones(3)
  if m.mean()>.04 and not night:
    a=x[m].mean(0);w=np.clip((a.mean()/a)**(.95 if m.mean()>.7 else .35),.91 if m.mean()>.7 else .975,1.09 if m.mean()>.7 else 1.025)
  hm=(s<.12)&(y>.55)                      # fog, cloud, white wall: make it truly neutral
  if hm.mean()>.3 and not night:
    a=x[hm].mean(0);w=np.clip((a.mean()/a)**.9,.92,1.08)
  b=min(lo,.07)*.8;h=max(hi,.80) if not night else max(hi,.92);t=np.clip(md,.40,.50);q=np.clip((md-b)/(h-b),.05,.95)
  g=1. if night else float(np.clip(np.log((t-.02)/.96)/np.log(q),.74,1.05))
  return dict(w=w,b=b,h=h,g=g,night=bool(night),md=round(float(md),3))
def look(x,P,k=1.):
  x=np.clip((x*P['w']-P['b'])/(P['h']-P['b']),0,1.25);x=np.where(x>.86,.86+.14*(1-np.exp(-(x-.86)/.14)),x)**P['g']
  # film contrast on brightness, a little per colour
  S=lambda v:v+.44*(v-.46)*v*(1-v)*1.35
  y=(x@LW)[...,None];x=S(x)*.45+x*(S(y)/np.maximum(y,1e-4))*.55;x=np.clip(x,0,1)
  mx=x.max(-1);mn=x.min(-1);c=mx-mn;r,g,b=x[...,0],x[...,1],x[...,2];d=np.maximum(c,1e-6)
  H=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
  def bump(c0,w0,soft):
    q=np.abs((H-c0+180)%360-180);return np.clip(1-(q-w0)/soft,0,1)
  sk=bump(22,12,12);yl,gr,bl=bump(54,10,14),bump(112,38,24),bump(222,28,24)
  sat=np.where(mx>0,c/np.maximum(mx,1e-6),0);H=H+gr*7-bl*3
  sat=sat*(1-.34*yl-.24*gr-.10*bl);sat=np.where(sat>.75,.75+(sat-.75)*.55,sat);v=mx*(1-.05*gr*sat-.08*bl*sat+.07*sk*np.clip(sat*2,0,1)*(1-mx))
  h6=(H%360)/60;i=np.floor(h6).astype(int)%6;f=h6-np.floor(h6);p=v*(1-sat);q=v*(1-sat*f);t=v*(1-sat*(1-f))
  z=np.stack([np.choose(i,[v,q,p,p,t,v]),np.choose(i,[t,v,v,q,p,p]),np.choose(i,[p,p,t,v,v,q])],-1)
  Y=(z@LW)[...,None];sh=(1-Y)**2.2;hl=Y**2
  z=z+sh*np.array([-.020,.004,.022])*k+hl*np.array([.004,.000,-.003])*k       # cool shadows, only slightly warm lights
  z=z*.955+.024                                                                # soft film black and white
  return np.clip(z,0,1)
def cube(P,fn,N=33):
  a=np.linspace(0,1,N);B,G_,R=np.meshgrid(a,a,a,indexing='ij');z=look(np.stack([R,G_,B],-1).reshape(-1,3),P)
  open(fn,'w').write(f'LUT_3D_SIZE {N}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(v) for v in z)+'\n')
def fin(l):   # lut, soft glow on lights, light vignette, fine grain
  return f"lut3d=file={l}:interp=tetrahedral,format=gbrp,split[a][b];[b]scale=180:320,curves=all='0/0 0.72/0 1/1',gblur=sigma=7,scale=720:1280:flags=bilinear[c];[a][c]blend=all_mode=screen:all_opacity=0.30,vignette=angle=0.30,format=yuv420p,noise=c0s=5:c0f=t+u"
def tweak(P,x,o):   # small per-clip correction: w = colour balance, g = brighter below 1, sky = make the bright sky neutral grey
  P=dict(P);
  if 'sky' in o:
    y=x@LW;m=y>np.percentile(y,60);a=x[m].mean(0);P['w']=np.clip((a@LW/a)**o['sky'],.72,1.3)
  if 'w' in o:P['w']=np.asarray(P['w'])*np.array(o['w'])
  if 'g' in o:P['g']=P['g']*o['g']
  return P
