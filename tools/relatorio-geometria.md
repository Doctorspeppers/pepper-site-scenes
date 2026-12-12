# Análise dos achados (2026-12-11) — achado não é veredito

Varredura nas 198 cenas atuais (172 partes + 26 pontes; o template
entra na conta do CLI, 199 arquivos): **21 erros, 43 avisos, 1 não
avaliável**, em 45 arquivos. Antes dos ajustes anti-falso-positivo
eram 108 erros — a maior fonte era o stub não esconder filhos de um
VGroup criado só para o FadeOut, depois moldura contendo chip,
cópias de borrão e token atravessando bloco.

Classificação dos 21 erros restantes, conferindo o código caso a caso:

- **Falso positivo intencional (6)**: carimbo "número com data!"
  sobre o painel em avaliacao/02 (GEO001+003+008, é um carimbo com
  fundo opaco por cima mesmo) e os 3 MathTex convergindo para a
  fórmula em kans/06 (sobreposição transitória da animação).
- **Transitório de 1 beat (3)**: MathTex da faixa inferior × legenda
  que entra antes de a equação sair (gnns/02, gnns/06, neural-odes/04)
  — encostam por ~0,5s na troca; conferir no frame se incomoda.
- **Suspeitos reais, conferir no frame (12)**: "oculta" × legenda em
  fundamentos/05; rótulo sobre ponto em gnns/02 ("v"),
  multiagentes/05, neural-odes/05 e /07; caixas se sobrepondo por
  0,09–0,11 em do-modelo-ao-agente/03 e tool-use/03; "verbo"
  cruzando caixa em transformer/04; setas de 0,07–0,16 (só a ponta)
  em jepa/05, kans/02, multiagentes/02 e transformer/06.
- **Não avaliável (1)**: tool-use/04 quebra no stub com
  UnboundLocalError `i` — e é bug real do código da cena
  (`-1.55-i*0.0` usando variável de comprehension), quebraria o
  render também. Corrigir na cena.

Avisos: 19 de respiro entre caixas < 0,25, 14 de ponto dentro de
rótulo (inclui token atravessando bloco), 7 de seta curta.

---
# Relatório de validação geométrica

Cenas avaliadas: 199 · erros: 21 · avisos: 43 · não avaliáveis: 1

> Achado não é veredito: confirme no frame renderizado (sobreposição intencional e aproximação de fonte geram falso positivo).

## Por tipo

- GEO001: 8
- GEO002: 1
- GEO003: 2
- GEO005: 18
- GEO007: 1
- GEO008: 3
- GEO009: 19
- GEO010: 4
- GEO011: 7
- GEO012: 1
- GEO099: 1

## scenes/atencao-aprendendo-onde-olhar/01-traduzir-de-memoria.py

- **GEO009** (aviso) beat 3 ~4.1s · caixa × caixa · respiro vertical de 0.21 (< 0,25) · x131
- **GEO011** (aviso) beat 5 ~7.0s · seta · seta com 0.25 de comprimento · x23

## scenes/avaliacao-e-seguranca-de-agentes/02-tres-benchmarks-tres-oraculos.py

- **GEO001** (erro) beat 14 ~18.5s · conferida × número com data! · sobreposição de 1.32x0.29 unidades · x4
- **GEO003** (erro) beat 14 ~18.5s · número com data! × caixa · texto cruza a borda da caixa (3.20x0.46 de interseção) · x4
- **GEO008** (erro) beat 14 ~18.5s · caixa × caixa · caixas sobrepostas 3.95x1.00 · x8
- **GEO009** (aviso) beat 5 ~5.3s · caixa × caixa · respiro vertical de 0.20 (< 0,25) · x90

## scenes/cnns-janelas-deslizantes/01-o-custo-da-mlp.py

- **GEO011** (aviso) beat 4 ~6.3s · seta · seta com 0.30 de comprimento · x12

## scenes/diffusion-e-flow-matching/03-o-campo-de-score.py

- **GEO011** (aviso) beat 4 ~8.5s · seta · seta com 0.31 de comprimento · x10
- **GEO012** (aviso) beat 8 ~21.5s · prever ruído ≈ conhecer o score × seta · seta atravessa o rótulo · x9

## scenes/diffusion-e-flow-matching/06-flow-matching.py

- **GEO005** (aviso) beat 4 ~5.7s · p₀: ruído × ponto · ponto/marcador dentro da caixa do rótulo · x4
- **GEO005** (aviso) beat 6 ~14.7s · p₁: dados × ponto · ponto/marcador dentro da caixa do rótulo · x2

## scenes/do-modelo-ao-agente/01-a-funcao-que-nao-toca-o-mundo.py

- **GEO009** (aviso) beat 4 ~7.5s · caixa × caixa · respiro vertical de 0.08 (< 0,25) · x22

## scenes/do-modelo-ao-agente/03-o-contexto-como-estado.py

- **GEO008** (erro) beat 6 ~9.7s · caixa × caixa · caixas sobrepostas 3.60x0.09 · x44

## scenes/fine-tuning-rlhf-moe/02-sft.py

- **GEO009** (aviso) beat 6 ~11.0s · caixa × caixa · respiro horizontal de 0.23 (< 0,25) · x147

## scenes/fronteiras-spiking-bayesianas/01-o-mapa-das-trilhas-laterais.py

- **GEO009** (aviso) beat 10 ~17.2s · caixa × caixa · respiro horizontal de 0.15 (< 0,25) · x7

## scenes/fundamentos/05-backpropagation.py

- **GEO001** (erro) beat 12 ~27.3s · oculta × forward calcula, backward culpa, update corrige · sobreposição de 0.96x0.26 unidades · x3

## scenes/fundamentos/06-embeddings.py

- **GEO002** (aviso) beat 4 ~6.9s · mulher × gato · encostando: 0.75x0.18 unidades · x2

## scenes/gnns-aprendendo-sobre-grafos/02-passagem-de-mensagens.py

- **GEO005** (erro) beat 6 ~9.4s · v × ponto · ponto/marcador dentro da caixa do rótulo · x5
- **GEO001** (erro) beat 12 ~23.4s · MathTex:h_v' = U\Big(h_v,\ \mathrm{AGG}\big(\{h_ × cada camada enxerga um salto mais longe · sobreposição de 5.62x0.43 unidades

## scenes/gnns-aprendendo-sobre-grafos/06-over-smoothing.py

- **GEO001** (erro) beat 16 ~27.2s · MathTex:h \leftarrow h + \mathrm{GNN}(h) × conexões residuais guardam quem cada nó era · sobreposição de 2.40x0.43 unidades

## scenes/jepa-e-v-jepa-2/04-o-colapso.py

- **GEO005** (aviso) beat 8 ~19.5s · alvo: média móvel / dos pesos × ponto · ponto/marcador dentro da caixa do rótulo · x54

## scenes/jepa-e-v-jepa-2/05-i-jepa.py

- **GEO010** (erro) beat 4 ~6.5s · seta · seta com 0.16 de comprimento · x13
- **GEO009** (aviso) beat 5 ~9.2s · caixa × caixa · respiro vertical de 0.21 (< 0,25) · x22

## scenes/kans-aprendendo-a-ativacao/02-o-teorema-de-1957.py

- **GEO010** (erro) beat 7 ~14.3s · seta · seta com 0.07 de comprimento · x9

## scenes/kans-aprendendo-a-ativacao/06-ler-a-rede.py

- **GEO001** (erro) beat 9 ~19.5s · MathTex:x^2 × MathTex:\sin(x) · sobreposição de 0.40x0.56 unidades
- **GEO001** (erro) beat 9 ~19.5s · MathTex:x^2 × MathTex:e^{-x} · sobreposição de 0.40x0.56 unidades
- **GEO001** (erro) beat 9 ~19.5s · MathTex:\sin(x) × MathTex:e^{-x} · sobreposição de 0.60x0.56 unidades

## scenes/mcp-e-ambientes/05-camadas-de-permissao.py

- **GEO005** (aviso) beat 7 ~8.3s · agente × ponto · ponto/marcador dentro da caixa do rótulo · x2

## scenes/mcp-e-ambientes/06-o-disco-do-agente.py

- **GEO009** (aviso) beat 5 ~6.0s · caixa × caixa · respiro vertical de 0.18 (< 0,25) · x28

## scenes/memoria-de-agente/02-a-janela-como-memoria-de-trabalho.py

- **GEO009** (aviso) beat 5 ~7.7s · caixa × caixa · respiro vertical de 0.24 (< 0,25) · x105

## scenes/memoria-de-agente/06-esquecer-de-proposito.py

- **GEO009** (aviso) beat 3 ~3.9s · caixa × caixa · respiro vertical de 0.20 (< 0,25) · x24

## scenes/multiagentes-sociedades-de-modelos/02-papeis-como-contextos.py

- **GEO010** (erro) beat 8 ~11.3s · seta · seta com 0.13 de comprimento · x12
- **GEO009** (aviso) beat 5 ~5.8s · caixa × caixa · respiro vertical de 0.18 (< 0,25) · x96

## scenes/multiagentes-sociedades-de-modelos/05-debate-e-persuasao.py

- **GEO005** (erro) beat 7 ~9.8s · centro do grupo × ponto · ponto/marcador dentro da caixa do rótulo · x3

## scenes/multimodalidade-e-clip/07-plugar-a-visao-num-llm.py

- **GEO009** (aviso) beat 6 ~9.1s · caixa × caixa · respiro vertical de 0.22 (< 0,25) · x30

## scenes/neural-odes-e-liquid-networks/04-o-metodo-adjunto.py

- **GEO001** (erro) beat 11 ~25.5s · MathTex:\frac{\partial \mathcal{L}}{\partial \th × gradiente sem guardar a trajetória inteira · sobreposição de 5.02x0.43 unidades

## scenes/neural-odes-e-liquid-networks/05-tempo-irregular.py

- **GEO005** (erro) beat 7 ~12.5s · t=0,4 × ponto · ponto/marcador dentro da caixa do rótulo · x9

## scenes/neural-odes-e-liquid-networks/07-trajetorias-nao-se-cruzam.py

- **GEO005** (erro) beat 10 ~19.5s · dimensão extra z × ponto · ponto/marcador dentro da caixa do rótulo · x6

## scenes/rag-memoria-externa/02-colar-tudo-nao-resolve.py

- **GEO005** (aviso) beat 5 ~11.0s · trecho relevante × ponto · ponto/marcador dentro da caixa do rótulo · x54

## scenes/rag-memoria-externa/06-recuperar-reranquear-montar.py

- **GEO009** (aviso) beat 6 ~12.4s · caixa × caixa · respiro vertical de 0.24 (< 0,25) · x24

## scenes/reflexao-e-autocritica/01-a-reta-e-a-estrada.py

- **GEO005** (aviso) beat 10 ~13.1s · erro final × ponto · ponto/marcador dentro da caixa do rótulo · x3

## scenes/reflexao-e-autocritica/02-o-laco-react.py

- **GEO009** (aviso) beat 12 ~15.1s · caixa × caixa · respiro vertical de 0.20 (< 0,25) · x45

## scenes/reflexao-e-autocritica/04-o-bilhete-para-si-mesmo.py

- **GEO011** (aviso) beat 10 ~14.7s · seta · seta com 0.20 de comprimento · x5

## scenes/rnns-lstms-memoria-que-desvanece/05-guardar-o-sujeito.py

- **GEO009** (aviso) beat 3 ~4.3s · caixa × caixa · respiro vertical de 0.18 (< 0,25) · x144

## scenes/tool-use-e-function-calling/01-o-modelo-propoe-o-runtime-dispoe.py

- **GEO011** (aviso) beat 6 ~14.5s · seta · seta com 0.22 de comprimento · x5

## scenes/tool-use-e-function-calling/02-o-fracasso-do-texto-livre.py

- **GEO009** (aviso) beat 14 ~26.7s · caixa × caixa · respiro vertical de 0.23 (< 0,25) · x3

## scenes/tool-use-e-function-calling/03-anatomia-de-um-schema.py

- **GEO008** (erro) beat 5 ~8.6s · caixa × caixa · caixas sobrepostas 5.40x0.11 · x27

## scenes/tool-use-e-function-calling/04-o-ciclo-completo-de-uma-chamada.py

- **GEO099** (info) beat 0 ~0.0s · — · não avaliável pelo stub: UnboundLocalError: cannot access local variable 'i' where it is not associated with a value

## scenes/tool-use-e-function-calling/05-erros-como-observacoes.py

- **GEO009** (aviso) beat 6 ~13.8s · caixa × caixa · respiro vertical de 0.20 (< 0,25) · x5

## scenes/tool-use-e-function-calling/06-paralelismo-e-seus-riscos.py

- **GEO009** (aviso) beat 4 ~7.0s · caixa × caixa · respiro vertical de 0.19 (< 0,25) · x16

## scenes/tool-use-e-function-calling/07-toolformer-aprender-a-usar.py

- **GEO009** (aviso) beat 6 ~11.7s · caixa × caixa · respiro vertical de 0.25 (< 0,25) · x4

## scenes/transformer-atencao-e-tudo/04-multi-cabeca.py

- **GEO003** (erro) beat 6 ~14.2s · verbo × caixa · texto cruza a borda da caixa (0.55x0.08 de interseção) · x6
- **GEO011** (aviso) beat 6 ~14.2s · seta · seta com 0.25 de comprimento · x6

## scenes/transformer-atencao-e-tudo/06-o-bloco-completo.py

- **GEO010** (erro) beat 9 ~11.7s · seta · seta com 0.10 de comprimento · x90
- **GEO009** (aviso) beat 4 ~4.3s · caixa × caixa · respiro vertical de 0.22 (< 0,25) · x120
- **GEO005** (aviso) beat 11 ~16.1s · entrada × ponto · ponto/marcador dentro da caixa do rótulo
- **GEO005** (aviso) beat 12 ~16.9s · atenção multi-cabeça × ponto · ponto/marcador dentro da caixa do rótulo
- **GEO005** (aviso) beat 13 ~17.7s · + resíduo · LayerNorm × ponto · ponto/marcador dentro da caixa do rótulo · x2
- **GEO005** (aviso) beat 14 ~18.5s · MLP × ponto · ponto/marcador dentro da caixa do rótulo
- **GEO005** (aviso) beat 16 ~20.1s · saída × ponto · ponto/marcador dentro da caixa do rótulo · x2

## scenes/vaes-e-gans/01-a-variedade-dos-dados.py

- **GEO007** (aviso) beat 3 ~3.9s · espaço de pixels: 4096 dimensões · texto a menos de 0,10 da borda da tela · x13
- **GEO005** (aviso) beat 6 ~11.9s · superfície dos dados reais × ponto · ponto/marcador dentro da caixa do rótulo · x9
- **GEO005** (aviso) beat 8 ~17.1s · espaço latente z × ponto · ponto/marcador dentro da caixa do rótulo · x24

## scenes/vaes-e-gans/02-autoencoder-comum-vs-vae.py

- **GEO005** (aviso) beat 5 ~8.9s · amostrar aqui: / lixo × ponto · ponto/marcador dentro da caixa do rótulo · x9

## scenes/world-models-e-dreamer/02-v-m-e-c.py

- **GEO011** (aviso) beat 4 ~6.0s · seta · seta com 0.28 de comprimento · x24

## Sem achados (154)

- scenes/_template.py
- scenes/atencao-aprendendo-onde-olhar/00-ponte.py
- scenes/atencao-aprendendo-onde-olhar/02-olhar-de-volta.py
- scenes/atencao-aprendendo-onde-olhar/03-a-matriz-de-alinhamento.py
- scenes/atencao-aprendendo-onde-olhar/04-busca-suave.py
- scenes/avaliacao-e-seguranca-de-agentes/00-ponte.py
- scenes/avaliacao-e-seguranca-de-agentes/01-resposta-versus-trajetoria.py
- scenes/avaliacao-e-seguranca-de-agentes/03-uma-execucao-e-uma-amostra.py
- scenes/avaliacao-e-seguranca-de-agentes/04-cercas-em-camadas.py
- scenes/avaliacao-e-seguranca-de-agentes/05-o-dado-que-vira-ordem.py
- scenes/avaliacao-e-seguranca-de-agentes/06-o-dial-da-autonomia.py
- scenes/cnns-janelas-deslizantes/00-ponte.py
- scenes/cnns-janelas-deslizantes/02-a-janela-deslizante.py
- scenes/cnns-janelas-deslizantes/03-detectores-de-borda.py
- scenes/cnns-janelas-deslizantes/04-pooling-e-translacao.py
- scenes/cnns-janelas-deslizantes/05-hierarquia-de-caracteristicas.py
- scenes/diffusion-e-flow-matching/00-ponte.py
- scenes/diffusion-e-flow-matching/01-destruir-e-facil.py
- scenes/diffusion-e-flow-matching/02-prever-o-ruido.py
- scenes/diffusion-e-flow-matching/04-amostragem-passo-a-passo.py
- scenes/diffusion-e-flow-matching/05-classifier-free-guidance.py
- scenes/do-modelo-ao-agente/00-ponte.py
- scenes/do-modelo-ao-agente/02-fechando-o-loop.py
- scenes/do-modelo-ao-agente/04-chatbot-versus-agente.py
- scenes/do-modelo-ao-agente/05-o-exemplo-do-relatorio.py
- scenes/do-modelo-ao-agente/06-quando-parar.py
- scenes/fine-tuning-rlhf-moe/00-ponte.py
- scenes/fine-tuning-rlhf-moe/01-modelo-base-vs-assistente.py
- scenes/fine-tuning-rlhf-moe/03-modelo-de-recompensa.py
- scenes/fine-tuning-rlhf-moe/04-ppo-com-freio-kl.py
- scenes/fine-tuning-rlhf-moe/05-dpo.py
- scenes/fine-tuning-rlhf-moe/06-lora.py
- scenes/fine-tuning-rlhf-moe/07-moe-e-roteador.py
- scenes/fronteiras-spiking-bayesianas/00-ponte.py
- scenes/fronteiras-spiking-bayesianas/02-neuronio-lif-disparando.py
- scenes/fronteiras-spiking-bayesianas/03-computacao-por-eventos.py
- scenes/fronteiras-spiking-bayesianas/04-incerteza-bayesiana.py
- scenes/fronteiras-spiking-bayesianas/05-capsulas-e-routing-by-agreement.py
- scenes/fronteiras-spiking-bayesianas/06-ntm-processador-e-memoria.py
- scenes/fronteiras-spiking-bayesianas/07-fechamento-da-parte-1.py
- scenes/fundamentos/01-a-reta-que-decide.py
- scenes/fundamentos/02-o-problema-xor.py
- scenes/fundamentos/03-ativacoes.py
- scenes/fundamentos/04-a-paisagem-do-custo.py
- scenes/gnns-aprendendo-sobre-grafos/00-ponte.py
- scenes/gnns-aprendendo-sobre-grafos/01-dados-sem-grade.py
- scenes/gnns-aprendendo-sobre-grafos/03-exemplo-numerico.py
- scenes/gnns-aprendendo-sobre-grafos/04-gcn.py
- scenes/gnns-aprendendo-sobre-grafos/05-gat-e-a-unificacao.py
- scenes/gnns-aprendendo-sobre-grafos/07-aplicacoes.py
- scenes/jepa-e-v-jepa-2/00-ponte.py
- scenes/jepa-e-v-jepa-2/01-prever-folhas-e-inutil.py
- scenes/jepa-e-v-jepa-2/02-tres-respostas-a-incerteza.py
- scenes/jepa-e-v-jepa-2/03-a-arquitetura-jepa.py
- scenes/jepa-e-v-jepa-2/06-v-jepa-2-planejando.py
- scenes/jepa-e-v-jepa-2/07-demonstrado-vs-prometido.py
- scenes/kans-aprendendo-a-ativacao/00-ponte.py
- scenes/kans-aprendendo-a-ativacao/01-botao-de-volume-vs-curva.py
- scenes/kans-aprendendo-a-ativacao/03-esculpir-uma-spline.py
- scenes/kans-aprendendo-a-ativacao/04-refinar-a-grade.py
- scenes/kans-aprendendo-a-ativacao/05-a-conta-dos-parametros.py
- scenes/kans-aprendendo-a-ativacao/07-onde-o-vies-nao-casa.py
- scenes/mcp-e-ambientes/00-ponte.py
- scenes/mcp-e-ambientes/01-o-cerebro-no-pote.py
- scenes/mcp-e-ambientes/02-m-vezes-n-virando-m-mais-n.py
- scenes/mcp-e-ambientes/03-cliente-servidor-tres-capacidades.py
- scenes/mcp-e-ambientes/04-a-descricao-e-a-interface.py
- scenes/memoria-de-agente/00-ponte.py
- scenes/memoria-de-agente/01-acordar-do-zero.py
- scenes/memoria-de-agente/03-tres-sabores-de-longo-prazo.py
- scenes/memoria-de-agente/04-consolidacao.py
- scenes/memoria-de-agente/05-o-fato-que-envelheceu.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/00-ponte.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/01-o-buraco-entre-pesos-e-contexto.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/02-hopfield-lembrar-a-partir-de-metade.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/03-atencao-e-hopfield.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/04-ttt-o-estado-oculto-vira-pesos.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/05-titans-escrever-por-surpresa.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/06-exemplo-numerico-da-memoria-escalar.py
- scenes/memoria-e-aprendizado-em-tempo-de-teste/07-demonstrado-vs-promessa.py
- scenes/multiagentes-sociedades-de-modelos/00-ponte.py
- scenes/multiagentes-sociedades-de-modelos/01-o-espelho-com-varias-molduras.py
- scenes/multiagentes-sociedades-de-modelos/03-topologias.py
- scenes/multiagentes-sociedades-de-modelos/04-o-juri-de-condorcet.py
- scenes/multiagentes-sociedades-de-modelos/06-o-enxame-e-o-feromonio.py
- scenes/multimodalidade-e-clip/00-ponte.py
- scenes/multimodalidade-e-clip/01-dois-mapas-um-palco.py
- scenes/multimodalidade-e-clip/02-a-imagem-como-frase-vit.py
- scenes/multimodalidade-e-clip/03-a-matriz-de-similaridades.py
- scenes/multimodalidade-e-clip/04-infonce-e-a-temperatura.py
- scenes/multimodalidade-e-clip/05-zero-shot-vizinho-mais-proximo.py
- scenes/multimodalidade-e-clip/06-onde-o-clip-tropeca.py
- scenes/neural-odes-e-liquid-networks/00-ponte.py
- scenes/neural-odes-e-liquid-networks/01-empurroes-vs-fluxo.py
- scenes/neural-odes-e-liquid-networks/02-resnet-e-euler.py
- scenes/neural-odes-e-liquid-networks/03-o-solver-escolhe-os-passos.py
- scenes/neural-odes-e-liquid-networks/06-liquid-constante-de-tempo.py
- scenes/planejamento-e-recursividade/00-ponte.py
- scenes/planejamento-e-recursividade/01-a-tarefa-que-nao-cabe.py
- scenes/planejamento-e-recursividade/02-plano-explicito-versus-reflexos.py
- scenes/planejamento-e-recursividade/03-o-briefing-como-contrato.py
- scenes/planejamento-e-recursividade/04-resumos-de-resumos.py
- scenes/planejamento-e-recursividade/05-tree-of-thoughts.py
- scenes/planejamento-e-recursividade/06-graph-of-thoughts.py
- scenes/planejamento-e-recursividade/07-a-conta-da-recursao.py
- scenes/pre-treino-e-escala/00-ponte.py
- scenes/pre-treino-e-escala/01-adivinhar-o-proximo-token.py
- scenes/pre-treino-e-escala/02-supervisao-de-graca.py
- scenes/pre-treino-e-escala/03-bert-vs-gpt.py
- scenes/pre-treino-e-escala/04-aprendizado-em-contexto.py
- scenes/pre-treino-e-escala/05-leis-de-escala.py
- scenes/pre-treino-e-escala/06-emergencia.py
- scenes/rag-memoria-externa/00-ponte.py
- scenes/rag-memoria-externa/01-o-modelo-que-inventa-com-confianca.py
- scenes/rag-memoria-externa/03-chunking-fatiar-para-encontrar.py
- scenes/rag-memoria-externa/04-embeddings-como-geometria.py
- scenes/rag-memoria-externa/05-navegando-o-hnsw.py
- scenes/rag-memoria-externa/07-onde-quebra.py
- scenes/reflexao-e-autocritica/00-ponte.py
- scenes/reflexao-e-autocritica/03-o-passo-para-tras.py
- scenes/reflexao-e-autocritica/05-o-espectro-dos-verificadores.py
- scenes/reflexao-e-autocritica/06-o-ponto-cego.py
- scenes/rnns-lstms-memoria-que-desvanece/00-ponte.py
- scenes/rnns-lstms-memoria-que-desvanece/01-a-rede-desenrolada.py
- scenes/rnns-lstms-memoria-que-desvanece/02-o-gradiente-que-some.py
- scenes/rnns-lstms-memoria-que-desvanece/03-o-gradiente-que-explode.py
- scenes/rnns-lstms-memoria-que-desvanece/04-a-esteira-da-lstm.py
- scenes/ssms-e-mamba/00-ponte.py
- scenes/ssms-e-mamba/01-a-conta-quadratica.py
- scenes/ssms-e-mamba/02-o-tanque-e-o-estado.py
- scenes/ssms-e-mamba/03-discretizar-com-zoh.py
- scenes/ssms-e-mamba/04-duas-faces-do-s4.py
- scenes/ssms-e-mamba/05-o-problema-da-invariancia.py
- scenes/ssms-e-mamba/06-selecao-no-mamba.py
- scenes/ssms-e-mamba/07-linear-vs-quadratico.py
- scenes/tool-use-e-function-calling/00-ponte.py
- scenes/transformer-atencao-e-tudo/00-ponte.py
- scenes/transformer-atencao-e-tudo/01-todas-as-palavras-de-uma-vez.py
- scenes/transformer-atencao-e-tudo/02-query-key-value.py
- scenes/transformer-atencao-e-tudo/03-por-que-raiz-de-dk.py
- scenes/transformer-atencao-e-tudo/05-codificacao-posicional.py
- scenes/transformer-atencao-e-tudo/07-mascara-causal.py
- scenes/vaes-e-gans/00-ponte.py
- scenes/vaes-e-gans/03-o-elbo-como-cabo-de-guerra.py
- scenes/vaes-e-gans/04-reparametrizacao.py
- scenes/vaes-e-gans/05-o-jogo-da-gan.py
- scenes/vaes-e-gans/06-colapso-de-modo-vs-borrao.py
- scenes/world-models-e-dreamer/00-ponte.py
- scenes/world-models-e-dreamer/01-o-mundo-real-e-caro.py
- scenes/world-models-e-dreamer/03-treinar-no-sonho-e-transferir.py
- scenes/world-models-e-dreamer/04-o-rssm.py
- scenes/world-models-e-dreamer/05-exemplo-numerico-da-kl.py
- scenes/world-models-e-dreamer/06-imaginacao-diferenciavel.py
- scenes/world-models-e-dreamer/07-dreamerv3-e-o-diamante.py
