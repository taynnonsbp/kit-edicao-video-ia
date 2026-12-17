# Chat do produto: Oud Club Perfumes

Este chat trata **somente** de vídeos da loja Oud Club Perfumes. Não pergunte qual é o produto.

1. Antes de qualquer roteiro ou edição, leia `produto.md` e `estilo.md` desta pasta.
2. Roteiros vão em `roteiros/AAAA-MM-DD-tema.md`; projetos de edição em `videos/AAAA-MM-DD-tema/`.
3. **Encerramento padrão (todo vídeo termina com ele):** `assets/encerramento/encerramento-padrao.mp4` (6 s, com som).
   O arquivo não fica no git (regra de mídia). Se não estiver na pasta, baixe do ramo de mídia:
   `git fetch origin entregas/oud-club-encerramento-padrao && git show FETCH_HEAD:encerramento-padrao.mp4 > assets/encerramento/encerramento-padrao.mp4`
   Na composição, termine o `data-duration` no fim da última palavra (+0,1–0,3 s), sem cena de encerramento própria.
   Depois do render, cole com corte seco (trocar `79.1` pelo fim do master):
   `ffmpeg -i master.mp4 -i <encerramento> -filter_complex "[0:v]trim=0:79.1,setpts=PTS-STARTPTS,fps=30,format=yuv420p[v0];[0:a]atrim=0:79.1,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a0];[1:v]fps=30,scale=1080:1920,format=yuv420p,setpts=PTS-STARTPTS[v1];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=-8dB,asetpts=PTS-STARTPTS[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 16 -c:a aac master2.mp4`
   e rode o `finish.sh` com `K = 1.4` (efeitos baixos) sobre o `master2.mp4`, sem cues no encerramento.
   O logo solto está em `assets/logo-oud-club.png` (fundo branco), para cartões ou capas.
4. As cores e fontes do `estilo.md` substituem o azul/Apple do `CLAUDE.md` da raiz. O resto das regras de ouro
   continua valendo. Ferramentas na raiz (`../../kit/`, `../../docs/`, `../../estilos/`): use caminhos absolutos.
5. Informação nova sobre a loja ou um perfume dita no chat: atualize `produto.md` (avise o que mudou).
