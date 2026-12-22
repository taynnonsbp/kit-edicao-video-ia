"""tira o fundo creme dos desenhos: o que é creme e está ligado à borda vira transparente"""
import cv2,numpy as np,sys,os,glob
S='/tmp/personagem/'; OUT=os.path.dirname(os.path.abspath(__file__))+'/comp/public/img/'
def fundo(im):
    H,L=im.shape[:2]; y,x=np.mgrid[0:H,0:L].astype(np.float32); X=np.stack([np.ones_like(x),x/L,y/H,(x/L)**2,(y/H)**2,x*y/L/H],-1); f=im.astype(np.float32); b=np.zeros((H,L),bool); k=max(6,L//40); b[:k]=1;b[-k:]=1;b[:,:k]=1;b[:,-k:]=1
    for _ in range(3):
        c,_,_,_=np.linalg.lstsq(X[b],f[b],rcond=None); r=np.abs(X@c-f).max(-1); b=b&(r<14)
    return X@c
def alfa(im,tol=11,sombra=True,buracos=60,dentro=None,chao=False):
    p=fundo(im); lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); pl=cv2.cvtColor(np.clip(p,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); d=lab-pl; cr=np.hypot(d[...,1],d[...,2])
    livre=(cr<tol*.62)&(np.abs(d[...,0])<tol)
    if sombra: livre|=(cr<tol*.8)&(d[...,0]<0)&(d[...,0]>-75)&(cv2.blur(np.abs(cv2.Laplacian(lab[...,0],cv2.CV_32F)),(5,5))<2.2)
    if chao: # sombra bege no chão, sem contorno: cresce a partir do fundo e para no traço escuro
        y=np.arange(im.shape[0])[:,None]/im.shape[0]; livre|=(y>.5)&(d[...,0]<4)&(d[...,0]>-105)&(d[...,1]<17)&(d[...,1]>-6)&(d[...,2]>-3)&(d[...,2]<44)&(lab[...,0]>118)
    livre=livre.astype(np.uint8); n,lb=cv2.connectedComponents(livre,connectivity=4); bd=np.unique(np.r_[lb[0],lb[-1],lb[:,0],lb[:,-1]]); bg=np.isin(lb,bd[bd>0])
    if dentro is not None:  # creme preso entre fios de cabelo ou entre braço e corpo (não confundir com a camiseta branca)
        c=((cr<5.2)&(d[...,2]>-3.6)&(d[...,0]>-22)&(dentro>0)).astype(np.uint8); n,l3,st,_=cv2.connectedComponentsWithStats(c,connectivity=4); ok=np.isin(l3,[i for i in range(1,n) if st[i,4]>=14]); bg|=(dentro==2)&(lab[...,0]>150)&(cr<17); bg|=cv2.dilate(ok.astype(np.uint8),np.ones((3,3),np.uint8))>0
    ob=(~bg).astype(np.uint8); n,l2,st,_=cv2.connectedComponentsWithStats(ob); 
    for i in range(1,n):
        if st[i,4]<(buracos if dentro is None else 400): ob[l2==i]=0
    a=cv2.GaussianBlur(cv2.erode(ob,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8); return np.clip(a*1.15,0,1),p
def solta(im,a,p):  # tira o creme misturado na borda
    f=im.astype(np.float32); k=np.maximum(a,.25)[...,None]; return np.clip((f-p*(1-k))/k,0,255)
def salva(nome,im,a,p,larg=None):
    c=solta(im,a,p); q=np.dstack([c,a*255]).astype(np.uint8); ys,xs=np.where(a>.05); m=6; q=q[max(0,ys.min()-m):ys.max()+m,max(0,xs.min()-m):xs.max()+m]
    if larg: h=max(q.shape[:2]); L=np.zeros((h,h,4),np.uint8); y0,x0=(h-q.shape[0])//2,(h-q.shape[1])//2; L[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q; q=cv2.resize(L,(larg,larg),interpolation=cv2.INTER_LANCZOS4)
    b=cv2.GaussianBlur(q[...,:3].astype(np.float32),(0,0),1.6); q[...,:3]=np.clip(q[...,:3]+(q[...,:3]-b)*.5,0,255); cv2.imwrite(OUT+nome+'.png',q)
if __name__=='__main__':
    P=[]
    for f in sorted(glob.glob(S+'ia/ing/*.png')):
        n=os.path.basename(f)[:-4]; im=cv2.imread(f)
        if n=='loja': cv2.imwrite(OUT+'loja.png',cv2.resize(im,(1200,2130),interpolation=cv2.INTER_LANCZOS4)); cv2.imwrite(OUT+'loja_blur.jpg',cv2.GaussianBlur(cv2.resize(im,(1200,2130)),(0,0),13)); continue
        a,p=alfa(im,chao=n not in('jasmim','algodao','rosa1','rosa2','rosa3'))
        if n=='frasco': q=np.where((im.max(-1)<90)[:int(im.shape[0]*.9)].sum(0)>im.shape[0]*.25)[0]; a[:,:q.min()]=0; a[:,q.max()+1:]=0
        if n in('ambar','especiarias'): # tira fiapos de sombra
            K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)) if n=='ambar' else np.ones((9,9),np.uint8); o=(a>.5).astype(np.uint8); g=cv2.dilate(cv2.morphologyEx(o,cv2.MORPH_OPEN,K),np.ones((3,3),np.uint8)); a=a*cv2.GaussianBlur(g.astype(np.float32),(0,0),.7)
        salva(n,im,a,p,760); q=cv2.imread(OUT+n+'.png',-1).astype(np.float32); k=q[...,3:]/255; v=np.zeros((760,760,3),np.float32); v[:,:380]=(40,70,110); v[:,380:]=(222,235,250); v=q[...,:3]*k+v*(1-k); P.append(cv2.resize(v.astype(np.uint8),(300,300)))
    while len(P)%5: P.append(np.zeros((300,300,3),np.uint8))
    if P: cv2.imwrite(S+'itens.jpg',np.vstack([np.hstack(P[i:i+5]) for i in range(0,len(P),5)]))
