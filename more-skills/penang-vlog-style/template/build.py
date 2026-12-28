"""Trip vlog in the Penang style - one re-runnable script.
   python build.py draft            whole video, 1280x720 (fast)
   python build.py final            whole video, 3840x2160 (slow, needs an NVIDIA card)
Edit trip.json (songs, colour, collage), cutlist.txt (shots, titles) or subs.txt (subtitles) and run again: only changed shots are rendered again.
Originals are only read, never changed."""
import sys,os,glob,json,pickle,hashlib,subprocess as sp
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);sys.path.insert(0,D)
import grade as g,style as fx,re,datetime,zlib
CFG=json.load(open("trip.json",encoding="utf8"))
MODE=sys.argv[1] if len(sys.argv)>1 else 'draft';FINAL=MODE=='final'
W,H=(3840,2160) if FINAL else (1280,720);K=W/1280;FPS=30000/1001;SR=48000
if FINAL:import fast;fast.install()
OUT=f"final/{CFG['name']}.mp4" if FINAL else f"draft/{CFG['name']}_draft.mp4";SEG=f'work/seg_{MODE}'
for d in(SEG,'work/txt',os.path.dirname(OUT)):os.makedirs(d,exist_ok=True)
# --- choices -----------------------------------------------------------------------------------------------
LOG=CFG.get('log_clips',[])                                              # flat log clips (DJI D-Log M): "all" or a list. iPhone and normal colour: []
islog=lambda c:LOG=='all' or c in LOG
FLAT8=set(CFG.get('silent_clips',[]))                                    # timelapses and clips whose sound is not used
CAR=set(CFG.get('noisy_clips',[]))                                       # car or wind: stronger noise cleaning
CROP={k:tuple(v) for k,v in CFG.get('crop',{}).items()}                  # clip -> x,y,w,h in a 1280x720 picture
CY=CFG.get('crop_4x3',{});SAFE={}
MUSIC={int(k):tuple(v) for k,v in CFG['music'].items()}                  # first scene -> [song name in music/, start second]
LV={'talk':(-17.5,-19),'nat':(-29,-5),'amb':(None,0),'none':(None,0)};LVC={k:tuple(v) for k,v in CFG.get('levels',{}).items()}       # (natural sound level, music change) in dB
g.WALL=[];g.LIFT=CFG.get('lift',{});g.DEEP={};g.SC={k:tuple(v) for k,v in CFG.get('colour',{}).items()}   # clip -> [red, green, blue, exposure, saturation]
CARD=json.load(open('textpos.json')) if os.path.exists('textpos.json') else {}
# -----------------------------------------------------------------------------------------------------------
def run(c,**k):
    r=sp.run([str(x) for x in c],capture_output=True,**k)
    if r.returncode: raise SystemExit(' '.join(map(str,c))[:300]+'\n'+r.stderr.decode(errors='replace')[-900:])
    return r.stdout
_F=None
def src(c,e):
    """Original file of a clip: its name without the ending, or the 4 digit DJI number."""
    global _F
    if _F is None:_F=[p for p in glob.glob(os.path.join(CFG.get('media','..'),'**','*.*'),recursive=True) if os.path.abspath(D) not in os.path.abspath(p)]
    want={'JPG':('.jpg','.jpeg','.png'),'MP4':('.mp4','.mov'),'LRF':('.lrf',)}[e]
    r=[p for p in _F if os.path.splitext(p)[1].lower() in want and (os.path.splitext(os.path.basename(p))[0]==c or re.search(rf'_{re.escape(c)}_D\.',os.path.basename(p)))]
    if not r and e=='LRF':return src(c,'MP4')
    if len(r)!=1:raise SystemExit(f'{c}: found {len(r)} files, need exactly 1')
    return r[0]
def songpath(n):
    f=[p for p in glob.glob(f'music/{n}.*')];return f[0] if f else None
def beats(n): return np.array(json.load(open(f'work/beats_{n}.json')))
def load():
    S=[];sc=-1
    for l in open('cutlist.txt',encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        if l[0]=='@':sc=int(l[1:].split()[0]);continue
        c,a,b,why,t=l.split('|');ph=bool(re.match(r'P(\d{4}$|:)',c));c=re.sub(r'^P:?','',c) if ph else c
        bw=re.search(r'\[BW:([\d.]+)\]',why)
        S.append(dict(scene=sc,clip=c,photo=ph,a=float(a),b=float(b),text=t.strip(),fz=float(bw[1]) if bw else 0.,zoom=[float(v) for v in re.search(r'\[ZOOM:([\d.,]+)\]',why)[1].split(',')] if '[ZOOM:' in why else None,coll=c=='COLL',tags=[x for x in('CAM','PUNCH','WHIP','FLASH','MONO') if f'[{x}]' in why],
            snd='none' if ph or c=='COLL' or c in FLAT8 else 'talk' if '[T]' in why else 'nat' if '[N]' in why else 'amb'))
    return S
def timeline(S):
    """Give every shot a start frame and length so that each cut lands on a beat."""
    B=[];t=0;i=0
    for k,s in enumerate(S):
        if s['scene'] in MUSIC and (k==0 or S[k-1]['scene']!=s['scene']):
            n,o=MUSIC[s['scene']]
            bt=beats(n);o=0. if not o else float(bt[np.argmin(abs(bt-o))]);B.append(dict(song=n,off=o,f0=t));bt=bt[bt>o];want=0.;F0=t
        d=s['b']-s['a']+s['fz'];want=(t-F0)/FPS+d;hi=1e9
        if not s['photo'] and not s['coll']:
            if 'len' not in s: s['len']=float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src(s['clip'],'MP4')]))
            hi=min(s['len']-.05,SAFE.get(s['clip'],(0,1e9))[1])-s['a']+s['fz']
        c=(bt-o)-(t-F0)/FPS;ok=c[(c>.5)&(c<=hi)];q=ok[np.argmin(abs(ok-d))] if len(ok) and abs(ok-d).min()<=.45 else min(d,hi)
        s['f0']=t;s['n']=int(round(q*FPS));s['m']=s['n']-int(round(s['fz']*FPS));s['beats']=[round(float(v-(t-F0)/FPS),3) for v in bt-o if 0<=v-(t-F0)/FPS<q];t+=s['n']
    for b,e in zip(B,B[1:]+[dict(f0=t)]):b['f1']=e['f0']
    for a,b in zip(S,S[1:]):a['wo']='WHIP' in b['tags']
    S[-1]['wo']=False;return B,t
def subs():
    return [(p[0],float(p[1]),float(p[2]),p[3],[float(v) for v in p[4].split(',')] if len(p)>4 else None) for p in (l.strip().split('|') for l in open('subs.txt',encoding='utf8') if l.strip() and l[0]!='#' and '[?]' not in l)]
def shot_subs(s,SB):
    if s['photo'] or s['coll'] or 'HOOK' in s['text']:return []
    e=s['a']+s['m']/FPS;r=[]
    for c,a,b,t,at in SB:
        x,y=max(a-.02,s['a'])-s['a'],min(b,e)-s['a']
        if c==s['clip'] and y-x>.35:r.append((x,y,t,at))
    return r
def texts(s,SB):
    """What to draw: (kind, start second, end second, data)."""
    r=[];T=s['n']/FPS
    for t in filter(None,(x.strip() for x in s['text'].split(' ; '))):
        k,v=t.split(': ',1);a=s['m']/FPS if k.endswith('@F') else 0;k=k.split('@')[0];v=[x.strip() for x in v.split(' / ')]
        if k=='EDGE':r.append((k,a+.15,min(T-.05,a+3.0),v))
        elif k=='SOFT' and not s['fz']:r.append((k,a+.4,min(T,a+5.4),v))
        elif k=='HOOK':r.append((k,0,s['m']/FPS,[(w.split()[0],float(w.split()[1])) for w in v[0].split(', ')]))
        else:r.append((k,a,T,v))
    return r+[('SUB',a,b,[t,at]) for a,b,t,at in shot_subs(s,SB)]
def stamp(c,t):
    n=os.path.basename(src(c,'LRF')).split('_')[1];d=datetime.datetime.strptime(n,'%Y%m%d%H%M%S')+datetime.timedelta(seconds=t);return d.strftime('%d %b %Y  %I:%M:%S %p').upper()
_L={}
def lut(c,flat):
    p=f'work/lut_{c}.cube'
    if p not in _L and not(__name__!='__main__' and os.path.exists(p)):g.cube(p,lambda x:g.apply(x,c,flat),33);_L[p]=1
    return p
VENC=(['-c:v','hevc_nvenc','-preset','p5','-rc','constqp','-qp','14','-pix_fmt','p010le','-profile:v','main10'] if FINAL else ['-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','3'])
TAG=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
CODE=hashlib.md5(b''.join(open(f,'rb').read() for f in('grade.py','style.py','trip.json'))).hexdigest();VER='v8.0'
POS=CARD
def render(s,SB,last):
    X=texts(s,SB);c=s['clip'];pos=POS.get(f"{c}_{s['a']:g}_{s['scene']}",{});key=[CODE,VER,W,c,s['photo'],s['a'],s['n'],s['m'],X,CROP.get(c),last,s['tags'],s['wo'],s['beats'] if 'PUNCH' in s['tags'] or s['coll'] else 0,pos,s['zoom'],COLL if s['coll'] else 0];o=f"{SEG}/{hashlib.md5(json.dumps(key,default=str).encode()).hexdigest()[:14]}.mp4";s['seg']=o
    if os.path.exists(o):return 0,o
    cv2.setNumThreads(8 if FINAL else 2);tmp=o+'.tmp.mp4';n=s['n']
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le' if FINAL else 'rgb24','-s',f'{W}x{H}','-r','30000/1001','-i','-','-vf',f"scale=out_color_matrix=bt709:out_range=tv,format={'p010le' if FINAL else 'yuv420p'}",'-frames:v',n,'-an']+VENC+TAG+['-video_track_timescale','30000',tmp]
    p=sp.Popen([str(x) for x in cmd],stdin=sp.PIPE,stderr=sp.PIPE)
    try:
        for i,y in enumerate(finish(s,X,pos,last)):p.stdin.write(memoryview(fast.to16(y)).cast('B') if FINAL else (np.clip(y,0,1)*255+.5).astype(np.uint8).tobytes())
    except (BrokenPipeError,OSError):pass
    p.stdin.close();e=p.stderr.read()
    if p.wait():raise SystemExit(c+e.decode()[-900:])
    m=int(run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',tmp]).decode().strip().strip(','))
    if m!=n:raise SystemExit(f'{c} {s["a"]}: {m} frames, wanted {n}')
    os.replace(tmp,o);return 1,o
def finish(s,X,pos,last):
    """Source frames -> look -> movement -> text."""
    n,m,c=s['n'],s['m'],s['clip'];tg=s['tags'];CAM='CAM' in tg;it=frames(s,m);y0=None;seed=0 if s['coll'] else zlib.crc32(c.encode())%9999
    for i in range(n):
        if i<m:y0=next(it).astype(np.float32,copy=False);y=y0
        t=i/FPS;fr=i>=m;tf=(i-m)/FPS
        if 'MONO' in tg:y=fx.bw(y0)
        if CAM and not fr:y=fx.cam(y0,stamp(c,s['a']+t),W,H)
        elif fr:y=fx.zoom(fx.bw(y0),1.0+.035*tf+.05*np.exp(-tf/.10))
        if 'PUNCH' in tg:
            b=[q for q in s['beats'] if q<=t]+[-9];y=fx.zoom(y,1.0+.075*float(np.exp(-(t-b[-1])/.13)))
        y=fx.film(y,i,seed,.55 if CAM and not fr else 1.)
        big=[a for k,a,b,v in X if k=='HIT' and 0<=t-a<.3]
        if big:q=t-big[0];r=np.random.default_rng(i);e=.011*W*(1-q/.3)**2;y=fx.zoom(y,1.03,*(r.uniform(-e,e,2)))
        for k,a,b,v in X:
            if not a<=t<b:continue
            if k=='EDGE':y=fx.edge(y,t-a,b-a,v[0],v[1] if len(v)>1 else '',**pos)
            elif k in('HIT','HOLD'):y=fx.hit(y,t-a,v[0],v[1] if len(v)>1 else '',y=pos.get('y',.47))
            elif k=='HOOK':y=fx.hook(y,t,v,**pos)
            elif k=='PAGE':y=fx.page(y,t-a,v[0],v[1] if len(v)>1 else '')
            elif k=='SOFT':y=fx.soft(y,t-a,v[0],v[1] if len(v)>1 else '',y=pos.get('y',.8),size=pos.get('size',58),cx=pos.get('cx',.5),d=b-a if not s['fz'] else 1e9)
            else:y=fx.sub(y,t-a,b-a,v[0],wide=.60 if CAM else .74,at=v[1])
        if 'WHIP' in tg and i<5:y=fx.whip(y,(1-i/5)**1.4,1)
        if s['wo'] and n-i<=4:y=fx.whip(y,(1-(n-i-1)/4)*.9,-1)
        if 'FLASH' in tg and i<7:f=.85*(1-i/7)**2;y=y*(1-f)+f
        if fr and tf<.2:f=(.35 if 'SOFT@F' in s['text'] else .9)*(1-tf/.2)**2;y=y*(1-f)+f
        if last:y=y*fx.clip((n-1-i)/FPS/1.0)
        yield y
def reader(cmd,h,w):
    p=sp.Popen([str(x) for x in cmd],stdout=sp.PIPE);dt=np.uint16 if FINAL else np.uint8;sz=w*h*3*(2 if FINAL else 1)
    while True:
        b=p.stdout.read(sz)
        if len(b)<sz:break
        yield fast.from16(b,h,w) if FINAL else np.frombuffer(b,dt).reshape(h,w,3).astype(np.float32)/255.
    p.wait()
COLL=CFG.get('collage',[])                                                 # ending collage: exactly 16 photos, 4 x 4, left to right
ORDER=[9,0,6,3,14,5,1,11,12,2,7,8,4,13,10,15]                                                             # which picture pops in first
def collage(s,n):
    gap=round(6*K);tw,th=(W-5*gap)//4,(H-5*gap)//4;P=[]
    for c in COLL:
        im=cv2.imread(src(c,'JPG'));h,w=im.shape[:2];hh=round(w*th/tw);q=max(0,(h-hh)//2);im=im[q:q+hh];P.append(g.apply(cv2.resize(im,(tw,th),interpolation=cv2.INTER_AREA)[...,::-1]/255.,c,False).astype(np.float32))
    b=[0.]+[v for v in s['beats'] if v>.1];on=[];k=0                                                        # two pictures on every beat
    for i in range(16):on.append(b[min(i//2,len(b)-1)]+(.5*(b[1]-b[0]) if i%2 else 0))
    base=np.full((H,W,3),.03,np.float32)
    for i in range(n):
        t=i/FPS;y=base.copy()
        for r,j in enumerate(ORDER):
            u=t-on[r]
            if u<0:continue
            z=1+.45*(1-fx.out5(u/.30));x0,y0=gap+(j%4)*(tw+gap),gap+(j//4)*(th+gap);p=P[j]
            if z>1.002:p=fx.zoom(p,z);p=np.clip(p+.7*(1-fx.clip(u/.16)),0,1)
            y[y0:y0+th,x0:x0+tw]=p
        yield y
def turned(f,w,h):
    o=json.loads(run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream_side_data=rotation','-of','json',f]));a=[d.get('rotation',0) for st_ in o.get('streams',[]) for d in st_.get('side_data_list',[])]
    return (h,w) if any(abs(int(v))%180==90 for v in a) else (w,h)
def frames(s,n):
    c=s['clip']
    if s['coll']:yield from collage(s,n);return
    if s['photo']:
        im=cv2.imread(src(c,'JPG'));h,w=im.shape[:2];hh=min(h,round(w*9/16));q=(h-hh)//2;im=im[q:q+hh]
        m=int(W*(1.5 if not FINAL else 1.1));im=cv2.resize(im,(m,round(m*9/16)),interpolation=cv2.INTER_AREA);x=g.apply(im[...,::-1]/255.,c,False).astype(np.float32);h,w=x.shape[:2]
        for i in range(n):
            z=W/w*(1+.07*i/max(1,n-1));yield cv2.warpAffine(x,np.array([[z,0,W/2-z*w/2],[0,z,H/2-z*h/2]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        return
    f=src(c,'MP4' if FINAL else 'LRF');iw,ih=(int(v) for v in run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:stream_side_data=rotation','-of','csv=p=0',f]).decode().replace('\n',',').strip(',').split(',')[:2]);iw,ih=turned(f,iw,ih)
    four=iw*3==ih*4;ow=(1440 if W==1920 else W*3//4 if four else W);oh=ow*3//4 if four else H;lw=960 if four else 1280;k=ow/lw;pf='rgb48le' if FINAL else 'rgb24';f0=round(s['a']*FPS)
    look=f",format={'gbrp12le' if FINAL else 'gbrp'},lut3d='{lut(c,islog(c))}':interp=tetrahedral"
    
    if c in FLAT8:ss=['-ss',f'{max(0,(f0-.5)/FPS):.5f}','-i',f];rate=''                                       # exact frames
    else:ss=['-ss',f"{s['a']:.4f}",'-i',f];rate='fps=30000/1001,'
    tall=iw<ih;fit=f'scale={ow}:{oh}'+('' if four else ':force_original_aspect_ratio='+('decrease' if tall else 'increase'));pad='' if four else f',pad={ow}:{oh}:(ow-iw)/2:0' if tall else f',crop={ow}:{oh}'      # upright clips stay whole, with black sides
    got=0;cr=CROP.get(c)
    for x in reader(['ffmpeg','-v','error']+(['-threads','1','-hwaccel','cuda'] if FINAL else [])+ss+['-frames:v',n,'-vf',f'{rate}{fit}:flags=lanczos:in_color_matrix=bt709{pad}{look}','-f','rawvideo','-pix_fmt',pf,'-'],oh,ow):
        if cr:a,b,w2,h2=[int(round(v*k)) for v in cr];x=cv2.resize(x[b:b+h2,a:a+w2],(W,H),interpolation=cv2.INTER_CUBIC)
        if 'CAM' in s['tags'] and not four:x=x[:,(ow-oh*4//3)//2:(ow+oh*4//3)//2]
        elif four and 'CAM' not in s['tags']:q=int((oh-ow*9//16)*CY.get(c,.5));x=x[q:q+ow*9//16];x=cv2.resize(x,(W,H))
        if s['zoom']:
            z0,z1=s['zoom'][:2];u=got/max(1,n-1);z=z0+(z1-z0)*u*u*(3-2*u);cx,cy=(s['zoom'][2:4] if len(s['zoom'])>3 else (640,360));w2,h2=1280/z,720/z;a=min(max(cx-w2*.5,0),1280-w2);b=min(max(cy-h2*.52,0),720-h2)
            x=cv2.warpAffine(np.ascontiguousarray(x),np.array([[z,0,-a*k*z],[0,z,-b*k*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        got+=1;yield x
    if got<n:raise SystemExit(f'{c}: only {got} of {n} frames')
LOUD={}
db=lambda x:10**(x/20)
def pcm(cmd):return np.frombuffer(run(['ffmpeg','-v','error']+cmd+['-ac','2','-ar',SR,'-f','f32le','-']),np.float32).reshape(-1,2).astype(np.float64)
def ramp(x,a,b):
    a=min(a,len(x)//2);b=min(b,len(x)//2);x=x.copy()
    if a:x[:a]*=np.sin(np.linspace(0,np.pi/2,a))[:,None]
    if b:x[-b:]*=np.cos(np.linspace(0,np.pi/2,b))[:,None]
    return x
def sfx(S,P,tot):
    """Home-made sounds: whoosh on whip cuts, low hit on big titles, camera click on freezes."""
    def sosfilt(band,x):F=np.fft.rfftfreq(len(x),1/SR);lo,hi=band;return np.fft.irfft(np.fft.rfft(x)/(1+(lo/np.maximum(F,1))**4)**.5/(1+(F/hi)**4)**.5,len(x))
    r=np.random.default_rng(2);o=np.zeros(tot+SR);tt=lambda d:np.arange(int(d*SR))/SR
    t=tt(.42);w=r.normal(0,1,len(t));e=np.exp(-((t-.20)/.075)**2);wh=(sosfilt((350,1800),w)*(1-t/.42)+sosfilt((1500,6000),w)*(t/.42))*e*.20
    t=tt(.9);bo=np.sin(2*np.pi*(46*t+34*.06*(1-np.exp(-t/.06))))*np.exp(-t/.24)*.42+sosfilt((1,900),r.normal(0,1,len(t)))*np.exp(-t/.03)*.25
    t=tt(.16);n=sosfilt((1800,9000),r.normal(0,1,len(t)));cl=n*(np.exp(-t/.006)+.8*np.exp(-np.abs(t-.075)/.007))*.30
    def add(x,a,v=1.):a=max(0,int(a));m=min(len(x),len(o)-a);o[a:a+m]+=x[:m]*v
    for s in S:
        if 'WHIP' in s['tags']:add(wh,P(s['f0'])-.20*SR)
        if s['fz']:add(cl,P(s['f0']+s['m']),.5 if 'SOFT@F' in s['text'] else 1.);add(bo,P(s['f0']+s['m'])+.02*SR,0. if 'SOFT@F' in s['text'] else .8)
        elif s['text'].startswith('HIT:'):add(bo,P(s['f0']))
        elif s['text'].startswith('HOLD:'):add(cl,P(s['f0']),.5)
    return np.repeat(o[:tot,None],2,1)
def audio(S,B,N):
    P=lambda f:int(round(f/FPS*SR));tot=P(N);nat=np.zeros((tot,2));mus=np.zeros((tot,2));gain=np.zeros(tot)
    for s in S:
        lv,duck=LVC.get(s['clip'],LV[s['snd']]) if s['snd']!='none' else LV['none'];a,b=P(s['f0']),P(s['f0']+s['n']);gain[a:P(s['f0']+s['m'])]=duck
        if lv is None:continue
        f='highpass=f=130,lowpass=f=11000,afftdn=nr=20:nf=-32,' if s['clip'] in CAR else 'highpass=f=110,lowpass=f=12000,afftdn=nr=16:nf=-36,' if s['snd']=='talk' else 'highpass=f=100,afftdn=nr=10:nf=-40,'
        pre=min(s['a'],.04);x=pcm(['-ss',f"{s['a']-pre:.4f}",'-t',f"{s['m']/FPS+pre+.065:.4f}",'-i',src(s['clip'],'MP4'),'-vn','-af',f+'anull']);x=x[1200:]   # the noise filter delays sound by 25 ms
        r=np.sqrt(np.convolve((x**2).mean(1),np.ones(9600)/9600,'same')[::480]);l=20*np.log10(np.percentile(r,85)+1e-6);x=x*db(np.clip(lv-l,-24,18))
        if s['snd']=='talk':                                                                                    # between words the background goes down by 9 dB
            e=20*np.log10(np.sqrt(np.convolve((x**2).mean(1),np.ones(2400)/2400,'same')[::480])+1e-6);on=e>max(np.percentile(e,12)+7,lv-13);on=np.convolve(on,np.ones(37),'same')>.5;gt=np.interp(np.arange(len(x))/480,np.arange(len(on)),np.convolve(np.pad(np.where(on,1.,.35),6,mode='edge'),np.ones(13)/13,'valid'));x=x*gt[:,None]
        x=np.tanh(x/.7)*.7;x=ramp(x,1900,1900);p=a-int(pre*SR);x=x[max(0,-p):];p=max(0,p);m=min(len(x),tot-p);nat[p:p+m]+=x[:m]
    for i,b in enumerate(B):
        pre=0 if b['f0']==0 else min(.35,b['off']);a=P(b['f0'])-int(pre*SR);e=P(b['f1'])+(int(1.4*SR) if i<len(B)-1 else 0);L=min(e,tot)-a
        x=pcm(['-ss',f"{b['off']-pre:.4f}",'-t',f'{L/SR+.1:.4f}','-i',songpath(b['song'])])[:L]
        same=i and B[i-1]['song']==b['song'];x=ramp(x*db(-15.5-LOUD[b['song']]),int(max(pre,.02)*SR) if pre else 200,int((3.0 if i<len(B)-1 else 5.5)*SR));mus[a:a+len(x)]+=x
    fxs=sfx(S,P,tot)
    k=int(.30*SR);pad=np.pad(gain,k,mode='edge');lo=np.min(np.lib.stride_tricks.sliding_window_view(pad[::240],2*k//240//3),1);g2=np.interp(np.arange(tot)+k,np.arange(len(lo))*240+k//3,lo)
    w=int(.22*SR);cs=np.cumsum(np.pad(g2,(w//2+1,w//2),mode='edge'));g2=((cs[w:]-cs[:-w])/w)[:tot]          # smooth fader moves
    mix=mus*db(g2)[:len(mus),None]+nat+fxs;e=int(1.0*SR);mix[-e:]*=np.linspace(1,0,e)[:,None];np.save('work/stems.npy',np.array([0]))
    mix.astype(np.float32).tofile('work/mix.f32')
    i=['-f','f32le','-ar',SR,'-ac','2','-i','work/mix.f32'];pre='alimiter=limit=0.7:attack=4:release=80:level=0,'
    r=sp.run([str(x) for x in['ffmpeg','-hide_banner','-y']+i+['-af',pre+'loudnorm=I=-14:TP=-1.2:LRA=14:print_format=json','-f','null','-']],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    run(['ffmpeg','-v','error','-y']+i+['-af',pre+f"loudnorm=I=-14:TP=-1.2:LRA=14:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}",'-ar',SR,'work/mix.wav'])
def loud(f):
    r=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True,errors='replace').stderr;return float(r.rsplit('I:',1)[1].split('LUFS')[0])
tc=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t%1*1000)
if __name__=='__main__':
    if any(l.startswith('COLL|') for l in open('cutlist.txt',encoding='utf8')) and len(COLL)!=16:raise SystemExit('trip.json: the collage needs exactly 16 photos')
    S=load();B,N=timeline(S);SB=subs();print(f'{len(S)} shots, {N} frames, {N/FPS:.1f}s');
    for b in B:print('  music',b['song'],f"from {b['off']:.1f}s at {b['f0']/FPS:.1f}s-{b['f1']/FPS:.1f}s")
    LOUD.update({n:loud(songpath(n)) for n in {b['song'] for b in B}})
    json.dump([{k:v for k,v in s.items()} for s in S],open(f'work/timeline_{MODE}.json','w'),default=str,indent=0)
    for c in {s['clip'] for s in S if not s['photo']}:lut(c,islog(c))
    with ThreadPoolExecutor(1) as Y,ProcessPoolExecutor(2 if FINAL else 5) as X:
        A=Y.submit(audio,S,B,N);R=list(X.map(render,S,[SB]*len(S),[s is S[-1] for s in S]));A.result()
    done=[r[0] for r in R]
    for s,r in zip(S,R):s['seg']=r[1]
    print('rendered',sum(done),'reused',len(S)-sum(done))
    open('work/concat.txt','w').write(''.join(f"file '{D}/{s['seg']}'\n".replace('\\','/') for s in S))
    v=['-c:v','h264_nvenc','-preset','p7','-rc','vbr','-cq','19','-b:v','45M','-maxrate','70M','-bufsize','90M','-profile:v','high','-pix_fmt','yuv420p','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1'] if FINAL else ['-c:v','copy']
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','work/concat.txt','-i','work/mix.wav','-map','0:v','-map','1:a']+v+TAG+['-c:a','aac','-b:a','256k','-ar',SR,'-movflags','+faststart',OUT])
    n=0
    with open(OUT[:-4]+'.srt','w',encoding='utf8') as h:
        for s in S:
            for a,b,t,at in shot_subs(s,SB):n+=1;h.write(f"{n}\n{tc(s['f0']/FPS+a)} --> {tc(s['f0']/FPS+b)}\n{t}\n\n")
    json.dump([{k:v for k,v in s.items()} for s in S],open(f'work/timeline_{MODE}.json','w'),default=str,indent=0);print('OK',OUT)
