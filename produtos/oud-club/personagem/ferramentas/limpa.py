import cv2,numpy as np
def preparo(ref):
    """fundo liso estimado + silhueta do cabelo escuro da imagem parada"""
    H,L=ref.shape[:2]; y,x=np.mgrid[0:H,0:L].astype(np.float32); X=np.stack([np.ones_like(x),x/L,y/H,(x/L)**2,(y/H)**2,x*y/L/H],-1)
    a=np.zeros((H,L),bool); a[:150]=1; a[:480,:150]=1; a[:800,690:]=1; f=ref.astype(np.float32); c,_,_,_=np.linalg.lstsq(X[a][::7],f[a][::7],rcond=None); plano=X@c
    cz=cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY); cab=(cz<120).astype(np.uint8); cab[560:]=0; cab=cv2.morphologyEx(cab,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(cab); k=1+st[1:,4].argmax(); m=(lb==k).astype(np.uint8)
    return plano,m
def limpa(im,plano,m,ref):
    H,L=im.shape[:2]; f=im.astype(np.float32); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); pg=cv2.cvtColor(np.clip(plano,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
    # fundo = tudo que é claro/pouco colorido e ligado à borda; pele tem croma alto, então não vaza
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); pl=cv2.cvtColor(np.clip(plano,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); cr=np.hypot(lab[...,1]-pl[...,1],(lab[...,2]-pl[...,2])*.6)
    livre=((g>pg*.50)&(cr<13)&((lab[...,1]-pl[...,1])<3.2)).astype(np.uint8); livre[600:]=0; livre=cv2.morphologyEx(livre,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,lb=cv2.connectedComponents(livre,connectivity=4); fundo=(lb==lb[5,5]); nf=cv2.morphologyEx((~fundo).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); n,l2,st,_=cv2.connectedComponentsWithStats(nf); g1=cv2.dilate((l2==1+st[1:,4].argmax()).astype(np.uint8),np.ones((5,5),np.uint8)); fundo=fundo|(g1==0)
    z=cv2.dilate(m,np.ones((31,31),np.uint8)); z=z*1.; z[372:]=0; fu=(fundo).astype(np.float32); a=cv2.GaussianBlur(fu,(0,0),1.1)*cv2.GaussianBlur(z.astype(np.float32),(0,0),6)
    return (f*(1-a[...,None])+plano*a[...,None]).astype(np.uint8)
