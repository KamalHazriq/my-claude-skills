"""Sound for the vlog: t.json + songs.json -> a.wav (about -15 LUFS). Run after build.py, on its own (it uses a lot of memory).
Levels: music -22 dB, and 13 dB lower while someone talks; speech -17 dB; background sound of clips quiet but always there."""
import json,re,subprocess as sp,sys,wave,numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor as TP
import importlib.util
HERE=Path(__file__).resolve().parent;SR=48000;O=json.load(open('t.json'));SG=json.load(open('songs.json'));D=O[-1]['t']+O[-1]['d'];N=int(D*SR);mus=np.zeros((N,2),np.float32);vo=np.zeros(N,np.float32);fx=np.zeros(N,np.float32);rng=np.random.default_rng(7)
def lp(x,k):c=np.cumsum(np.r_[np.zeros(k),x]);return (c[k:]-c[:-k])/k
def dec(f,ch,*a,af=None):return np.frombuffer(sp.run(['ffmpeg','-v','error','-nostdin',*a,'-i',f,*(['-af',af] if af else []),'-vn','-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(np.float32)
def add(b,t,x,g=1):i=max(0,int(t*SR));x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
def noise(d,k,k2,e):t=np.arange(int(SR*d))/SR;n=rng.standard_normal(len(t)+k2);return (lp(n,k)[:len(t)]-lp(n,k2)[:len(t)])*np.exp(-t*e)
def shutter():o=np.zeros(int(.16*SR));a,b=noise(.05,2,12,60)*1.4,noise(.06,2,14,50)*1.1;o[:len(a)]+=a;i=int(.07*SR);o[i:i+len(b)]+=b;return o
FILES=dict(slam=['slam_03.ogg','explosion.ogg'],hit=['hit_02.ogg'],swish=['swish-3.wav'],swish2=['swish-9.wav']);_c={}
def sfx(n):   # a name from FILES, 'shutter', or the path of your own sound
  if n not in _c:
    if n=='shutter':o=shutter()
    else:
      Y=[dec(str(HERE/'sfx'/f) if n in FILES else f,1)[:int((1.6 if n in FILES else 4)*SR)] for f in FILES.get(n,[n])];Y=[y/(np.abs(y).max()+1e-6) for y in Y];o=np.zeros(max(map(len,Y)))
      for i,y in enumerate(Y):o[:len(y)]+=y*(1 if i==0 else .5)
    o=o[max(0,int(np.argmax(np.abs(o)>.05))-60):];k=min(2000,len(o));o[-k:]*=np.linspace(1,0,k);_c[n]=o/(np.abs(o).max()+1e-6)*1.4
  return _c[n]
seg=[]
for c in O:
  if 'music' in c:
    if seg and seg[-1][2] is None:seg[-1][2]=c['t']
    if c['music']:seg.append([c['music'],c['t'],None])
if seg and seg[-1][2] is None:seg[-1][2]=D
pos={}
for m,a,b in seg:
  n,_,o=m.partition('@');s=pos.get(n,0) if o=='+' else float(o or 0);pos[n]=s+b-a;Ln=int((b-a)*SR)
  x=dec(SG[n]['path'],2,'-ss',f'{max(0,s):.3f}','-t',f'{b-a:.3f}').reshape(-1,2)[:Ln].copy();x*=.1/np.sqrt((x**2).mean()+1e-9)
  k=int(.02*SR if not s else .25*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=min(len(x),int((3.2 if b>=D-.01 else .6)*SR));x[-k:]*=np.linspace(1,0,k)[:,None];add(mus,a+max(0,-s),x);print(f'{n} {a:.1f}-{b:.1f} s, from song time {s:.1f}','(song too short)' if len(x)<Ln-100 else '')
env=np.ones(N,np.float32)
for c in O:
  for a,b,_ in c.get('sub',[]):env[max(0,int((c['t']+a-.15)*SR)):int((c['t']+b+.2)*SR)]*=.22
  if c.get('nomusic'):env[int(c['t']*SR):int((c['t']+c['d'])*SR)]=0
  if 'quiet' in c:env[int((c['t']+c['quiet'])*SR):int((c['t']+c['d'])*SR)]=0   # music stops this many seconds into the clip
e=np.convolve(env[::48],np.ones(300)/300,'same');mus*=np.interp(np.arange(N)/48,np.arange(len(e)),e).astype(np.float32)[:,None]
spec=importlib.util.spec_from_file_location('b',HERE/'build.py');bd=importlib.util.module_from_spec(spec);spec.loader.exec_module(bd)
def one(c):   # amb = how loud the clip's own sound is: .1-.5 background, .9-1.2 speech, 0 off
  A=c.get('amb',1 if c.get('sub') else .3)
  if c.get('p') or not c['f'] or not A:return
  s=c.get('speed',1);y=dec(bd.find(c['f']),1,'-ss',str(c['ss']),'-t',str(c['src']*s),af='highpass=f=100'+(',afftdn=nr=10' if A>=.9 else '')+(f',atempo={max(.5,s)}' if s!=1 else ''))[:int(c['src']*SR)].copy()
  if len(y)<9600:return
  z=np.sqrt(np.maximum(lp(y**2,4800)[::4800],0));y=np.tanh(y*min(14,(.16 if A>=.9 else .1)*A/(np.percentile(z,85)+1e-6)));k=int(.06*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);return c['t'],y
with TP(4) as ex:
  for r in ex.map(one,O):
    if r:add(vo,*r)
for c in O:
  for t,n,g in c.get('fx',[]):add(fx,c['t']+t,sfx(n),g*.42)
  if c.get('tr'):add(fx,c['t']-(.13 if c['tr']=='w' else .16),sfx('swish2' if c['tr']=='w' else 'swish'),.2)
m=np.tanh((mus*.8+(fx+vo)[:,None])*1.15);w=wave.open('mix.wav','wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((m*32000).astype('<i2').tobytes());w.close()
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.70:level=false:attack=3:release=60','-c:a','pcm_s16le','a.wav']);print('a.wav',round(D,2),'s')
