# Personagem da Oud Club (apresentadora em versão animada)

Usar nos vídeos **explicativos**. Estado em 2026-12-22:

- **Personagem oficial: B (ilustração)**, escolhida em 2026-12-22. Arte fechada: não mudar o rosto, o traço nem as cores.
- Recusados: desenho 2D em SVG, modelagem 3D na mão e as opções A (cinema 3D), C (3D caricata) e D (massinha).
- Arquivos no ramo `entregas/2026-12-22-oud-club-caricatura`: `personagem-oficial.png` (com tatuagens), `base-B.png` (sem tatuagens,
  usar como referência para novas poses e para animar) e `teste-B-falando.mp4`.
- Não usar versão com cara de foto: tem que parecer personagem.

## O que não pode faltar
Rosto oval, testa alta, olhos castanhos, cabelo castanho-escuro preso em rabo cacheado com pontas loiras, argolas e corrente
douradas, camiseta branca de manga soltinha e, no braço à direita da tela, **as tatuagens** (pássaro de asas abertas, beija-flor
em traço fino e flor) e o relógio preto. O relógio fica sempre nesse mesmo braço.

## Como foi feito (tudo local, a imagem dela não sai da máquina)
1. **Imagem:** `ferramentas/fila.py` com `OpenVINO/FLUX.2-klein-4B-int4-ov` (Hugging Face). 576×768 leva ~75 s; 720×1280, ~5 min e
   ~14 GB de memória: não rodar nada pesado junto, senão o processo cai.
2. **Tatuagens:** `tat.py` extrai o traço real do vídeo (31,9 s e 33,6 s); `aplica.py` aplica na pele.
3. **Fala:** `lp.py`, `anima.py`, `final.py` passam boca, olhos e cabeça do vídeo real para a personagem. Modelos: LivePortrait em ONNX
   (`warmshao/FasterLivePortrait`, pasta `liveportrait_onnx`) e YuNet (`opencv/face_detection_yunet`), em `mod/`. ~2 s por quadro.
   Expressão neutra de referência: 47,5 s do vídeo (boca fechada). Usar `ESC=2.65 VY=-.15` para não cortar o cabelo.
4. **Montagem:** `limpa2.py` tira a sombra em volta do cabelo; `monta.py` junta tatuagem, legenda e áudio.

Os scripts são os do teste, com caminhos em `/tmp/personagem`: ajustar antes de reusar.

## Voz
Pedido: usar a voz dela nos vídeos ilustrativos. O teste usa a gravação original. Clonar no ElevenLabs só com a autorização dela.

## Fala com narração (sem gravação dela)
`ferramentas/fala.py` transforma cada letra da narração em forma de boca (moldes tirados da gravação real) e usa os movimentos reais de
cabeça e olhos. Primeiro uso: vídeo "três momentos" (2026-12-22), com a voz padrão do kit (Sarah). Copiar de
`ferramentas/exemplo-tres-momentos/`: `pessoa.py` (recorte com transparência), `anda.py` (caminhada com pernas alternadas),
`recorta.py` (ingredientes), `src.html` (cenas, névoa e legendas).

Poses prontas no ramo `entregas/2026-12-22-oud-club-caricatura`: `pose-apontando.png`, `pose-apresentando.png`, `pose-caminhando.png`
(corpo; a cabeça oficial é colocada por cima, porque o cabelo saiu claro). O rosto é idêntico nas poses de meio corpo: basta animar a base.

Cuidado: no HyperFrames, `transformOrigin` dentro do GSAP é ignorado; definir `transform-origin` no CSS.
