"""Cutouts and thumbnails.
   python kit/thumb.py cut photo.jpg out.png                                  person cut out of a photo, for the character cards
   python kit/thumb.py thumb photo.jpg VIETNAM out.jpg [wide|tall] [yellow|white|red]   one photo, giant word behind the people
Needs the free BiRefNet model (MIT licence, github.com/ZhengPeng7/BiRefNet, birefnet-general onnx) in the BIREFNET environment variable. The Anton font (SIL OFL) is in fonts/."""
import os,sys,numpy as np,cv2,onnxruntime as ort
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','Anton-Regular.ttf');L=Image.LANCZOS;B=ImageFilter.GaussianBlur
def mask(im):
  so=ort.SessionOptions();so.intra_op_num_threads=8;so.enable_mem_pattern=False;s=ort.InferenceSession(os.environ['BIREFNET'],so,providers=['CPUExecutionProvider']);W,H=im.size
  x=(np.asarray(im.resize((1024,1024),L),np.float32)/255-[.485,.456,.406])/[.229,.224,.225];r=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[-1][0,0]
  if r.min()<-.01 or r.max()>1.01:r=1/(1+np.exp(-r))
  q=cv2.resize(r,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1).astype(np.float32);g=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2GRAY).astype(np.float32)/255;b=lambda z:cv2.blur(z,(33,33));mi,mp=b(g),b(q);A=(b(g*q)-mi*mp)/(b(g*g)-mi*mi+4e-4);z=(b(A)*g+b(mp-A*mi)).clip(0,1);e=cv2.blur(((q>.02)&(q<.98)).astype(np.float32),(9,9))>0
  return Image.fromarray((np.where(e,.5*q+.5*z,q)*255).astype(np.uint8))   # edge snapped to hair and fingers
def look(im,g=1.,c=1.,s=1.):return ImageEnhance.Color(ImageEnhance.Contrast(im.point([int(255*(i/255)**(1/g)+.5) for i in range(256)]*3)).enhance(c)).enhance(s)
def thumb(im,m,word,wide=True,col=(255,221,30),blur=4,dim=.12,top=None):
  S=(1920,1080) if wide else (1080,1920);r=max(S[0]/im.width,S[1]/im.height);w,h=S[0]/r,S[1]/r;x=max(0,(im.width-w)/2);y=max(0,(im.height-h)*.35);bx=(x,y,min(im.width,x+w),min(im.height,y+h));a=im.resize(S,L,bx);mm=m.resize(S,L,bx)
  box=(50,45,1870,740) if wide else (50,290,1030,960);back=Image.blend(look(a,.95,1,1.2).filter(B(blur)),Image.new('RGB',S,(6,8,14)),dim)
  f=ImageFont.truetype(FONT,900);l,t,rr,b=f.getbbox(word);g=Image.new('L',(rr-l,b-t));ImageDraw.Draw(g).text((-l,-t),word,font=f,fill=255);T=Image.new('L',S);T.paste(g.resize((box[2]-box[0],box[3]-box[1]),L),box[:2])
  o=Image.composite(Image.new('RGB',S,(5,6,10)),back,T.filter(B(26)).point(lambda v:int(v*.6)));yy=np.clip((np.arange(S[1])-box[1])/(box[3]-box[1]),0,1)[:,None,None];o=Image.composite(Image.fromarray(np.broadcast_to(np.array(col)*(1-.12*yy),(S[1],S[0],3)).astype(np.uint8)),o,T)
  sh=np.minimum(np.asarray(mm.filter(B(20)))*.55,np.asarray(T)).astype(np.uint8);o=Image.composite(Image.new('RGB',S),o,Image.fromarray(sh));return Image.composite(look(a,1.15,1.06,1.12),o,mm)
if __name__=='__main__':
  im=ImageOps.exif_transpose(Image.open(sys.argv[2])).convert('RGB');s=min(1,3000/max(im.size));im=im.resize((int(im.width*s),int(im.height*s)),L);m=mask(im)
  if sys.argv[1]=='cut':im.putalpha(m);im.crop(m.point(lambda v:255*(v>25)).getbbox()).save(sys.argv[3])
  else:thumb(im,m,sys.argv[3],'tall' not in sys.argv,dict(white=(255,255,255),red=(226,32,32)).get(sys.argv[-1],(255,221,30))).save(sys.argv[4],quality=93,subsampling=0)
