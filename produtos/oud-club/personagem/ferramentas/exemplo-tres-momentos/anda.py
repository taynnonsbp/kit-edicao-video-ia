"""caminhada: corpo da pose andando + cabeça oficial falando + pernas alternadas a cada passo
uso: anda.py <pasta> <saida.webm> [quadro]"""
import sys,os,subprocess,glob; from collections import OrderedDict
pasta,SAI=sys.argv[1:3]; so=int(sys.argv[3]) if len(sys.argv)>3 else None; sys.argv=['pessoa.py',pasta,'-','x']
exec(open('pessoa.py').read().split("Q=sorted(")[0])
corpo_=cv2.imread(S+'ia/res/pb_andando.png'); a,p=alfa(corpo_,tol=10,sombra=True,chao=True); 
Zb=np.zeros((H,L),np.uint8); Zb[225:318,440:520]=2; Zb[480:760,215:260]=1; Zb[480:760,455:520]=1; Zb[740:1230,330:420]=1; a,p=alfa(corpo_,tol=10,sombra=True,chao=True,dentro=Zb)
c=solta(corpo_,a,p); B=np.dstack([c,a*255]).astype(np.float32); B=cv2.resize(B,(1080,1920),interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(B[...,:3],(0,0),1.6); B[...,:3]+= (B[...,:3]-b)*.45; B=np.clip(B,0,255)
z=cv2.GaussianBlur(B[...,3],(0,0),1.9)/255; B[...,3]=np.clip((z-.36)/.34,0,1)*255 # borda lisa
mt=np.zeros((1920,1080),np.uint8); mt[452:492,520:538]=1; B[...,:3]=cv2.inpaint(np.clip(B[...,:3],0,255).astype(np.uint8),mt,5,cv2.INPAINT_TELEA)
q=B[...,:3]
for t,x,y,l,g,f in [(passaro,733,770,44,-6,.9),(flor,744,820,34,0,.85)]: q=cola(q,t,x,y,l,g,f)
B[...,:3]=q
# encaixe da cabeça: olhos, nariz e boca oficiais -> os da pose
X=np.array([(258.1,438.3),(376.1,423.8),(311,506),(284.9,557.3),(387.7,544.1)],np.float32)*1.5; Y=np.array([(306.1,214),(371.3,206.4),(338.1,247.8),(321.4,273.3),(374.6,266.9)],np.float32)*1.5; M,_=cv2.estimateAffinePartial2D(X,Y); print('escala',np.hypot(M[0,0],M[0,1]).round(3))
pol=np.array([(120,60),(120,470),(205,560),(248,612),(290,642),(330,656),(378,646),(430,612),(462,560),(466,640),(476,730),(500,806),(560,822),(668,770),(668,690),(610,560),(575,420),(575,60)],np.float32)*1.5; mk=np.zeros((1920,1080),np.float32); cv2.fillPoly(mk,[pol.astype(np.int32)],1); mk=cv2.GaussianBlur(mk,(0,0),2)
# apaga a cabeça antiga (fica só pescoço para baixo)
old=np.zeros((1920,1080),np.float32); cv2.fillPoly(old,[(np.array([(230,40),(230,240),(290,278),(318,299),(345,308),(372,299),(400,272),(420,235),(520,330),(520,40)],np.float32)*1.5).astype(np.int32)],1); B[...,3]*=1-cv2.GaussianBlur(old,(0,0),1.5)
# pernas espelhadas
cx=356*1.5; Fm=np.float32([[-1,0,2*cx],[0,1,0]]); E=cv2.warpAffine(B,Fm,(1080,1920)); y=np.arange(1920)[:,None]; x=np.arange(1080)[None]; w=np.zeros((1920,1080),np.float32); cv2.fillPoly(w,[(np.array([(272,604),(247,680),(228,760),(228,800),(0,800),(0,1280),(720,1280),(720,800),(484,800),(484,760),(465,680),(440,604)],np.float32)*1.5).astype(np.int32)],1); w=cv2.GaussianBlur(w,(0,0),1.2)[...,None]
def mistura(P,Q,w): # com alfa pré-multiplicado
    pa=P.copy(); pa[...,:3]*=pa[...,3:]/255; qa=Q.copy(); qa[...,:3]*=qa[...,3:]/255; o=pa*(1-w)+qa*w; return o
B1=mistura(B,B,np.zeros_like(w)); B2=mistura(B,E,w)
def quadro(f,i):
    h=monta(f).astype(np.float32); h[...,3]*=mk; h[...,:3]*=h[...,3:]/255; h=cv2.warpAffine(h,M,(1080,1920),flags=cv2.INTER_AREA); o=B1 if int(i/15/.52)%2==0 else B2; o=o*(1-h[...,3:]/255)+h; k=np.maximum(o[...,3:],1)/255; o=np.dstack([o[...,:3]/k,o[...,3:]]); return np.clip(o,0,255).astype(np.uint8)
Q=sorted(glob.glob(S+f'lp/{pasta}/*.png'))
if so is not None:
    v=[]
    for i in(so,so+8):
        q=quadro(Q[i%len(Q)],i).astype(np.float32); k=q[...,3:]/255; v.append(q[...,:3]*k+np.array((190,215,235),np.float32)*(1-k))
    cv2.imwrite(SAI,np.hstack(v)[40:1880].astype(np.uint8)); sys.exit()
P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','15','-i','-','-vf','fps=30','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf','18','-b:v','0','-cpu-used','5','-row-mt','1','-threads','4','-auto-alt-ref','0','-g','30',SAI],stdin=subprocess.PIPE)
for i,f in enumerate(Q+[Q[-1]]): P.stdin.write(quadro(f,i).tobytes())
P.stdin.close(); print(SAI,len(Q),P.wait())
