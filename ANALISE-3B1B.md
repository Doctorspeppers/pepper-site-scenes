# Análise 3Blue1Brown (3b1b/videos) — técnicas e helpers para a nossa série

Estudo feito em 2026-12-11 a pedido do Pepper, com foco em **funções que
facilitem a escrita das cenas e a pipeline**. Fontes lidas (só leitura,
nada executado): `README.md`, `manim_imports_ext.py`, `custom/backdrops.py`,
`custom/drawings.py`, `_2024/transformers/helpers.py` (819 linhas — o
arquivo mais instrutivo do repo) e buscas de código em
`_2024/transformers/` (attention/mlp/ml_basics).

**Licença**: o repo `3b1b/videos` é CC BY-NC-SA 4.0; a biblioteca Manim
dele é MIT. Aprendemos padrões e escrevemos código nosso — nada copiado.
Ele usa o fork próprio (ManimGL, `manimgl`, `InteractiveScene`), não a
Community Edition que usamos no Railway.

## 1. Como ele organiza (o que vale imitar)

- **Um `helpers.py` por vídeo/série**: em `_2024/transformers/helpers.py`
  vivem os objetos reutilizáveis do tema (`NeuralNetwork`, `WeightMatrix`,
  `NumericEmbedding`, `Dial`, `MachineWithDials`, `LabeledArrow`) e as
  animações compostas (`show_matrix_vector_product`,
  `data_flying_animation`, `ContextAnimation`, `RandomizeMatrixEntries`).
  A cena em si vira roteiro curto que chama helpers. É exatamente o papel
  que `_template.py` + `_terminal.py` já cumprem aqui — a proposta é
  engordar esse kit por frente (IA, redes, segurança…).
- **Import único** (`manim_imports_ext.py`): um arquivo que importa a lib
  + extensões `custom/`. No nosso caso o render recebe só o `sceneCode`,
  então o equivalente é o cabeçalho copiado do `_template.py` — manter.
- **Objetos de domínio como classes `VGroup`** com métodos de animação
  próprios (`Dial.set_value`, `Dial.animate_set_value`,
  `MachineWithDials.random_change_animation`). O objeto sabe se animar;
  a cena só orquestra. Isso é o maior ganho de escrita: `rede.pulsar()`
  em vez de 15 linhas de `LaggedStart` repetidas.
- **Animações compostas como funções que recebem `scene`**:
  `show_matrix_vector_product(scene, matrix, vector, ...)` executa uma
  sequência inteira de beats. Equivalente nosso: `mostrar_produto(...)`,
  `fluxo_de_dados(scene, origem, destino)`.
- **Valor → cor** (`value_to_color`): mapeamento contínuo de número para
  cor (positivo azul, negativo vermelho, intensidade = magnitude). É a
  assinatura visual dele em pesos/embeddings — adotável já.
- **Ritmo**: `lag_ratio` pequeno (0.001–0.1) em `LaggedStartMap`/
  `FadeIn` de grupos grandes para cascata suave; `run_time` por beat
  proporcional à complexidade; `VShowPassingFlash`/`VFadeInThenOut`
  (GL) para varredura de destaque sem poluir — equivalentes CE abaixo.
- **Intuição antes da fórmula**: objeto concreto → manipulação contínua
  (`ValueTracker` + `always_redraw`, ex. ângulo entre vetores em
  `mlp.py`, reta ajustável em `ml_basics.py`) → só então a equação,
  com os termos coloridos na mesma cor dos objetos que representam.
- **Equações**: `Tex`/`TexText` com substrings coloridas e
  `TransformMatchingTex` para a equação "andar" entre passos sem
  piscar. Nós já usamos; formalizar helper `equacao()` com mapa de cores.

## 2. Helpers propostos (priorizados)

Assinaturas pensadas para colar no cabeçalho do `_template.py` (CE,
guardrails nossos: margem 0.35, respiro ≥0.25, texto centrado, fonte
≥25, nada de `Transform` entre textos).

### P0 — ganho imediato em toda cena

1. **`valor_cor(v, vmax=1.0)`** — número → cor (azul positivo, vermelho
   negativo, branco perto de zero). Inspirado no `value_to_color` dele.
   ```python
   def valor_cor(v, vmax=1.0):
       t = min(abs(v) / vmax, 1.0)
       base = BLUE if v >= 0 else RED
       return interpolate_color(WHITE, base, 0.25 + 0.75 * t)
   # uso: Dot(color=valor_cor(peso)), célula de matriz, barra de atenção
   ```
2. **`seta_entre(a, b, rotulo=None, cor=GREY_B)`** — seta com buff
   pequeno (0.08, nossa regra), comprimento visível garantido e rótulo
   fora da linha (deslocado perpendicular). Mata a classe de erro
   "seta espremida / rótulo sobre seta".
   ```python
   s = seta_entre(caixa_q, caixa_k, rotulo="Q·Kᵀ")
   self.play(Create(s))
   ```
3. **`coluna(itens, buff=0.25)` / `fileira(itens, buff=0.25)`** —
   `VGroup(...).arrange(...)` + uniformização de largura
   (`match_width` no maior) num passo só. Codifica a regra "blocos do
   mesmo tamanho".
   ```python
   blocos = coluna([caixa("embedding"), caixa("atenção"), caixa("MLP")])
   ```
4. **`destaque(obj, cor=YELLOW)`** — animação composta de destaque com
   teto (nosso guardrail): `SurroundingRectangle` que entra, pulsa uma
   vez e sai; nunca cobre o diagrama.
   ```python
   self.play(destaque(bloco_atencao))
   ```
5. **`cascata(grupo, anim=FadeIn, lag=0.08, run_time=1.2)`** — entrada
   em cascata padronizada (`LaggedStart` com lag proporcional ao
   tamanho do grupo, como ele faz com `lag_ratio=1/len(points)`).
   ```python
   self.play(cascata(tokens))
   ```
6. **`trocar_texto(scene, antigo, novo_texto, **kw)`** — FadeOut+FadeIn
   na mesma posição devolvendo a referência nova; elimina o erro
   recorrente de sobreposição que já nos mordeu três vezes.
   ```python
   leg = trocar_texto(self, leg, "agora o gradiente desce")
   ```

### P1 — objetos de domínio por frente

7. **`RedeNeural(camadas, raio=0.16)`** (classe `VGroup`, espírito do
   `NeuralNetwork` dele): nós + conexões com opacidade por peso,
   métodos `.ativar(valores)`, `.pulso()` (flash passando pelas
   conexões), `.randomizar()`. Serve IA inteira e reaproveita em
   Algoritmos/História (Perceptron).
   ```python
   rede = RedeNeural([4, 6, 3]).to_edge(LEFT)
   self.play(rede.pulso())
   ```
8. **`MatrizValores(valores, vmax=1.0)`** — grade de células coloridas
   por `valor_cor`, com `.destacar_linha(i)`, `.destacar_celula(i,j)`.
   Para atenção, pesos, tabelas de roteamento (Redes), matriz de
   confusão. Equivalente enxuto do `WeightMatrix`/`NumericEmbedding`.
9. **`Medidor(rotulo, vmin, vmax, valor)`** — o `Dial` dele adaptado:
   mostrador com `ValueTracker` interno, `.animar_para(v)` e leitura
   numérica via `always_redraw`. Para loss, temperatura, taxa de
   aprendizado, latência (Redes/Infra), força de senha (Segurança).
   ```python
   loss = Medidor("loss", 0, 3, 2.4)
   self.play(loss.animar_para(0.3), run_time=2)
   ```
10. **`fluxo(scene, origem, destino, n=12, cor=YELLOW)`** — partículas
    viajando de um objeto a outro (o `data_flying_animation` dele):
    dados entrando na rede, pacotes na rede, requisições no servidor.
    Um helper, três frentes.
11. **`equacao(tex, cores=None)`** — `MathTex` com mapa
    substring→cor e tamanho padrão da série; combinada com
    `TransformMatchingTex` entre passos.
    ```python
    eq = equacao(r"\text{atenção} = \text{softmax}(QK^T/\sqrt{d_k})V",
                 cores={"Q": BLUE, "K": TEAL, "V": GREEN})
    ```

### P2 — pipeline e sincronia

12. **`beat(scene, narracao_id, *anims, espera=0.4)`** — marca de
    sincronia cena↔narração: registra (em comentário/log da cena) o
    trecho de narração daquele beat e padroniza a respiração entre
    beats. Hoje a sincronia é manual na montagem; beats nomeados
    permitem gerar o roteiro de narração a partir do código e conferir
    duração por parte antes do render.
13. **`pergunta_gancho(texto)`** — cartão do gancho (primeiros 3,5s do
    reel) como objeto padrão: texto grande amarelo + cena forte atrás.
    Formaliza o padrão pós-métricas do reel 1.
14. **`quadro_final(resumo, proximo=None)`** — fechamento padrão de
    parte: resumo em 1 linha + ponte para a próxima (a série é
    encadeada). Reduz variação e facilita a montagem do vídeo completo.
15. **Lint novo (tools)**: regras `HLP001` — cena que monta seta/caixa
    na mão onde existe helper (aviso, não erro); e contagem de beats
    vs. duração alvo da parte (25–35s) a partir dos `run_time`/`wait`.

## 3. O que NÃO adotar (ManimGL ≠ CE)

| Ele (GL) | Nós (CE) | Observação |
|---|---|---|
| `InteractiveScene`, `manimgl -se`, `checkpoint_paste()` | render via MCP + revisão por frames | fluxo interativo dele não existe no nosso serviço; nosso equivalente é o lint + validador geométrico + frames |
| `TexText` / `OldTex` | `Text` / `MathTex` | tipografia dele é LaTeX em tudo; nós mantemos `Text` (fonte do sistema) + `MathTex` pontual |
| `VShowPassingFlash`, `VFadeInThenOut` | `ShowPassingFlash`, `FadeIn`+`FadeOut` | nomes/assinaturas diferem; encapsular no `destaque()`/`pulso()` |
| `DecimalMatrix` custom, `MobjectMatrix` | `Matrix`/`DecimalTable` ou grade própria | nossa `MatrizValores` resolve com controle de cor |
| `frame` / câmera livre, `fix_in_frame` | `add_fixed_in_frame_mobjects` (3D) | já é nosso padrão |
| Pi creatures, `custom/characters` | — | identidade dele; a nossa é vinheta + terminal + cor por frente |
| Arquivos de cena gigantes por vídeo | cena = parte de 25–35s | nosso formato reel/post pede peças curtas e reaproveitáveis |

Cores/tipografia dele: fundo preto, texto branco, azul/vermelho como
par semântico, amarelo para destaque pontual, fonte LaTeX. Nós já
estamos próximos (fundo escuro, cor por frente); a adoção concreta é o
par azul/vermelho semântico via `valor_cor` e amarelo só para o foco
do beat — nunca dois destaques amarelos ao mesmo tempo.

## 4. Proposta de atualização (diff conceitual, não aplicado)

**`_template.py`** — acrescentar ao cabeçalho copiável: `valor_cor`,
`seta_entre`, `coluna`, `fileira`, `destaque`, `cascata`,
`trocar_texto` (P0) e, por frente, importar do kit da frente quando
existir (`RedeNeural`, `MatrizValores`, `Medidor`, `fluxo`, `equacao`).

**`GUIA-DE-CENAS.md`** — nova seção "Helpers do template (inspirados no
3b1b, código nosso)": lista P0/P1 com exemplo de 1 linha cada; regra
"objeto que se repete em 3+ cenas vira classe com método de animação";
regra do amarelo único; beats nomeados casando com a narração.

**Pipeline** — `beat()` + lint de duração estimada por parte entram no
`manim-tools-guardrails` junto do lint atual; nada muda no render.

Nenhuma mudança foi aplicada — aguardando aprovação do Pepper para
implementar o P0 no template e testar numa cena nova.
