# Personagem da Oud Club (caricatura da apresentadora)

Usar nos vídeos **explicativos**. Estado em 2026-12-22:

- `personagem.js` (desenho 2D em SVG): **recusado** ("deixe mais real, menos 2D"). Modelagem 3D na mão: também recusada.
- Caminho que funcionou: editar um quadro real do vídeo do vale-presente (0,4 s, sem legenda) com
  `OpenVINO/FLUX.2-klein-4B-int4-ov` + `openvino-genai` (roda na CPU, ~75 s por imagem de 576×768, 4 passos).
- Opções enviadas (ramo `entregas/2026-12-22-oud-club-caricatura`): A cinema 3D, B ilustração, C 3D caricata, D massinha.
  **Aguardando escolha.** Não usar versão com cara de foto: tem que parecer personagem.
- Manter sempre: rosto oval, testa alta, olhos castanhos, cabelo castanho-escuro preso em rabo cacheado com pontas loiras,
  argolas e corrente douradas, camiseta branca de manga soltinha, relógio preto.
- Voz: pedido para usar a voz dela nos vídeos ilustrativos. Só clonar no ElevenLabs com a autorização dela confirmada.
