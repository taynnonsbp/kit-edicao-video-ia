# Estilo de vídeo — Oud Club (modelo padrão da loja)

> Modelo usado em todos os vídeos da loja. Composição pronta em `modelo/index.html` (copie para o
> `src/` do template e troque as cenas) e efeitos de exemplo em `modelo/cues-exemplo.json`.
> Primeiro vídeo: vale-presente de Natal (2026-12-18).

## Formato principal
- [x] Pessoa falando para a câmera, na loja, com o produto na mão

## Cenas (alternar)
1. Pessoa falando com chips de vidro no topo (ícone dourado + 1–2 palavras) na palavra exata.
2. Placa clara (`#faf8f4`) só de texto: linha cinza + palavra grande Geist + ênfase Fraunces itálica dourada.
3. Tela dividida: vídeo vira card embaixo; em cima, cards numerados ("opção 01", "passo 1-2-3").
4. Ilustração do vale-presente (cartão branco com fita e borda dourada, brilho passando).

## Jogo de câmera (padrão da loja)
- Começa perto do rosto e abre (gancho); punch-in de 8% nos cortes; aproximação lenta nas frases emotivas.
- Zoom no **produto na palavra**: "perfume" → frasco na mão; "vale-presente" → o vale na mão (rosto + vale no quadro).
- Close no rosto nas palavras fortes ("dica", "feliz", "qual perfume"); tremida curta em urgência ("última hora").
- Troca de take com zoom + desfoque; final abre mostrando perfume e vale. Na tela dividida, aproximação lenta no card.
- Código: função `F(px,py,s)` em `modelo/index.html` (enquadra um ponto do vídeo sem mostrar borda).

## Identidade visual
- Fundo: `#faf8f4` (branco quente da loja).
- Destaque: **dourado** (degradê `#f1d690 → #c89b45 → #9a7124`). Substitui o azul do kit nesta loja.
- Fontes: Geist (texto) + Fraunces itálica (palavra de ênfase, em dourado).
- Ícones: lucide em quadrado arredondado com degradê dourado e traço branco.
- Elementos proibidos: logo da loja desenhado (escrever o nome em texto), cores saturadas.

## Legendas
- **Brancas**, blocos de até 3 palavras com fade, sobre faixa escura translúcida
  (`rgba(22,18,12,.46)` + blur) — a camiseta/parede clara não deixa branco puro legível.
- Palavra mais importante do bloco em **dourado** (Fraunces itálica), no máximo uma por bloco.

## Ritmo e som
- Duração alvo: até 60 s. Vários takes juntos, sem silêncios, aceleração 1,06×.
- Efeitos: pop (chip), swish (card), whoosh (placa/tela dividida), thud (título), chime (✓),
  sparkle/shimmer (vale-presente), tick (relógio/listas), whip (volta à tela cheia). Sem música.
- Encerramento (≤ 1,2 s): frase-tese (Geist + Fraunces dourada) + pílula com contorno dourado
  desenhado e o nome/@ da loja.
