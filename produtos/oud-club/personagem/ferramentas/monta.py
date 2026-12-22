import sys;sys.path.insert(0,'/tmp/personagem')
from aplica import *; import subprocess,os; from limpa2 import *
quem,pasta,saida=sys.argv[1:4]
T={'A':[(passaro,880,1432,122,-4,.82),(flor,914,1580,88,4,.72)],'B':[(passaro,906,1464,98,-2,.9),(flor,926,1568,66,2,.85)]}[quem]
ref=cv2.imread(S+('A_limpa.png' if quem=='A' else 'ia/res/pb_perfume.png')); R=cv2.resize(ref,(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32)
o=R.copy()
for t,x,y,l,g,f in T: o=cola(o,t,x,y,l,g,f)
D=np.zeros((1920,1080,3),np.float32); D=o-R  # tatuagem como diferença fixa
cv2.imwrite(S+f'{quem}_tatuada.png',np.clip(o,0,255).astype(np.uint8))
if pasta=='-': cv2.imwrite(S+'t.jpg',np.clip(o,0,255).astype(np.uint8)[1150:1750,620:1060]); sys.exit()
caps=[(-1,1.46),(1.46,2.5),(2.56,3.5),(3.5,4.24),(4.24,5.25),(5.32,6.4),(6.4,7.7)]; leg=[cv2.imread(S+f'leg{i}.png',-1).astype(np.float32) for i in range(7)]
idx=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(228)
if len(sys.argv)<=4:
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-t','7.6','-i',S+'v/a.mp4','-map','0:v','-map','1:a','-af','afade=t=out:st=7.45:d=0.15,loudnorm=I=-14:TP=-2','-ar','48000','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',saida],stdin=subprocess.PIPE)
F=[]; PP=prep2(ref,quem); PL=prep2(ref,quem,True)
for i in idx:
    t=i/30; im=cv2.resize(limpa2(cv2.imread(f"{'fA2' if quem=='A' and i>=159 else pasta}/{i:04d}.png"),ref,PL if i>=159 else PP),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32); b=cv2.GaussianBlur(im,(0,0),1.6); im=im+(im-b)*.45+D
    z=1.0+.035*t/7.6+.004*np.sin(t*2.6); dy=3*np.sin(t*2.6); M=cv2.getRotationMatrix2D((540,900),.5*np.sin(t*1.3),z); M[1,2]+=dy; im=cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    for (a,f),g in zip(caps,leg):
        if a<=t<f: o=min(1,(t-a)/.12+.1,(f-t)/.1); k=g[...,3:]/255*o; im[1600:1800]=im[1600:1800]*(1-k)+g[...,:3]*k
    im=np.clip(im,0,255).astype(np.uint8)
    if len(sys.argv)>4: F.append(cv2.resize(im,(360,640)))
    else: p.stdin.write(im.tobytes())
if F: cv2.imwrite(saida,np.hstack(F))
else: p.stdin.close(); print(p.wait())
