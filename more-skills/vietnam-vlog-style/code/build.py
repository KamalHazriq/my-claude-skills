"""timeline.py -> colour-graded frames + t.js for vlog.html. Run in the folder that holds timeline.py:
   python kit/build.py        720p frames for drafts
   python kit/build.py full   frames from the originals at full size, for the 4K final
Originals are only ever read. Frames go to frames/ and are reused when a clip has not changed."""
import json,os,re,subprocess as sp,sys,hashlib,math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor as T
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from grade import *;from beats import beats
from PIL import Image,ImageOps
FULL='full' in sys.argv;C=[];MEDIA=[];SONGS={};CARDS=[];FPS=30
def clip(f,ss,d,**o):C.append(dict(f=f,ss=ss,src=d,**o))
def photo(f,d,**o):C.append(dict(f=f,ss=0,src=d,p=1,**o))
def screen(g,d,**o):C.append(dict(f='',ss=0,src=d,g=g,**o))
exec(open('timeline.py',encoding='utf-8').read())
IDX={}
for m in MEDIA:
  for p in Path(m).rglob('*'):
    if p.is_file():IDX.setdefault(p.name.lower(),str(p))
VID=('.mov','.mp4','.m4v')
def find(f,ph=False):   # exact name, or the start of a name (a Live Photo has both a .JPG and a .MOV)
  if os.path.exists(f):return f
  m=[p for n,p in IDX.items() if n==f.lower()] or [p for n,p in sorted(IDX.items()) if n.startswith(f.lower()) and n.endswith(VID)!=ph];assert m,f'not found: {f}';return m[0]
def info(p):
  s=json.loads(sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,color_transfer:stream_side_data=rotation','-of','json',p],capture_output=True,text=True).stdout)['streams'][0]
  r=[abs(int(d['rotation'])) for d in s.get('side_data_list',[]) if 'rotation' in d];w,h=s['width'],s['height']
  return (h,w) if r and r[0]%180==90 else (w,h),s.get('color_transfer') in('arib-std-b67','smpte2084')
# ---- cuts land on the beat, big moments (drop=1) land on the song's drop
sj=Path('songs.json');SG=json.load(open(sj)) if sj.exists() else {}
for n,p in SONGS.items():
  if SG.get(n,{}).get('path')!=p:SG[n]=dict(beats(p),path=p);print('song',n,SG[n]['bpm'],'bpm',SG[n]['d'],'s')
json.dump(SG,open(sj,'w'))
ln=lambda c:c['src']+c.get('hold',0)
S=[i for i,c in enumerate(C) if 'music' in c]+[len(C)];mv=0
for a,b in zip(S,S[1:]):
  m=C[a]['music']
  if not m:continue
  n,op,o=re.match(r'([^@>]+)([@>]?)(.*)',m).groups();G=SG[n]['b'];k0=a
  if op=='>':k0=next(i for i in range(a,b) if C[i].get('drop'));C[a]['music']=f"{n}@{float(o)-sum(map(ln,C[a:k0])):.3f}";p=float(o)
  elif op=='@' and o!='+':p=float(o)
  else:continue
  for i in range(k0,b-1):
    c=C[i];d=ln(c)
    if not c.get('lock') and not c.get('g'):
      lo=max([s[1] for s in c.get('sub',[])]+[0])+.12;q=[x-p for x in G if abs(x-p-d)<=.42 and x-p>=min(lo,d)]
      if q:n2=min(q,key=lambda x:abs(x-d));c['src']=round(c['src']+n2-d,4);d=n2;mv+=1
    p+=d
t=0;bpm=128
for i,c in enumerate(C):
  if c.get('music') and SG.get(re.split('[@>]',c['music'])[0]):bpm=SG[re.split('[@>]',c['music'])[0]]['bpm']
  if c.get('g')=='collage' and 'tt' in c:c.setdefault('fx',[[x,'shutter',.4] for x in c['bt']])   # own photo times (bt) and title time (tt)
  elif c.get('g')=='collage':      # outro: slow then fast, title after the grid is full; quick: one photo per beat
    n=len(c['items']);bt=60/bpm*(1 if bpm>95 else .5);q=[0,*range(2,n+1)] if c.get('kind')=='quick' else [4*k if k<=n//2-1 else 4*(n//2-1)+2*(k-n//2+1) for k in range(n)];c['bt']=[round(k*bt,3) for k in q[:n]];c['tt']=round(math.ceil((q[n-1]+4)/4)*4*bt,3)
    c['src']=max(c['src'],round(c['tt']+(2 if c.get('kind')=='quick' else 6),3));c.setdefault('fx',[[x,'shutter',.4] for x in c['bt']])
  if c.get('g')=='card':c['k']=c.get('k',0);c.setdefault('fx',[[0,'slam',.4],[c['src']/3,'swish',.3],[c['src']*2/3,'swish',.3]])
  c['i'],c['d'],c['t']=i,round(ln(c),4),round(t,4);t+=c['d']
# ---- frames
def ff(*a):
  r=sp.run(['ffmpeg','-v','error','-nostdin','-y',*a],capture_output=True,text=True)
  if r.stderr:print(a[-1],r.stderr[-300:],flush=True)
def fin(l,w,h):   # colour file, soft glow on the lights, light dark corners, fine grain
  a,b=(180,320) if w<h else (320,180)
  return f"lut3d=file={l}:interp=tetrahedral,format=gbrp,split[a][b];[b]scale={a}:{b},curves=all='0/0 0.72/0 1/1',gblur=sigma=7,scale={w}:{h}:flags=bicubic[c];[a][c]blend=all_mode=screen:all_opacity=0.28,vignette=angle=0.28,format=yuv420p,noise=c0s=3:c0f=t+u"
def key(*a):return hashlib.md5(json.dumps(a).encode()).hexdigest()[:12]
def video(f,ss,d,sp_=1,fix=None,tile=False):
  p=find(f);k='frames/'+key(p,ss,d,sp_,fix,FULL);n=round(d*FPS);kf=k+'/key.json'
  if os.path.exists(kf):return json.load(open(kf))
  os.makedirs(k,exist_ok=True);(w0,h0),hdr=info(p);s=min(1,(2160 if FULL else 720)/min(w0,h0))*(1 if not tile else .75);w,h=int(w0*s)//2*2,int(h0*s)//2*2
  X=frames(p,ss,d*sp_,hdr);l=k+'/look.cube';cube(tweak(params(X),X,fix or {}),l);H=HDR.replace('scale=720:1280',f'scale={w}:{h}') if hdr else ''
  ff('-hwaccel','auto','-ss',str(ss),'-t',str(d*sp_+.3),'-i',p,'-vf',f"setpts=(PTS-STARTPTS)/{sp_},fps={FPS},{H}scale={w}:{h},{fin(l,w,h)}",'-frames:v',str(n),'-threads','4','-q:v','2','-an',k+'/%04d.jpg')
  g=len(list(Path(k).glob('*.jpg')));m=dict(c=Path(k).resolve().as_uri(),n=min(g,n),w=w,h=h,land=w>h)
  if g<n-2:print('clip is shorter than asked:',f,'has',g,'of',n,'frames',flush=True)
  assert g,f;json.dump(m,open(kf,'w'));return m
def still(f,fix=None):
  p=find(f,True);k='frames/'+key(p,fix,FULL);kf=k+'/key.json'
  if os.path.exists(kf):return json.load(open(kf))
  os.makedirs(k,exist_ok=True);im=ImageOps.exif_transpose(Image.open(p)).convert('RGB');s=min(1,(3840 if FULL else 1536)/max(im.size));im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);x=np.asarray(im,np.float32)/255;X=x[::9,::9].reshape(-1,3).astype(float)
  P=tweak(params(X),X,fix or {});z=np.concatenate([look(r.reshape(-1,3).astype(float),P).reshape(r.shape) for r in np.array_split(x,16)]);Image.fromarray((z*255+.5).astype(np.uint8)).save(k+'/0001.jpg',quality=94,subsampling=0)
  m=dict(c=Path(k).resolve().as_uri(),n=1,w=im.width,h=im.height,land=im.width>im.height,p=1);json.dump(m,open(kf,'w'));return m
def cut(p):   # cutout: its shape, and whether the person is cut off at the left, right or top edge of the photo
  a=np.asarray(Image.open(p).convert('RGBA'))[...,3]>128;return dict(u=Path(p).resolve().as_uri(),a=round(a.shape[1]/a.shape[0],4),t=[int(a[:,:3].any(1).mean()>.12),int(a[:,-3:].any(1).mean()>.12),int(a[:3].any(0).mean()>.12)])
def one(c):
  if c.get('p'):c['m']=still(c['f'],c.get('fix'))
  elif c['f']:c['m']=video(c['f'],c['ss'],c['src'],c.get('speed',1),c.get('fix'))
  if c.get('g')=='collage':
    I=[]
    for x in c['items']:
      if isinstance(x,str):m=still(x);I.append(dict(u=m['c']+'/0001.jpg',a=round(m['w']/m['h'],4)))
      else:m=video(x[0],x[1],1.6,tile=True);I.append(dict(u=m['c'],n=m['n'],a=round(m['w']/m['h'],4)))
    c['items']=I
if __name__=='__main__':
  with T(2) as e:list(e.map(one,C))
  J=[dict({k:v for k,v in p.items() if k!='photos'},cut=[cut(q) for q in p['photos']]) for p in CARDS]
  (HERE/'t.js').write_text('const O='+json.dumps(C,ensure_ascii=False)+',CARDS='+json.dumps(J,ensure_ascii=False)+f',END={t};',encoding='utf-8');json.dump(C,open('t.json','w'));open('nn.txt','w').write(str(round(t*FPS)))
  print(len(C),'clips,',round(t,1),'s,',round(t/len(C),1),'s average,',mv,'cuts moved onto the beat')
