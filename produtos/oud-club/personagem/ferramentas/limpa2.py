import sys;S='/tmp/personagem/';sys.path[:0]=[S,S+'lp']
from limpa import *
def mascara(ref,esc=2.3,vy=-.125):
    import os; d=os.getcwd(); os.chdir(S+'lp'); from lp import rosto,recorte,matriz
    c,t,r,u=recorte(rosto(ref),esc,vy); A5=matriz(c,t,r,u,512); os.chdir(d)
    m=np.zeros((512,512),np.float32); cv2.rectangle(m,(48,40),(464,472),1,-1); m=cv2.GaussianBlur(m,(0,0),16); return cv2.warpAffine(m,cv2.invertAffineTransform(A5),(ref.shape[1],ref.shape[0]))
def prep2(ref,quem='A',largo=False):
    BORDA['B']=quem=='B'; p,m=preparo(ref); mk=mascara(ref,*((2.3,-.125) if quem=='A' and not largo else (2.65,-.15))); z=cv2.dilate(m,np.ones((25,25),np.uint8)).astype(np.float32); z[360:]=0; z=cv2.GaussianBlur(z,(0,0),7); lab=cv2.cvtColor(ref,cv2.COLOR_BGR2LAB).astype(np.float32)
    # rabo de cavalo parado (direita da orelha)
    rb=m.astype(np.float32).copy(); rb[:(372 if quem=='A' else 458)]=0; rb[:,:505]=0; rb*=((lab[...,1]<139)&(lab[...,0]<150)); rb[600:]=0; return p,m,mk,z,cv2.GaussianBlur(rb,(0,0),2.5)
BORDA={'B':False}
def limpa2(im,ref,P):
    p,m,mk,z,rb=P; w=(z*(1-mk))[...,None]; f=im.astype(np.float32)+(p-ref.astype(np.float32))*w; im=np.clip(f,0,255).astype(np.uint8)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); gs=cv2.cvtColor(ref,cv2.COLOR_BGR2LAB).astype(np.float32)
    k=np.clip((g[...,0]-gs[...,0]-8)/22,0,1)*np.clip((146-g[...,1])/6,0,1); k=cv2.GaussianBlur(k,(0,0),1.5)*rb; im=(im*(1-k[...,None])+ref*k[...,None]).astype(np.uint8)
    q=np.zeros(im.shape[:2],np.float32); y0=458 if BORDA['B'] else 376; q[y0:660,534:]=1; q=cv2.GaussianBlur(q,(0,0),2.2)[...,None]; im=limpa(im,p,m,ref); im=(im*(1-q)+ref*q).astype(np.uint8); im[:,:5]=ref[:,:5]; return im
