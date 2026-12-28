"""Find the beats of a song so every cut can land on one.   python beats.py SONG [BPM]
SONG = name in music/ without .mp3. Give the BPM if you know it; otherwise it is estimated (check it: half or double speed is a common mistake)."""
import subprocess,numpy as np,json,sys,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('work',exist_ok=True)
f=sys.argv[1];p=glob.glob(f'music/{glob.escape(f)}.*')
if not p:raise SystemExit(f'music/{f} not found')
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p[0],'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
h=256;w=np.hanning(1024);n=len(a)//h-4;S=np.array([np.abs(np.fft.rfft(a[i*h:i*h+1024]*w)) for i in range(n)]);L=np.log1p(S*10)
o=np.maximum(np.diff(L,axis=0),0).sum(1);o=np.maximum(o-np.convolve(o,np.ones(87)/87,'same'),0);o/=o.std();fps=22050/h
if len(sys.argv)>2:bpm=float(sys.argv[2])
else:
    ac=np.correlate(o,o,'full')[len(o)-1:];b=np.arange(60,181,.25);bpm=float(b[np.argmax([np.interp(60*fps/x,np.arange(len(ac)),ac)*np.exp(-.5*(np.log2(x/110)/.7)**2) for x in b])])
P=60*fps/bpm;D=o.copy();B=np.full(len(o),-1);lo,hi=int(P*.6),int(P*1.7);r=np.arange(-hi,-lo);pen=-100*np.log(-r/P)**2
for i in range(hi,len(o)):
    v=D[i+r]+pen;j=v.argmax();D[i]=o[i]+v[j];B[i]=i+r[j]
k=int(len(D)-hi+D[-hi:].argmax());bt=[]
while k>0:bt.append(k);k=B[k]
bt=np.array(bt[::-1])/fps+.023;json.dump(bt.round(3).tolist(),open(f'work/beats_{f}.json','w'))
print(f,len(bt),'beats, bpm',round(60/float(np.median(np.diff(bt))),1))
