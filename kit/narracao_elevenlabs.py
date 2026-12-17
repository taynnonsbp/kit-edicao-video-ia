"""Narração padrão (ElevenLabs) com tempo por caractere, numa chamada só (fala fluida, sem emendas).

Uso: python kit/narracao_elevenlabs.py linhas.json saida_prefixo [--voice ID]
  linhas.json = {"cena1": ["frase 1", "frase 2"], "cena2": [...]}  (a ordem das chaves é a ordem da fala)
  Gera <prefixo>.mp3 e <prefixo>_align.json (texto, spans por cena/frase, tempos por caractere).

Chave: variável ELEVENLABS_API_KEY ou, na nuvem, o segredo de rede de api.elevenlabs.io (o proxy injeta).
Padrão de voz do kit: Sarah (EXAVITQu4vr4xnSDxMaL), eleven_multilingual_v2, pt, velocidade 1.05;
no mix acelere 1.06× (atempo) e use os tempos /1.06.
"""
import json, os, sys, base64, urllib.request
args = sys.argv[1:]
voice = "EXAVITQu4vr4xnSDxMaL"
if "--voice" in args:
    i = args.index("--voice"); voice = args[i + 1]; del args[i:i + 2]
src, out = args
L = json.load(open(src, encoding="utf8"))
text, spans = "", {}
for k, sents in L.items():
    spans[k] = []
    for s in sents:
        if text: text += " "
        spans[k].append([len(text), len(text) + len(s)]); text += s
body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "language_code": "pt",
    "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 1.05}}).encode()
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128", data=body,
    headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy"), "Content-Type": "application/json", "User-Agent": "curl/8.5.0"}, method="POST")
d = json.loads(urllib.request.urlopen(req, timeout=300).read())
open(out + ".mp3", "wb").write(base64.b64decode(d["audio_base64"]))
json.dump({"text": text, "spans": spans, "alignment": d["alignment"], "voice": voice}, open(out + "_align.json", "w"), ensure_ascii=False)
print(f"{len(text)} caracteres -> {out}.mp3")
