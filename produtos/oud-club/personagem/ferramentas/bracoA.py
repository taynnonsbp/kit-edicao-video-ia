import sys;sys.path.insert(0,'/tmp/personagem')
from aplica import *
im=cv2.imread(S+'ia/res/p_perfume.png').astype(np.float32); a=cv2.resize(cv2.imread(S+'ia/res/arm.png'),(240,270),interpolation=cv2.INTER_AREA).astype(np.float32)
m=np.zeros((270,240),np.float32); cv2.rectangle(m,(45,60),(222,222),1,-1); m=cv2.GaussianBlur(m,(0,0),7)[...,None]
im[860:1130,480:720]=im[860:1130,480:720]*(1-m)+a*m; im=np.clip(im,0,255).astype(np.uint8)
q=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(q,[np.array([(651,1035),(676,1035),(676,1140),(659,1140),(656,1100)],np.int32)],255); fundo=np.roll(im,-26,1); qq=cv2.GaussianBlur((q/255.).astype(np.float32),(0,0),1.2)[...,None]; im=(im*(1-qq)+fundo*qq).astype(np.uint8); cv2.imwrite(S+'A_limpa.png',im.astype(np.uint8))
def tatuar(im):  # im em 1080x1920
    o=cola(im.astype(np.float32),passaro,880,1432,122,-4,.82); return cola(o,flor,914,1580,88,4,.72)
if __name__=='__main__':
    o=tatuar(cv2.resize(im.astype(np.uint8),(1080,1920),interpolation=cv2.INTER_CUBIC)); cv2.imwrite(S+'ta.jpg',cv2.resize(o[1150:1800,640:1080],None,fx=1.4,fy=1.4))
