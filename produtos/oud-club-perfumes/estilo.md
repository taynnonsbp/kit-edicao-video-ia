# Estilo de vídeo — Oud Club Perfumes

> Padrão "luxo dourado", tirado do logo (`assets/logo-oud-club.png`). Substitui a estética Apple azul do
> `CLAUDE.md` só nas cores e fontes; o resto das regras de ouro continua valendo (corte, ritmo, legenda em
> blocos de até 3 palavras, sem música, −14 LUFS).

## Formato principal
- [ ] Pessoa falando para a câmera
- [ ] Narrado sem rosto
- [x] Misto: pessoa apresentando + cenas do frasco (close, vitrine dourada, notas olfativas)

## Estilos escolhidos (máx. 3, para criar identidade)
1. **Pessoa falando (versão dourada)** — usar quando alguém apresenta um perfume, responde dúvida ou conta
   novidade. Legenda branca com a palavra de ênfase em serifada itálica dourada.
2. **Vitrine escura com brilho** (família "Escuro com brilho") — usar no gancho e quando o frasco aparece:
   fundo preto quente, uma luz dourada só no frasco, partículas finas de brilho, zoom lento.
3. **Cartões de notas olfativas** (receita "Cards, chips e listas") — usar para explicar o perfume: 3 cartões
   de vidro fosco com borda dourada: **Saída · Coração · Fundo**, entrando um por vez na palavra dita.

## Frases de destaque: texto direto sobre o vídeo (pedido em 17/12/2026)
- Para destacar uma frase ("cheiro de banho tomado", "na brisa do mar"), **não** usar placa creme por cima do vídeo:
  o texto surge direto sobre a pessoa, na altura do peito (y ≈ 1150–1500), no lugar da legenda (que some nesse trecho).
- Linha 1 em Geist branca 108 px; palavra-chave em Fraunces itálica dourado claro `#E2C27F` 156 px; sombra escura suave.
- Animação: cada palavra entra na hora em que é falada (desfoque → nítido, subindo); a palavra dourada entra letra a
  letra; depois um traço dourado se desenha embaixo (ou ondas, bolhas etc., conforme o assunto). Sai com desfoque
  subindo, e a legenda volta.

## Identidade visual
- Fundo claro: marfim `#FAF7F2` · Fundo escuro: preto quente `#0E0C0A`
- Cor de destaque (uma só): **ouro `#B98D4B`**
  - Para dar o efeito metálico do logo, o ouro vira degradê: `#8B6325 → #E2C27F → #9F7B43`
    (só em títulos grandes, linhas e bordas; nunca em texto pequeno).
  - Texto dourado sobre fundo claro: usar o ouro escuro `#8B6325` (legível).
- Texto: `#1C1813` no claro · `#F3EDE3` no escuro
- Fontes:
  - Títulos e marca: Geist em CAIXA ALTA, peso leve, espaçamento largo (`letter-spacing: 0.3em`), como
    "O U D  C L U B" no logo.
  - Ênfase: Fraunces itálica, em dourado (a palavra que importa: o nome do perfume, "marcante", "noite"…).
  - Legenda (definido em 17/12/2026): **branca**, Geist Semibold 68 px, com sombra escura suave (para ler sobre roupa
    clara); a palavra de ênfase em Fraunces itálica **dourado claro `#E2C27F`**, com a mesma sombra. Faixa y ≈ 1430–1590.
- Ornamento: a linha fina com a estrela de 4 pontas no meio (igual ao logo) como separador e na transição.
- Elementos proibidos: azul do kit (`#0071e3`), cores saturadas, neon, fontes divertidas, logos de outras
  marcas, emojis na tela.

## Abertura e encerramento (padrão fixo)
- **Gancho (0–1 s):** já com legenda e movimento. Em vídeos de produto, abre no frasco na vitrine escura.
- **Encerramento (padrão fixo, definido em 17/12/2026):** o vídeo `encerramento-padrao.mp4` (6 s, 1080×1920,
  fundo creme, logo OC + "Curte · Comenta e Compartilha" em dourado, com som próprio). Entra com corte seco logo
  depois da última palavra (≤ 0,3 s). Não criar outro encerramento nem pôr @/WhatsApp por cima. Como pegar e
  colar: `CLAUDE.md` desta pasta, item 3. Arte parada de referência: `assets/cta-curte-comenta-compartilha-original.jpg`.

## Séries sugeridas (formatos que se repetem)
| Série | Estrutura | Estilos |
|---|---|---|
| Perfume da semana | gancho no frasco → 3 notas → para quem/ocasião → CTA | 2 → 3 → 1 |
| Para qual ocasião? | "Vai num casamento?" → 1 perfume por ocasião | 1 + 2 |
| Chegou na loja | caixa abrindo, frasco girando, nome em dourado | 2 |
| Dúvida respondida | pessoa responde pergunta de cliente (balão de comentário) | 1 |

## Ritmo e som
- Duração alvo: 20–40 s (produto); até 60 s (explicação)
- Movimento mais lento que o padrão do kit: zooms suaves (1,00 → 1,06), cortes a cada 2–4 s.
- Efeitos sonoros: suaves e "caros": brilho/cintilar na entrada do dourado, "whoosh" leve nos cartões,
  "tick" nas etiquetas. Nada de estouro ou buzina.
  - **Volume baixo (pedido em 17/12/2026):** mix com `K = 1.4` no `finish.sh` (metade do padrão 2,8), ganho base
    0,16–0,22 por efeito. Os efeitos ficam por baixo da voz, quase só sentidos.
  - Nenhum efeito por cima do encerramento (ele já tem som).
- Som do encerramento: −8 dB em relação ao arquivo original (fica um pouco abaixo da voz).
- Sem música no arquivo: a música entra pelo app na hora de postar.
