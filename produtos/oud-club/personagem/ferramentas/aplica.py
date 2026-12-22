import cv2,numpy as np
S='/tmp/personagem/'
def poli(sh,p,f=5): m=np.zeros(sh,np.float32); cv2.fillPoly(m,[np.array(p,np.int32)],1); return cv2.GaussianBlur(m,(0,0),f)
ra,rb=np.load(S+'ra.npy'),np.load(S+'rb.npy')
passaro=ra*poli(ra.shape,[(150,330),(215,262),(262,250),(300,285),(345,180),(372,128),(425,150),(432,400),(365,470),(310,560),(285,735),(175,725),(180,610),(215,540),(130,505),(130,400)])
passaro=passaro[100:745,115:445]
flor=rb*poli(rb.shape,[(330,322),(378,255),(430,235),(485,155),(545,160),(566,300),(545,330),(538,418),(480,420),(340,402)])
flor=np.clip(flor*1.5,0,1)[150:425,325:572]
def cola(im,t,cx,cy,larg,giro=0,forca=.80,masc=None):
    """multiplica a tinta (azul-acinzentada) sobre a pele, no centro cx,cy"""
    h,w=t.shape; s=larg/w; A=cv2.getRotationMatrix2D((w/2,h/2),giro,s); A[:,2]+=(cx-w/2,cy-h/2); tt=cv2.GaussianBlur(t,(0,0),max(.01,.45/s)); k=cv2.warpAffine(tt,A,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA)
    if masc is not None: k=k*masc
    k=(k*forca)[...,None]; tinta=np.array((62,54,50),np.float32); return im*(1-k)+(tinta*.75+im*.12)*k
