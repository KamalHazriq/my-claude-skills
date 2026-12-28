"""Find the speed and every beat of a song. beats('song.mp3') -> dict(bpm, b=[seconds], d=length, loud=[dB every 3 s])"""
import subprocess as sp,numpy as np
SR=22050
def beats(path):
  x=np.frombuffer(sp.run(['ffmpeg','-v','error','-nostdin','-i',path,'-vn','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32);d=len(x)/SR
  n,h=1024,256;w=np.hanning(n);F=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,n)[::h]*w,axis=1));M=np.log1p(20*F[:,:400]);f=np.maximum(np.diff(M,axis=0),0).mean(1);fr=SR/h
  f=np.maximum(f-np.convolve(f,np.ones(43)/43,'same'),0);f/=f.std()+1e-9
  ac=np.array([(f[:-l]*f[l:]).mean() for l in range(1,260)]);lag=np.arange(1,260);bpm=60*fr/lag;l=lag[np.argmax(ac*np.exp(-.5*(np.log2(bpm/115)/.7)**2))]
  S=f.copy();B=np.full(len(f),-1)
  for i in range(int(l*2),len(f)):
    j=np.arange(int(i-1.35*l),int(i-.7*l));v=S[j]-90*np.log((i-j)/l)**2;k=v.argmax();S[i]+=v[k];B[i]=j[k]
  i=len(f)-int(l)+S[-int(l):].argmax();O=[]
  while i>0:O.append(i);i=B[i]
  b=[round((o*h+n/2)/SR,3) for o in O[::-1]]
  return dict(d=round(d,2),bpm=round(60/np.median(np.diff(b)),1),b=b,loud=[round(20*np.log10(np.sqrt((x[int(a*SR):int((a+3)*SR)]**2).mean())+1e-6)) for a in np.arange(0,max(d-3,1),3)])
