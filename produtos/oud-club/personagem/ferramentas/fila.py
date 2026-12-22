# lê pedidos de fila/*.json {ref, prompt, w, h, seed, out} e grava out; termina com fila/fim
import json,glob,os,time,numpy as np,openvino as ov,openvino_genai as g
from PIL import Image
os.makedirs('fila',exist_ok=True);os.makedirs('res',exist_ok=True)
t=time.time();p=g.Image2ImagePipeline('flux2','CPU');print('carregou',round(time.time()-t,1),flush=True)
while not os.path.exists('fila/fim'):
    L=sorted(glob.glob('fila/*.json'))
    if not L: time.sleep(1);continue
    f=L[0];q=json.load(open(f));t=time.time()
    try:
        im=Image.open(q['ref']).convert('RGB').resize((q['w'],q['h']),Image.LANCZOS)
        r=p.generate(q['prompt'],ov.Tensor(np.array(im,np.uint8)[None]),width=q['w'],height=q['h'],num_inference_steps=q.get('steps',4),rng_seed=q.get('seed',1))
        Image.fromarray(r.data[0]).save('res/'+q['out']);print(q['out'],round(time.time()-t,1),flush=True)
    except Exception as e: print('ERRO',q['out'],str(e)[:600],flush=True)
    os.rename(f,f+'.feito')
