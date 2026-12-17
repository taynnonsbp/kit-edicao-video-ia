# Estilo de vídeo — Oud Club Perfumes

> Vem do artefato "Padrões de vídeo Oud Club". **Substitui** o padrão Apple azul do kit: aqui o destaque é dourado.

## Formato principal
- [x] Pessoa falando para a câmera (séries "Perfume da semana", "Dúvida respondida")
- [x] Narrado sem rosto / só animação (dicas e listas, ex.: "5 motivos que seu perfume não fixa")
- [x] Misto

## Estilos escolhidos
1. Vitrine escura: frasco com luz dourada no 1º segundo, legenda já na tela. Usar no gancho.
2. Cartões de notas em vidro fosco com borda dourada, um por vez, na palavra dita.
3. Lista numerada ("MOTIVO 01"), alternando fundo marfim e preto, com "FAÇA ASSIM" em pílula dourada.

## Identidade visual
- Fundo: marfim #FAF7F2 ou preto quente #0E0C0A (com halo #3a2a12)
- Destaque: ouro #B98D4B · ouro escuro #8B6325 (texto no claro) · ouro claro #E2C27F (brilho)
- Fontes: Geist (títulos leves em caixa alta espaçada; legenda em Geist forte) + Fraunces itálica dourada na ênfase
- Selo OC (mark.webp) no canto superior esquerdo; separador = linha fina + estrela do logo
- Proibido: azul, neon, cores fortes, emoji na tela, logo de outras marcas, "réplica/cópia"

## Ritmo e som
- Duração alvo: 20–40 s produto; até 60 s explicação
- Movimento mais lento que o padrão: zoom suave, corte a cada 2–4 s
- Efeitos sonoros bem baixos: brilho no dourado, whoosh leve, toque nas etiquetas. Sem música no arquivo.
- Encerramento: logo OC com brilho + "Curte · Comenta e Compartilha" em dourado — usar o vídeo padrão da marca (6 s, enviado em 17/12/2026; cortar os 0,33 s iniciais vazios) + pílula @oudclub.perfumes embaixo

## Narração (padrão de todas as dublagens)
- ElevenLabs, voz **Sarah** (`EXAVITQu4vr4xnSDxMaL`), modelo `eleven_multilingual_v2`, idioma pt,
  stability 0.45 · similarity 0.8 · style 0.25 · velocidade 1.05; no mix, +6 % (atempo 1.06).
- Gerar o texto inteiro numa chamada só (`kit/narracao_elevenlabs.py`) para a fala sair fluida; os tempos de cada
  cena e das palavras-gatilho saem do alinhamento por caractere.
- Escrever siglas normais (EDT, EDP, parfum): a ElevenLabs pronuncia bem.
- Voz ~9 dB acima dos efeitos; final −14 LUFS, pico −2 dBTP.
- Logo no frasco: selo OC (mark.webp) com fundo transparente, direto no vidro (sombra leve para destacar), em todo frasco desenhado.
