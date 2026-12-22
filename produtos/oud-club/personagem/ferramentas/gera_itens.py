# textos -> desenhos no mesmo estilo da personagem
import json,os,time,numpy as np,openvino_genai as g,sys
from PIL import Image
os.makedirs('ing',exist_ok=True)
EST=", polished digital illustration with clean thin dark outlines and rich painterly shading, warm elegant colors, soft studio light, single centered subject fully visible with wide empty margin, isolated on a perfectly plain flat cream background, no shadow, no text"
I=dict(frasco="one elegant rectangular clear glass perfume bottle filled with golden yellow perfume, polished gold cap, blank with no label, seen straight from the front",
algodao="one fluffy soft white cotton boll on a short brown stem",
limao="one bright yellow lemon next to a juicy lemon half showing the pulp, two green leaves",
bergamota="one green-yellow bergamot citrus fruit with bumpy skin next to a cut bergamot half, one glossy leaf",
laranja="one juicy round orange slice, translucent pulp, with a tiny white orange blossom",
rosa1="one closed pink rose bud on a short stem with green sepals, seen from the front",
rosa2="one half-open pink rose flower seen from the front, petals starting to unfold",
rosa3="one fully open lush pink rose flower seen from the front, many layered petals",
jasmim="a small cluster of delicate white jasmine flowers with golden centers and green leaves",
especiarias="two cinnamon sticks tied together with one star anise and a few pink peppercorns",
frutas="three ripe raspberries and one juicy sliced peach half with a leaf",
baunilha="three dark vanilla bean pods with one creamy yellow vanilla orchid flower",
madeira="a small stack of cut sandalwood logs showing golden brown wood grain and rings, a few wood shavings",
ambar="three translucent glowing golden amber stones")
p=g.Text2ImagePipeline('flux2','CPU'); t=time.time()
for k,v in I.items():
    if os.path.exists(f'ing/{k}.png'): continue
    z=704 if k in('frasco','rosa1','rosa2','rosa3') else 512
    r=p.generate(v+EST,width=z,height=z,num_inference_steps=4,rng_seed=7); Image.fromarray(r.data[0]).save(f'ing/{k}.png'); print(k,round(time.time()-t,1),flush=True)
r=p.generate("Empty interior of a sophisticated luxury perfume boutique hall in one-point perspective, cream marble floor with soft reflections, tall arched ivory walls, elegant golden shelves lined with perfume bottles on both sides, warm chandelier light, soft golden haze, polished digital illustration with clean thin dark outlines and rich painterly shading, no people, no text",width=640,height=1136,num_inference_steps=4,rng_seed=5); Image.fromarray(r.data[0]).save('ing/loja.png'); print('loja',round(time.time()-t,1),flush=True)
