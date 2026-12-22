from lp import *
import pickle
def anima(ref,mov,idx,neutro,pasta,cab=.75,boca=1.0,reduz=1):
    os.makedirs(pasta,exist_ok=True); im=cv2.imread(ref); o=rosto(im); c,t,r,u=recorte(o,float(os.environ.get('ESC','2.3')),float(os.environ.get('VY','-.125'))); A=matriz(c,t,r,u,256);A5=matriz(c,t,r,u,512)
    x=cv2.warpAffine(im,A,(256,256),flags=cv2.INTER_AREA); s=mv(x); F=M('appearance_feature_extractor')([ent(x)])[0]; xs=pontos(s); Rs=rot(*s['a']); n=mov[neutro]; ST=M('stitching');W=M('warping_spade-fix')
    H,L=im.shape[:2]; m=np.zeros((512,512),np.float32); cv2.rectangle(m,(48,40),(464,472),1,-1); m=cv2.GaussianBlur(m,(0,0),16); inv=cv2.invertAffineTransform(A5); mk=cv2.warpAffine(m,inv,(L,H))[...,None]; nomes=[i.any_name for i in W.inputs]; t0=time.time()
    for j,i in enumerate(idx):
        d=mov[i]; Rr=rot(*(s['a']+(d['a']-n['a'])*cab)); e=s['e']+(d['e']-n['e'])*boca; xd=pontos(s,Rr,e,s['s']*(1+(d['s']/n['s']-1)*.5),s['t']+(d['t']-n['t'])*.5)
        q=np.asarray(ST([np.concatenate([xs.ravel(),xd.ravel()])[None].astype(np.float32)])[0]).ravel(); xd=xd+q[:63].reshape(21,3); xd[:,:2]+=q[63:65]
        g={}
        for nm in nomes: g[nm]=F if 'feature' in nm else (xd[None] if 'driv' in nm else xs[None])
        y=np.asarray(W(g)[0])[0].transpose(1,2,0); y=cv2.cvtColor((np.clip(y,0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR)
        b=cv2.warpAffine(y,inv,(L,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); cv2.imwrite(f'{pasta}/{i:04d}.png',(b*mk+im*(1-mk)).astype(np.uint8))
        if j%20==0: print(pasta,j,len(idx),round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    mv=Mov(); D=sorted(glob.glob('q30/*.jpg'))
    if not os.path.exists('mov.pkl'): t=time.time();pickle.dump(movimento(mv,D),open('mov.pkl','wb'));print('mov',time.time()-t)
    mov=pickle.load(open('mov.pkl','rb')); ref,pasta,neutro=sys.argv[1],sys.argv[2],int(sys.argv[3]); idx=eval(sys.argv[4]) if len(sys.argv)>4 else range(len(mov)); anima(ref,mov,idx,neutro,pasta)
