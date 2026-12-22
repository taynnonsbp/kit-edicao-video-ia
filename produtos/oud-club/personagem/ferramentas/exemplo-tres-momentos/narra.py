"""narração natural: eleven_v3, sem acelerar, uma chamada só, com tempo por letra"""
import json,os,base64,urllib.request
L=json.load(open('narracao.json')); text='';sp={}
for k,v in L.items():
    sp[k]=[]
    for s in v:
        if text: text+=' '
        sp[k].append([len(text),len(text)+len(s)]); text+=s
b=dict(text=text,model_id='eleven_v3',language_code='pt',voice_settings=dict(stability=.5))
r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/XrExE9yKIg1WjnnlVkGX/with-timestamps?output_format=mp3_44100_128',data=json.dumps(b).encode(),headers={'xi-api-key':'proxy','Content-Type':'application/json','User-Agent':'curl/8.5.0'})
try: d=json.loads(urllib.request.urlopen(r,timeout=100).read())
except urllib.error.HTTPError as e: raise SystemExit(f'{e.code} '+e.read().decode()[:400])
open('narr.mp3','wb').write(base64.b64decode(d['audio_base64'])); a=d['alignment']; json.dump(dict(text=text,spans=sp,alignment=a,voice='Matilda v3'),open('narr_align.json','w'),ensure_ascii=False)
S,E=a['character_start_times_seconds'],a['character_end_times_seconds']; print(len(text),len(S),''.join(a['characters'])==text)
for k,v in sp.items():
    for x,y in v: print(k,round(S[x],2),round(E[y-1],2),text[x:y][:70])
