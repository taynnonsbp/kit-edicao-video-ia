"""Faz a personagem falar a narração: letra -> forma de boca; cabeça, olhos e sobrancelha vêm da gravação real.
uso: fala.py <ref.png> <pasta> <t0> <t1> [fps=15] [desloca]   (tempos do vídeo final)   | fala.py <ref> <pasta> prova"""
import sys; sys.path.insert(0,'/tmp/personagem')
from lp import *; import anima as A,pickle,json,unicodedata
from final import suave
from scipy.ndimage import gaussian_filter1d as gf
P='/home/user/kit-edicao-video-ia/produtos/oud-club/videos/2026-12-22-tres-momentos/palavras.json'
BOCA=[6,12,14,17,19,20]
# quadro real que serve de molde para cada forma
F=dict(fecha=56,rep=172,a=88,A=152,e=140,i=132,o=52,u=44,f=96,s=40,l=40,r=100)
LET=dict(a='a',á='A',ã='a',â='a',à='a',e='e',é='a',ê='e',i='i',í='i',y='i',o='o',ó='A',ô='o',õ='o',u='u',ú='u',w='u',m='fecha',b='fecha',p='fecha',f='f',v='f',r='r',l='l',n='l',t='s',d='s',s='s',z='s',c='s',ç='s',x='s',j='u',g='s',q='s',k='s',h=None)
mov=suave(); cru=pickle.load(open('mov.pkl','rb')); n=mov[-1]; E={k:cru[v]['e'] for k,v in F.items()}
W=json.load(open(P)); L=[(LET.get(c),s,e) for w in W for c,s,e in w['l']]; L=[(k,s,e) for k,s,e in L if k]
def boca(t):
    t=t+.02; tot=0;acc=0
    for k,s,e in L:
        if e<t-.25 or s>t+.25: continue
        m,d=(s+e)/2,max(.028,(e-s)/2); g=np.exp(-.5*(max(0,abs(t-m)-d*.6)/.034)**2)*(2.4 if k=='fecha' else 1.5 if k in'aAoe' else 1); acc=acc+E[k]*g; tot+=g
    r=.12; return (acc+E['rep']*r)/(tot+r)
eo=gf(np.array([x['e'] for x in cru]),.6,axis=0)
def pp(j,N=228): j%=2*(N-1); return j if j<N else 2*(N-1)-j
def quadro(t,des=0):
    j=pp(int(round(t*30))+des); e=eo[j].copy(); b=boca(t); e[BOCA]=b[BOCA]; m=mov[j]; return dict(a=m['a'],t=m['t'],s=m['s'],e=e,k=n['k'])
if __name__=='__main__':
    ref,pasta=sys.argv[1:3]; A.mv=Mov()
    if sys.argv[3]=='prova':
        q=[]
        for k in F: e=eo[150].copy(); e[BOCA]=E[k][BOCA]; q.append(dict(a=n['a'],t=n['t'],s=n['s'],e=e,k=n['k']))
        A.anima(ref,q+[n],range(len(F)),len(F),pasta); print(list(F)); sys.exit()
    t0,t1=float(sys.argv[3]),float(sys.argv[4]); fps=float(sys.argv[5]) if len(sys.argv)>5 else 15; des=int(sys.argv[6]) if len(sys.argv)>6 else 0
    q=[quadro(t0+i/fps,des) for i in range(int(np.ceil((t1-t0)*fps)))]; A.anima(ref,q+[n],range(len(q)),len(q),pasta)
