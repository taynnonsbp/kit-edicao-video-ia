# Personagem da Oud Club (caricatura da apresentadora)

Desenho em SVG por partes, feito a partir do vídeo do vale-presente (2026-12-18). Usar nos vídeos **explicativos**.

- Código: `personagem.js`. `personagem({ pose, boca, olhos, sobrancelha, inclina, olhar, balanco })` devolve o SVG com fundo transparente.
- Poses: acenar, apontar, perfume, vale, explicar, pensar.
- Bocas: sorriso, fechada, a, e, o, m, f. Olhos: aberto, meio, piscada, feliz.
- Fala: use o tempo por palavra da transcrição e troque a boca pelas letras (a→a, e/i→e, o/u→o, m/b/p→m, f/v→f).
- Vida: piscar a cada 1,5–3 s, balançar a cabeça ±3° e o cabelo um pouco atrasado; trocar de pose na palavra exata.
- Traços que não mudam: cabelo liso preso, rabo cacheado com pontas loiras, argolas duplas, correntinha, camiseta branca
  de manga soltinha, relógio preto e tatuagem no mesmo braço.
- Um personagem por página: os ids do SVG são fixos (para vários ao mesmo tempo, use cada um em `<img>`).
