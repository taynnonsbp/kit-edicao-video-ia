# aperta as pausas entre frases (<=0,14 s; 0,24 s entre cenas), acelera e refaz os tempos por letra
import json,subprocess,re
V=1.165; d=json.load(open('narr_align.json')); a=d['alignment']; S,E=a['character_start_times_seconds'],a['character_end_times_seconds']
F=[(k,x,y) for k,v in d['spans'].items() for x,y in v]; ini=[];t=0.05;fl=[];lab=[];L=[]
for i,(k,x,y) in enumerate(F):
    s,e=max(0,S[x]-.03),E[y-1]+.05; prox=F[i+1][0] if i+1<len(F) else None; pausa=.0 if prox is None else (.20 if prox!=k else .08)
    fl.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={e-s-.03:.3f}:d=0.03,apad=pad_dur={pausa}[a{i}]"); lab.append(f'[a{i}]')
    for j in range(x,y): L.append((k,i,d['text'][j],(t-.05+S[j]-s)/V,(t-.05+E[j]-s)/V))
    t+=e-s+pausa
fl.append(''.join(lab)+f"concat=n={len(F)}:v=0:a=1,rubberband=tempo={V}:pitchq=quality,aresample=48000[o]")
r=subprocess.run(['ffmpeg','-v','error','-y','-i','narr.mp3','-filter_complex',';'.join(fl),'-map','[o]','-ac','2','voz.wav'],capture_output=True,text=True)
if r.returncode: 
    fl[-1]=fl[-1].replace(f"rubberband=tempo={V}:pitchq=quality",f"atempo={V}"); print('atempo'); subprocess.run(['ffmpeg','-v','error','-y','-i','narr.mp3','-filter_complex',';'.join(fl),'-map','[o]','-ac','2','voz.wav'],check=True)
W=[];cur=None
for k,i,c,s,e in L:
    if c==' ': cur=None; continue
    if cur is None or cur['f']!=i: cur=dict(w='',s=s,e=e,c=k,f=i,l=[]); W.append(cur)
    cur['w']+=c; cur['e']=e; cur['l'].append([c.lower(),round(s,3),round(e,3)])
for w in W: w['s']=round(w['s'],3); w['e']=round(w['e'],3)
json.dump(W,open('palavras.json','w'),ensure_ascii=False)
for k in d['spans']: q=[w for w in W if w['c']==k]; print(k,q[0]['s'],q[-1]['e'])
for w in W: print(w['s'],w['w'],end=' | ')
