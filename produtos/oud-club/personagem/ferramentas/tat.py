# extrai o traço das tatuagens de quadros reais do vídeo como mapa de escurecimento (0..1)
import cv2,numpy as np,subprocess
S='/tmp/personagem/'
def quadro(t):
    f=S+f'v/full_{t}.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',S+'v/a.mp4','-frames:v','1',f],check=True); return cv2.imread(f)
def traco(im,x0,y0,x1,y1,esc=4):
    c=im[y0:y1,x0:x1]; g=cv2.resize(c,None,fx=esc,fy=esc,interpolation=cv2.INTER_CUBIC); l=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY).astype(np.float32)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)); f=cv2.GaussianBlur(cv2.morphologyEx(l,cv2.MORPH_CLOSE,k),(0,0),14); r=np.clip(1-l/np.maximum(f,1),0,1); r=np.clip((r-.10)/.38,0,1); return g,r
a=quadro(31.9); b=quadro(33.6)
ga,ra=traco(a,885,1130,1032,1340); gb,rb=traco(b,740,1040,1080,1480,2)
np.save(S+'ra.npy',ra); np.save(S+'rb.npy',rb)
v=lambda g,r:np.hstack([g,cv2.cvtColor((255-r*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)])
A,B=v(ga,ra),v(gb,rb); h=max(A.shape[0],B.shape[0]); P=lambda x:cv2.copyMakeBorder(x,0,h-x.shape[0],0,0,cv2.BORDER_CONSTANT); cv2.imwrite(S+'tat.jpg',np.hstack([P(A),P(B)])); print(A.shape,B.shape)
