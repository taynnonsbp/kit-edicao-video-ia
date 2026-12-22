"""quadros falados -> personagem recortada, com a pose certa, tatuagens e transparência (webm)
uso: pessoa.py <pasta> <pose.png|-> <saida.webm> [quadro]   (com quadro: só um teste em jpg)"""
import sys,os,subprocess,glob; S='/tmp/personagem/'; sys.path[:0]=[S,S+'lp',os.path.dirname(os.path.abspath(__file__))]
from limpa2 import *; from aplica import *; from recorta import alfa,solta,fundo
pasta,pose,saida=sys.argv[1:4]; ref=cv2.imread(S+'base-B.png'); PP=prep2(ref,'B',True); H,L=ref.shape[:2]
corpo=ref if pose=='-' else cv2.imread(pose)
R0=cv2.resize(corpo,(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32); o=R0.copy()
for t,x,y,l,g,f in [(passaro,906,1464,98,-2,.9),(flor,926,1568,66,2,.85)]: o=cola(o,t,x,y,l,g,f)
D=o-R0
if pose!='-':
    d=np.abs(corpo.astype(np.float32)-ref).max(-1); print('diferença no rosto',d[200:600,240:460].mean().round(2),'no braço',d[850:1150,560:660].mean().round(2))
# troca a região do braço que muda de pose
if pose!='-':
    m=(cv2.GaussianBlur(np.abs(corpo.astype(np.float32)-ref).max(-1),(0,0),2)>9).astype(np.uint8); m[:480]=0; m[:840,520:]=0; m[840:,520:]*=int('explicar' in pose); m=cv2.dilate(m,np.ones((25,25),np.uint8)).astype(np.float32); rosto_=np.zeros((H,L),np.float32); cv2.fillPoly(rosto_,[np.array([(208,300),(215,560),(262,612),(330,655),(520,655),(520,300)],np.int32)],1); m=cv2.GaussianBlur(m*(1-rosto_),(0,0),3)[...,None]
else: m=np.zeros((H,L,1),np.float32)
Z=np.zeros((H,L),np.uint8); Z[425:830,520:]=1; Z[840:1130,470:580]=1; Z[425:735,560:]=2; Z[690:735,560:625]=1
aest,pf=alfa(corpo,tol=9,sombra=False,dentro=Z)
def monta(f):
    im=limpa2(cv2.imread(f),ref,PP).astype(np.float32); im=im*(1-m)+corpo*m; im=np.clip(im,0,255).astype(np.uint8); a,p=alfa(im,tol=10,sombra=True,dentro=Z); w=np.clip((np.arange(H)-640)/40,0,1)[:,None].astype(np.float32); a=a*(1-w)+aest*w
    c=solta(im,a,p); c=cv2.resize(c.astype(np.float32),(1080,1920),interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(c,(0,0),1.6); c=np.clip(c+(c-b)*.45+D,0,255); A=np.clip(cv2.resize(a,(1080,1920),interpolation=cv2.INTER_CUBIC),0,1); return np.dstack([c,A*255]).astype(np.uint8)
Q=sorted(glob.glob(S+f'lp/{pasta}/*.png'))
if len(sys.argv)>4:
    q=monta(Q[int(sys.argv[4])]).astype(np.float32); k=q[...,3:]/255; v=np.hstack([q[...,:3]*k+np.array(c,np.float32)*(1-k) for c in((40,90,150),(170,225,235))]); cv2.imwrite(saida,cv2.resize(v,(1080,960),interpolation=cv2.INTER_AREA)); sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','15','-i','-','-vf','fps=30','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf','18','-b:v','0','-cpu-used','5','-row-mt','1','-threads','4','-auto-alt-ref','0','-g','30',saida],stdin=subprocess.PIPE)
for f in Q+[Q[-1]]: p.stdin.write(monta(f).tobytes())
p.stdin.close(); print(saida,len(Q),p.wait())
