# voz natural: encurta só silêncio longo (deixa respirar), leve 1,05x e refaz os tempos por letra; cria o mapa tempo antigo -> novo
import json,subprocess,numpy as np
V=1.05; d=json.load(open('narr_align.json')); a=d['alignment']; S,E=a['character_start_times_seconds'],a['character_end_times_seconds']; sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','narr.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32); n=sr//100
e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); q=e<.006; sil=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        sil.append((i*.01,j*.01)); i=j
    else: i+=1
fim=[E[y-1] for v in d['spans'].values() for _,y in v]; cena=[E[v[-1][1]-1] for v in d['spans'].values()]
tira=[]
for s,t in sil:
    L=t-s
    if s<.02: tira.append((0,max(0,t-.02))); continue
    if t>len(x)/sr-.05: tira.append((s+.08,len(x)/sr)); continue
    ponto=any(abs(f-s)<.35 or s<=f<=t for f in fim); troca=any(abs(f-s)<.35 or s<=f<=t for f in cena); m=.36 if troca else .27 if ponto else .17
    if L>m: tira.append((s+m*.55,t-m*.45))
def mapa(t): return (t-sum(max(0,min(t,b)-a_) for a_,b in tira))/V
out=[];p=0
for a_,b in tira+[(len(x)/sr,)*2]:
    g=x[int(p*sr):int(a_*sr)].copy(); f=min(240,len(g)//2)
    if f: g[:f]*=np.linspace(0,1,f); g[-f:]*=np.linspace(1,0,f)
    out.append(g); p=b
np.concatenate(out).astype(np.float32).tofile('/tmp/v.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','/tmp/v.f32','-af',f'rubberband=tempo={V}:pitchq=quality:formant=preserved','-ac','2','voz.wav'],check=True)
W=[]
for k,v in d['spans'].items():
    for fr,(s,t) in enumerate(v):
        cur=None
        for i in range(s,t):
            c=d['text'][i]
            if c==' ': cur=None; continue
            if cur is None: cur=dict(w='',s=mapa(S[i]),e=0,c=k,f=fr,l=[]); W.append(cur)
            cur['w']+=c; cur['e']=mapa(E[i]); cur['l'].append([c.lower(),round(mapa(S[i]),3),round(mapa(E[i]),3)])
for w in W: w['s'],w['e']=round(w['s'],3),round(w['e'],3)
json.dump(W,open('palavras.json','w'),ensure_ascii=False)
O=json.load(open('v1/palavras.json')); assert [w['w'] for w in O]==[w['w'] for w in W]
CORTE=[4.4667,6.8,10.5667,13.1333,16.0333,17.8,20.3333,22.9333,26.7667,28.7,31,32.8667,36.0667,39.2]; FIM=41.9; r=lambda t:round(round(t*30)/30,4)
A=[(0,0)]; nc={}
for c in CORTE:
    i=next(i for i,w in enumerate(O) if w['s']>c-.02); lead=min(.13,max(.0,O[i]['s']-c)); nc[c]=r(max(W[i]['s']-lead,W[i-1]['e']-.02 if W[i]['s']-W[i-1]['e']>.04 else W[i]['s']-.03))
P=[(o['s'],w['s']) for o,w in zip(O,W) if o['s']>.05]+list(nc.items())+[(O[-1]['e'],W[-1]['e']),(FIM,r(W[-1]['e']+.12))]
for o,w in sorted(P):
    if o-A[-1][0]>.03 and w-A[-1][1]>.02: A.append((o,w))
    elif o in nc or o==FIM: A[-1]=(o,w)
fimn=A[-1][1]; A.append((FIM+3.2,round(fimn+3.2,4))); json.dump(dict(a=A,cortes=nc,fim=fimn),open('mapa.json','w'))
print('cortes',nc,'\nfim da fala',W[-1]['e'],'vídeo',A[-1][1]); rz=[(round((A[i+1][1]-A[i][1])/(A[i+1][0]-A[i][0]),2),A[i][0]) for i in range(len(A)-1)]; print('razões extremas',sorted(rz)[:4],sorted(rz)[-5:]); print([o for o in nc if o not in [q for q,_ in A]])
print('silêncio tirado',round(sum(b-a_ for a_,b in tira),2))
