"""Narração da Dandara com a voz padrão aprovada (../voz-padrao.json).
uso: narrar.py narracao.json [pasta de saída]
narracao.json: {"c1": ["Frase.", "Outra frase."], "c2": [...]}   (uma chave por cena)
Gera narr.mp3 + narr_align.json (se já existirem com o mesmo texto, reaproveita e não gasta crédito),
voz.wav (silêncio longo encurtado) e palavras.json (tempo de cada palavra e letra, usado pela legenda e por fala.py).
A chave vem de ELEVENLABS_API_KEY; na nuvem, o acesso já é liberado pelo ambiente."""
import sys,os,json,base64,subprocess,tempfile,urllib.request,urllib.error,numpy as np
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','voz-padrao.json')))
L=json.load(open(sys.argv[1])); D=sys.argv[2] if len(sys.argv)>2 else '.'; p=lambda f:os.path.join(D,f)
text='';sp={}
for k,v in L.items():
    sp[k]=[]
    for s in v:
        if text: text+=' '
        sp[k].append([len(text),len(text)+len(s)]); text+=s
try: d=json.load(open(p('narr_align.json'))); velho=d['text']==text and d.get('voice')==C['voz']+' v3' and os.path.exists(p('narr.mp3'))
except (OSError,ValueError): velho=False
if not velho:
    b=dict(text=text,model_id=C['model_id'],language_code=C['language_code'],voice_settings=C['voice_settings'])
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{C['voice_id']}/with-timestamps?output_format=mp3_44100_128",data=json.dumps(b).encode(),headers={'xi-api-key':os.environ.get('ELEVENLABS_API_KEY','proxy'),'Content-Type':'application/json','User-Agent':'curl/8.5.0'})
    try: q=json.loads(urllib.request.urlopen(r,timeout=110).read())
    except urllib.error.HTTPError as e: raise SystemExit(f'ElevenLabs {e.code}: '+e.read().decode()[:300])
    open(p('narr.mp3'),'wb').write(base64.b64decode(q['audio_base64'])); d=dict(text=text,spans=sp,alignment=q['alignment'],voice=C['voz']+' v3'); json.dump(d,open(p('narr_align.json'),'w'),ensure_ascii=False)
V=C['velocidade']; mx=C['silencio_maximo']; a=d['alignment']; S,E=a['character_start_times_seconds'],a['character_end_times_seconds']; sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p('narr.mp3'),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32); n=sr//100
q=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)])<.006; sil=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        sil.append((i*.01,j*.01)); i=j
    else: i+=1
fim=[E[y-1] for v in sp.values() for _,y in v]; cena=[E[v[-1][1]-1] for v in sp.values()]; perto=lambda F,s,t:any(abs(f-s)<.35 or s<=f<=t for f in F); tira=[]
for s,t in sil:
    if s<.02: tira.append((0,max(0,t-.02))); continue
    if t>len(x)/sr-.05: tira.append((s+.08,len(x)/sr)); continue
    m=mx['entre_cenas'] if perto(cena,s,t) else mx['entre_frases'] if perto(fim,s,t) else mx['dentro_da_frase']
    if t-s>m: tira.append((s+m*.55,t-m*.45))
mapa=lambda t:(t-sum(max(0,min(t,b)-c) for c,b in tira))/V
out=[];ini=0
for c,b in tira+[(len(x)/sr,)*2]:
    g=x[int(ini*sr):int(c*sr)].copy(); f=min(240,len(g)//2)
    if f: g[:f]*=np.linspace(0,1,f); g[-f:]*=np.linspace(1,0,f)
    out.append(g); ini=b
with tempfile.NamedTemporaryFile(suffix='.f32') as T:
    np.concatenate(out).astype(np.float32).tofile(T.name); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i',T.name,'-af',f'rubberband=tempo={V}:pitchq=quality:formant=preserved','-ac','2',p('voz.wav')],check=True)
W=[]
for k,v in sp.items():
    for fr,(s,t) in enumerate(v):
        cur=None
        for i in range(s,t):
            c=text[i]
            if c==' ': cur=None; continue
            if cur is None: cur=dict(w='',s=mapa(S[i]),e=0,c=k,f=fr,l=[]); W.append(cur)
            cur['w']+=c; cur['e']=mapa(E[i]); cur['l'].append([c.lower(),round(mapa(S[i]),3),round(mapa(E[i]),3)])
for w in W: w['s'],w['e']=round(w['s'],3),round(w['e'],3)
json.dump(W,open(p('palavras.json'),'w'),ensure_ascii=False); print('narração reaproveitada' if velho else 'narração nova',len(W),'palavras, fala termina em',W[-1]['e'],'s')
