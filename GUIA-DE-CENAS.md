# Guia de cenas Manim — série Arquiteturas de Aprendizado

Checklist obrigatório para toda cena nova ou corrigida. Nasceu do feedback
do post 1 (título sobreposto, rótulos sob setas, FPS baixo).

## Qualidade

- [ ] `config.pixel_width = 1920`, `config.pixel_height = 1080`,
      `config.frame_rate = 60` no topo do arquivo (1080p60, padrão da
      série; o serviço manim também usa `-qh` por padrão e aceita
      `quality` low/medium/high).
- [ ] Duração: o vídeo completo de cada post tem cerca de 180s, então
      cada parte mira 25–35s, com respiro, passos intermediários e
      exemplos, sem encher linguiça.
- [ ] Sem timeout de render (decisão do Pepper): renders 1080p60 longos
      são esperados. Os guardrails restantes são limites de tamanho e
      fila/concorrência na tool MCP.
- [ ] Cena 3D pesada: reduzir `resolution` da superfície e o número de
      objetos antes de aceitar render lento demais.

## Título e layout

- [ ] Título de abertura entra, segura ~0,7s e sai com `FadeOut`
      COMPLETO antes de qualquer conteúdo principal entrar. Título
      persistente no topo só se houver faixa reservada e nada entrar nela.
- [ ] Em `ThreeDScene`, título/nota usam `add_fixed_in_frame_mobjects`
      e são removidos com `remove_fixed_in_frame_mobjects` após o FadeOut.
- [ ] Área segura: conteúdo principal dentro de x ∈ [-6.5, 6.5],
      y ∈ [-3.4, 3.4]; legendas/equações finais em faixa própria
      (`to_edge(DOWN, buff=0.35)` ou topo livre), nunca sobre o desenho.
- [ ] Equação que entra no fim substitui o texto anterior
      (`Transform`/`FadeOut` antes), não empilha por cima.

## Rótulos e setas

- [ ] Rótulo nunca sobre seta, linha ou ponto: direção explícita por
      elemento (`next_to(..., LEFT/RIGHT/UP/DOWN, buff>=0.15)`),
      apontando para fora da figura quando houver setas entre pontos.
- [ ] Setas entre pontos com `buff>=0.25` para nascer/morrer longe dos
      pontos e dos rótulos.
- [ ] Fonte mínima: título 44, texto/rótulo 30–34 (legível em 1080p).
- [ ] Contraste: texto claro sobre fundo escuro; cor do rótulo igual à
      do elemento só se continuar legível.

## Revisão antes de aprovar

- [ ] Extrair frames-chave do MP4 (início, meio, fim) com ffmpeg e
      conferir visualmente: título sumiu, nada sobreposto, rótulos
      legíveis, equação final inteira na tela.
- [ ] Conferir resolução/FPS com ffprobe (meta 1920x1080, 60fps).
- [ ] Código versionado em `scenes/<tema>/` antes de renderizar;
      render via MCP `render_manim_animation` com nome
      `<tema>/NN-<slug>`.

## Template

Comece de `scenes/_template.py`: ele já traz o `config` 720p30 e a
função `abertura()` com FadeIn/FadeOut. Como o render recebe só o
código da cena (sem imports locais), copie o cabeçalho para cada arquivo.

## Margem interna das caixas (feedback do Pepper, 2026-12-11)
- Texto NUNCA encosta nem vaza da caixa: margem interna mínima de 0.35
  de cada lado. Helper `caixa()`: largura = max(w, texto.width + 0.7),
  altura = max(h, texto.height + 0.36) — a caixa cresce com o texto.
- Em diagramas densos, cada etapa ganha uma anotação curta ao lado
  explicando o papel dela; caixa sozinha não explica.
- Vale para as 166 cenas já escritas: aplicar o helper corrigido em
  todas antes do render em massa.
- Explicações mais completas são bem-vindas (Pepper, 2026-12-11):
  anotar o papel de cada elemento, não só nomear; preferir cena um
  pouco mais longa e explicada a cena curta e críptica.
- Blocos de um mesmo diagrama têm TODOS o mesmo tamanho (largura do
  maior texto + margem), alinhados em coluna (Pepper, 2026-12-11).
- Anotação ao lado não pode sair da tela nem cruzar setas/rótulos:
  encurtar o texto, reduzir fonte e conferir em frame extraído.
- Revisão obrigatória por frames: extrair prints (ffmpeg) de vários
  instantes e OLHAR as imagens antes de aprovar qualquer render.
- Blocos de um mesmo diagrama: TODOS o mesmo tamanho (largura do maior
  texto + margem, mesma altura, coluna alinhada). Anotações ao lado:
  fonte 25, texto curto, nunca sair da tela nem cruzar setas/rótulos.
- Ao liberar renders: revisão obrigatória por frames extraídos com
  ffmpeg, olhando as imagens (não só ffprobe).

## Pipeline de criação de vídeo (definida pelo Pepper, 2026-12-11)
1. Texto completo do post em documento.
2. Roteiro em partes (cada parte exemplifica um conceito do texto).
3. Código das cenas versionado ANTES de renderizar.
4. Render das partes (1080p60, sem timeout, conjunto ~180s/post).
5. Revisão por frames: extrair prints com ffmpeg em vários instantes,
   OLHAR as imagens e corrigir sobreposições/vazamentos/margens.
6. Re-renderizar só o que foi corrigido e conferir os frames de novo.
7. Aprovação do Pepper nas partes.
8. Vídeo completo juntando as partes (+ narração pt-BR via OpenRouter).
9. Publicar no pepper.dev.br (com LaTeX/KaTeX funcionando).
- Notação matemática em Text(): nunca deixar "S_t"/"M_t" literal —
  usar subscrito unicode (Sₜ, Mₜ, xᵢ) ou MathTex de verdade.
- Notação matemática em Text: nunca literal "S_t"/"x_t" — subscrito
  unicode (Sₜ, xₜ, dₖ, Bₘ) ou MathTex. Sem subscrito unicode (w, y, T):
  reescrever ou MathTex. Nomes de código (ler_arquivo) são exceção.
- Texto da caixa sempre CENTRADO (t.move_to(r.get_center())) e
  caixas vizinhas com respiro mínimo de 0.25 entre bordas — nada de
  quadradinhos encostando/sobrepondo (Pepper, 2026-12-11).
- Helper caixa/chip: texto centrado com t.move_to(r.get_center()).
  Elementos vizinhos (tokens, chips, caixas): respiro mínimo 0.25
  entre bordas — nada encostando/sobrepondo.
- Efeitos de destaque (pulso/Indicate/scale) têm teto de tamanho e
  somem ao fim do beat: nada de círculo gigante cobrindo o diagrama
  nem texto (Pepper, 2026-12-11, cena do gradiente que explode).
- .scale() em loop/animate é acumulativo: usar tamanho absoluto com
  teto (set_width(min(...))) em efeitos de destaque/crescimento.
- Notação com ^ ou _ em Text() é proibida: expoente/subscrito via
  MathTex ou unicode. Transform entre textos diferentes vira
  FadeOut/FadeIn (morph de letras fica ilegível no meio).
- Sem rótulo duplicado do mesmo elemento; anotação perto do que
  ela explica (Pepper, 2026-12-11).
- Troca de texto: FadeTransform/FadeOut+FadeIn, nunca Transform entre
  textos (morph ilegível). Notação com ^/_ em Text: MathTex/unicode.
  Rótulo não duplica; anotação perto do elemento que explica.
- FadeTransform entre textos na mesma posição deixa os dois visíveis
  sobrepostos: usar FadeOut do antigo + FadeIn do novo, guardando a
  referência nova (Pepper, 2026-12-11, conta da recursão).
- CORREÇÃO: FadeTransform entre textos na mesma posição também deixa
  antigo+novo sobrepostos. Troca de texto = FadeOut do antigo +
  FadeIn do novo com referência nova (leg = legenda(...)).

## Validação automática (lint)
- `tools/lint_cenas.py` (raiz da série; no ops em `scenes/tools/`):
  análise estática dos .py, sem renderizar. Pega notação literal
  ^/_ em texto, FadeTransform/Transform de texto, .scale() acumulativo
  em loop, caixa/chip sem margem automática ou sem centrar texto,
  abertura sem FadeOut, config fora de 1080p60, fonte < 25, rótulo
  duplicado, buff de seta/next_to pequeno. Sai com código 1 se houver
  erro. Rodar antes de renderizar: `python3 tools/lint_cenas.py`.
- O lint NÃO substitui a revisão por frames: sobreposição geométrica
  (rótulo sobre seta, anotação fora da tela, blocos de tamanhos
  diferentes) continua sendo conferida olhando os prints.
- Seta entre caixas precisa de comprimento visível: buff pequeno
  (0.08) e respiro entre caixas; seta espremida vira só a ponta.
- Rótulo de marcador/medidor não pode cair sobre caixa vizinha nem
  equação final sobre rótulos do eixo (Pepper, 2026-12-11, GAN).
- Seta entre caixas próximas: buff pequeno (0.05-0.1) para a seta não
  sumir espremida; rótulo de marcador/equação nunca sobre caixa nem
  sobre rótulo do medidor/eixo — faixa própria.

## Narração (aprovada por Pepper em 2026-12-11)
- Voz masculina formal pt-BR do TTS do Muse: avocado_v2:vdc_3756_pt_br_b85d2e43
  (teste: narracao/teste-post1-masculina-formal.mp3). Texto da narração
  também formal. Gerar com /opt/hatch/bin/tts speak --language pt_BR.
- Vídeo completo de cada post inclui partes de conexão/ponte entre
  posts (série encadeada): transição do anterior para o próximo
  (Pepper, 2026-12-11).

## Vídeo completo e pontes entre posts (Pepper, 2026-12-11 18:06)
- Cada post tem renderização completa: vídeo único juntando todas as
  partes, COM cena de conexão/ponte ligando o post anterior a este
  (a série é encadeada): `scenes/<slug>/00-ponte.py`, ~10-15s, recapitula
  onde paramos e anuncia a pergunta deste post. Post 2 conecta a partir
  dos Fundamentos (post 1); post 27 fecha a série.
- Ponte entra no início do vídeo completo e é referenciada no rascunho
  (seção de abertura, antes da primeira parte).
- Rótulo nunca sobre ponto/curva; ponto marcador não duplica; curva
  nasce no ponto que representa (ex.: garra), não antes dele.
- Validação geométrica: `tools/validar_geometria.py` (repo local
  `~/workspace/manim-tools-guardrails/`, futuro repo próprio) executa
  a cena com stub do manim e checa bounding boxes por beat:
  texto×texto, texto×caixa, rótulo sobre ponto, fora da tela,
  respiro entre caixas, seta curta, seta cruzando rótulo. Rodar
  junto do lint antes de renderizar. Achado não é veredito (Pepper):
  sobreposição intencional/transitória e aproximação de fonte geram
  falso positivo — analisar caso a caso e confirmar no frame.

## Helpers nativos Manim CE (cenas novas/pontes)
- SurroundingRectangle p/ caixa ao redor de texto/grupo (margem via buff);
  arrange(buff>=0.25); match_width p/ blocos uniformes;
  scale_to_fit_width p/ teto de largura; always_redraw p/ rótulo que
  acompanha elemento móvel; TransformMatchingTex p/ equação→equação.
- Validador geométrico: tools/relatorio-geometria.md — achado não é
  veredito, conferir no frame. Carimbo avaliacao/02 e convergência
  kans/06 são falsos positivos intencionais.

## Vinheta e reels (Pepper, 2026-12-11)
- ASSINATURA É SEMPRE **pepper.dev.br** (com .br — correção do
  Pepper, 2026-12-11): vinheta, base do reel e qualquer layout.
  Nunca só "pepper.dev".
- TETO DE DURAÇÃO DO REEL: **≤2:59 (179s)**. A tradução de voz da
  Meta AI no Instagram exige reel de no máximo 3:00 (barrou o v3 de
  184,8s); alvo de produção é fechar em 178–179s, cortando respiros/
  silêncios entre partes antes de acelerar a narração.
- Vinheta ~2,6s: rede de nós convergindo + "pepper.dev.br / arquiteturas
  de aprendizado", fundo escuro. Cenas: `scenes/_vinheta_reels.py`
  (1080x1920) e `scenes/_vinheta_site.py` (1920x1080); MP4 locais de
  teste via `tools/gerar_vinheta.py` (espelho PIL, sem ocupar a fila;
  render canônico é o Manim via MCP). Exceção consciente ao lint:
  vinheta não usa abertura() e a versão reels não é 1920x1080.
- REEL = VÍDEO ENCADEADO DO POST INTEIRO (confirmado pelo Pepper):
  vinheta + ponte + todas as partes + conexão, ~180s em 9:16
  (1080x1920), fundo desfocado da própria cena com o 16:9 centrado,
  narração masculina formal e legendas queimadas acompanhando o
  áudio. Não é trecho curto de 35s.
- Legendas: `tools/legendas_reels.py` gera ASS karaokê por palavra
  (palavra falada em amarelo, próximas em branco), Noto Sans Bold 54,
  máx. 2 linhas, base a 430px do rodapé (acima da UI do Instagram),
  margens laterais de 90px. Tempos proporcionais aos caracteres até
  existir alinhamento forçado. Queimar com ffmpeg `ass=`.
- Narração só depois dos rascunhos; teste em
  `reels-teste/post1-reel-vinheta-legenda-teste.mp4` (parcial, 34,4s).

## Componente de terminal (recriado 2026-12-11)
- Código em `scenes/_terminal.py` (o original se perdeu com a VPS).
  Como o render recebe só o sceneCode, copie `terminal()` +
  `_janela_terminal()` + constantes para o arquivo da cena.
- Uso: `terminal(self, "nmap -sV pepper.dev.br", ["linha 1", ...])`
  — janela escura com barra de título e três pontinhos, prompt
  `pepper@sprawl:~$`, digitação animada, saída linha a linha e
  cursor piscando no prompt seguinte.
- Parâmetros: `prompt`, `titulo`, `largura` (11.6), `altura` (5.7),
  `centro`, `espera_final`. Fonte DejaVu Sans Mono 28, margem
  interna 0.45; linha longa demais é reduzida para caber
  (scale_to_fit_width) — nada vaza da janela. Máx. ~7 linhas de
  saída na altura padrão.
- Demo: classe `TerminalDemo` no mesmo arquivo, render
  `renders/terminal-demo.mp4` (16,5s, 1080p60).

### Layout do reel v2 (feedback do Pepper, 2026-12-11)
- Usar a tela 9:16 inteira, não só blur vazio: TOPO com frente/série
  + nº do post e título do post; CENTRO vídeo 16:9 emoldurado;
  BASE com legendas karaokê (zona segura, acima da UI), indicador
  "Parte N de 6 — nome", barra de progresso segmentada por parte e
  assinatura pepper.dev.br. Fundo escuro coerente (gradiente + rede).
- ABERTURA após a vinheta (~10s): cartão com título + lista das
  partes, narração formal apresentando o tema, antes da parte 1.
- Pronúncia no TTS: siglas faladas por grafia fonética no texto de
  narração (XOR -> "xis-or"), mantendo a sigla na legenda queimada.
- Referência: `tools/montar_reel_v2.py`,
  `reels-teste/post1-reel-completo-v2.mp4`.
- v3 (feedback do Pepper): vídeo central um pouco maior
  (1152×648, crop lateral mínimo de 36px/lado, y 462–1110),
  expandindo para baixo sem encostar nas legendas.
  Referência: `tools/montar_reel_v3.py`,
  `reels-teste/post1-reel-completo-v3.mp4`.
- v4: v3 encurtado para 178,4s (≤2:59, teto da tradução) cortando
  3,2s de cada respiro de silêncio no fim das partes 2 e 5, sem
  acelerar a narração; assinatura corrigida para pepper.dev.br na
  vinheta e na base. Referência: `tools/montar_reel_v4.py`,
  `reels-teste/post1-reel-completo-v4.mp4`.

### Gancho primeiro (feedback de métricas do reel 1, 2026-12-11)
- Métricas do reel 1 (~1h no ar): 104 views, tempo médio 2s, 90,7%
  de taxa de pulados — vinheta (2,6s) + cartão de abertura (~10s)
  antes de qualquer conteúdo matava a retenção. Em compensação,
  77,9% das views vieram das traduções (76% inglês): manter o teto
  de 2:59 e o Pepper postando pelo app com a tradução ligada.
- NOVO PADRÃO DE ABERTURA: **gancho primeiro** — cena mais forte do
  post + pergunta-gancho falada e escrita grande (amarelo, topo) nos
  primeiros ~3,5s; vinheta curta (~1s) e título DEPOIS do gancho;
  sem cartão de abertura longo. Depois: ponte + partes no layout
  tela toda de sempre (topo série+título, vídeo centro, legenda
  karaokê, parte N de M + progresso, pepper.dev.br).
- Referência: `tools/montar_reels_post2_post3.py`,
  `reels-teste/post2-reel.mp4` (144,1s) e `post3-reel.mp4` (145,2s).

## Helpers P0 do template (inspirados no 3Blue1Brown, 2026-12-11)

Análise completa em `ANALISE-3B1B.md` (padrões aprendidos, código
nosso). Implementados em `scenes/_template.py` — copiar junto com o
cabeçalho para cada cena. Demo: `scenes/_demo_helpers.py`
(`renders/helpers/demo-p0.mp4`); cena refeita p/ comparação:
`scenes/fundamentos/05-backpropagation-helpers.py`.

- `valor_cor(v, vmax=1.0)` — número → cor: azul positivo, vermelho
  negativo, quase branco perto de zero. Assinatura visual p/ pesos,
  ativações, células de matriz.
- `seta_entre(a, b, rotulo=None)` — seta da borda de `a` à borda de
  `b` (respiro 0,08 nas pontas) com rótulo fora da linha. O lint
  acusa SET001 (aviso) no `buff=0` interno: intencional, as pontas
  já nascem deslocadas das bordas.
- `coluna(itens, buff=0.25)` / `fileira(itens, buff=0.25)` — blocos
  uniformes com respiro num passo; numa `caixa()`/`chip()` só o fundo
  estica, o texto não distorce nem sai do centro.
- `destaque(obj)` — moldura amarela que entra, pulsa uma vez e sai
  (teto do guardrail). Amarelo é só o foco do beat: nunca dois
  destaques ao mesmo tempo.
- `cascata(grupo, anim=FadeIn, lag=None, run_time=1.2)` — entrada em
  cascata com lag proporcional ao tamanho do grupo; aceita animação
  customizada: `cascata(dots, anim=lambda d: d.animate.move_to(...))`.
- `trocar_texto(scene, antigo, "novo")` — FadeOut+FadeIn na mesma
  posição devolvendo a referência nova (`leg = trocar_texto(...)`).
  Substitui o `Transform` entre textos, proibido pelos guardrails.
- Regra herdada do 3b1b: objeto que se repete em 3+ cenas vira classe
  com método de animação próprio (P1: `RedeNeural`, `MatrizValores`,
  `Medidor`, `fluxo`, `equacao` — ainda não implementados).

## Referência de pontos: âncoras nomeadas (feedback do Pepper, 2026-12-14)

Conflitos de posicionamento (elemento solto, chip sobre rótulo, círculo
fora do lugar) nasceram de coordenadas chutadas cena a cena. Regra:
**posicionar por âncora nomeada e relação entre elementos, nunca por
coordenada solta.**

A cena é 1920×1080 (Manim x −7,11..7,11, y −4..4) e no reel ela é
escalada para 1152×648 com crop lateral de 36px/lado: a faixa visível
é x ≈ −6,67..6,67. Título do reel fica acima da cena e legenda/barra
abaixo, então o diagrama vive dentro da área segura abaixo.

Âncoras padrão (declarar no topo da cena, após os helpers):

```python
AREA_X = 6.2          # |x| máximo de qualquer bounding box
AREA_TOPO = 3.35      # y máximo do diagrama
AREA_BASE = -3.35     # y mínimo do diagrama
CENTRO = ORIGIN
ESQ = LEFT * 4.6      # coluna esquerda
MEIO_ESQ = LEFT * 2.3
MEIO_DIR = RIGHT * 2.3
DIR = RIGHT * 4.6     # coluna direita
LINHA_TITULO = 3.0    # y dos rótulos de coluna
LINHA_BASE = -2.6     # y da fileira de resultados/guardados
```

- Elemento novo entra por referência: `move_to(ESQ + UP*1.2)`,
  `next_to(outro, DOWN, buff=0.3)`, `align_to(outro, LEFT)`,
  `arrange(...)` — o número solto só aparece derivado de âncora.
- Círculos e grades derivam de centro nomeado + raio:
  `centro + raio * np.array([cos(a), sin(a), 0])` com ângulos
  calculados uniformemente; nunca posicionar item de círculo à mão.
  Rótulo de item de círculo fica fora do raio, sem sobrepor vizinho.
- Token que viaja (valor indo para a operação) pousa em ponto
  derivado da caixa de destino sem cobrir o texto dela: pouso ao lado
  ou sobre a seta, nunca sobre o rótulo.
- Antes de renderizar, validar por número: bounding boxes dentro de
  |x| ≤ AREA_X e y em [AREA_BASE, AREA_TOPO], sem sobreposição entre
  elementos simultâneos, respiro ≥ 0,25 entre vizinhos, alinhamentos
  conferidos. Depois, frames a cada 1s olhados de verdade, com zoom
  em bordas e diagramas densos.
- Diagrama ocupa a área útil entre as âncoras (padrão ENIAC aprovado):
  pequeno e jogado num canto com buraco preto é defeito, não estilo.
