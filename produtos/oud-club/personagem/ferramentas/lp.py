"""Transfere a fala/expressão de um vídeo (quadros d/*.jpg) para uma personagem parada."""
import numpy as np,cv2,openvino as ov,glob,sys,time,os
C=ov.Core();C.set_property({'CACHE_DIR':'cache'})
import openvino.opset13 as op
from openvino.frontend.onnx import ConversionExtension
def _gs(node):
    # amostragem trilinear 5D (zeros fora da borda) escrita com operações comuns
    x,g=node.get_input(0),node.get_input(1); I=lambda *v:op.constant(np.array(v,np.int64)); F=lambda v:op.constant(np.float32(v))
    al=node.get_attribute('align_corners',0); sh=op.shape_of(x,'i64'); pega=lambda t,i,ax:op.gather(t,op.constant(np.int64(i)),op.constant(np.int64(ax)))
    N,Cn,D,H,W=[op.unsqueeze(pega(sh,i,0),I(0)) for i in range(5)]; f=lambda t:op.convert(t,'f32'); gs=op.shape_of(g,'i64'); espaco=op.slice(gs,I(1),I(4),I(1)); n1=op.concat([N,I(-1)],0)
    co=[]
    for k,L in enumerate((W,H,D)):
        c=op.reshape(pega(g,k,4),n1,False); c=(op.multiply(op.multiply(op.add(c,F(1)),F(.5)),op.subtract(f(L),F(1))) if al else op.subtract(op.multiply(op.multiply(op.add(c,F(1)),F(.5)),f(L)),F(.5))); b=op.floor(c); co.append((b,op.subtract(c,b),f(L)))
    xf=op.reshape(x,op.concat([N,Cn,I(-1)],0),False); tot=None
    for z in(0,1):
        for y in(0,1):
            for w in(0,1):
                peso=None;ix=[]
                for (b,fr,L),s in zip(co,(w,y,z)):
                    i=op.add(b,F(s)); q=fr if s else op.subtract(F(1),fr); ok=op.convert(op.logical_and(op.greater_equal(i,F(0)),op.less(i,L)),'f32'); q=op.multiply(q,ok); peso=q if peso is None else op.multiply(peso,q)
                    ix.append(op.convert(op.minimum(op.maximum(i,F(0)),op.subtract(L,F(1))),'i64'))
                j=op.add(op.multiply(op.add(op.multiply(ix[2],H),ix[1]),W),ix[0]) # N,P
                v=op.gather_elements(xf,op.broadcast(op.unsqueeze(j,I(1)),op.concat([N,Cn,op.unsqueeze(pega(op.shape_of(j,'i64'),1,0),I(0))],0)),2)
                v=op.multiply(v,op.unsqueeze(peso,I(1))); tot=v if tot is None else op.add(tot,v)
    return op.reshape(tot,op.concat([N,Cn,espaco],0),False).outputs()
C.add_extension(ConversionExtension('GridSample3D','',_gs))
def M(f): return C.compile_model('mod/'+f+'.onnx','CPU')
def rosto(img,det={}):
    h,w=img.shape[:2];k=(w,h)
    if k not in det: det[k]=cv2.FaceDetectorYN.create('mod/yunet.onnx','',k,.5)
    _,f=det[k].detect(img)
    if f is None: return None
    f=max(f,key=lambda a:a[2]*a[3]); p=f[4:14].reshape(5,2); return np.r_[(p[0]+p[1])/2,(p[3]+p[4])/2]
def recorte(o,esc,vy):  # olho->boca define centro, tamanho e giro
    e,b=np.array(o[:2]),np.array(o[2:]);v=b-e;d=np.linalg.norm(v);u=v/d; t=2.1*d*esc; c=e+u*(.72*d+vy*t); r=np.array((u[1],-u[0])) # r = eixo x
    return c,t,r,u
def matriz(c,t,r,u,n):  # imagem -> recorte n×n
    s=n/t; A=np.array([[r[0],r[1]],[u[0],u[1]]])*s; return np.c_[A,np.array((n/2,n/2))-A@c].astype(np.float64)
def ent(x): return (cv2.cvtColor(x,cv2.COLOR_BGR2RGB).astype(np.float32)/255).transpose(2,0,1)[None]
def graus(p): p=p.reshape(-1); 
def ang(p):
    p=np.asarray(p).reshape(-1)
    if p.size==1: return float(p[0])
    q=np.exp(p-p.max());q/=q.sum(); return float((q*np.arange(66)).sum()*3-97.5)
def rot(p,y,r):
    p,y,r=np.radians((p,y,r)); X=np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]]);Y=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]);Z=np.array([[np.cos(r),-np.sin(r),0],[np.sin(r),np.cos(r),0],[0,0,1]]); return (Z@Y@X).T
class Mov:
    def __init__(s): s.m=M('motion_extractor')
    def __call__(s,x):
        o=[np.asarray(v) for v in s.m([ent(x)]).values()]; pit,yaw,rol,t,exp,sc,kp=o
        return dict(a=np.array((ang(pit),ang(yaw),ang(rol))),t=t.reshape(3),e=exp.reshape(21,3),s=float(sc.reshape(-1)[0]),k=kp.reshape(21,3))
def pontos(i,R=None,e=None,s=None,t=None):
    R=rot(*i['a']) if R is None else R;e=i['e'] if e is None else e;s=i['s'] if s is None else s;t=(i['t'] if t is None else t).copy();t[2]=0
    return (s*(i['k']@R+e)+t).astype(np.float32)
def movimento(mv,arqs):  # movimento do vídeo, com recorte suavizado
    P=[];ims=[cv2.imread(a) for a in arqs]
    for im in ims: P.append(rosto(im))
    P=[p if p is not None else None for p in P]; ok=[i for i,p in enumerate(P) if p is not None]; A=np.array([np.interp(range(len(P)),ok,[P[i][k] for i in ok]) for k in range(4)]).T
    print('rosto achado em',len(ok),'de',len(P)); out=[]
    for i,im in enumerate(ims):
        a=A[max(0,i-1):i+2].mean(0); c,t,r,u=recorte(a,2.2,-.1); r=np.array((1.,0.));u=np.array((0.,1.)); out.append(mv(cv2.warpAffine(im,matriz(c,t,r,u,256)[:2],(256,256),flags=cv2.INTER_AREA)))
    return out
