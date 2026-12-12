"""RED-04 · Dentro da rede: Dijkstra na prática — série Pacotes em trânsito.
Cabeçalho de scenes/_template.py (helpers P0) + terminal()."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo.
    Em ThreeDScene, fixe o grupo no frame e remova após o FadeOut
    (ver 04-a-paisagem-do-custo.py)."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)

def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    """Caixa com margem interna mínima de 0.35 por lado: a caixa cresce
    com o texto, o texto nunca encosta nem vaza (feedback 2026-12-11)."""
    t = Text(texto, font_size=fs)
    w = max(w, t.width + 0.7)
    h = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.14, width=w, height=h, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def chip(texto, cor=BLUE, fs=30):
    t = Text(texto, font_size=fs)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.0, t.width + 0.7),
                         height=max(0.66, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


# --- Helpers P0 (inspirados no 3Blue1Brown, código nosso; ver
# ANALISE-3B1B.md). Copiar junto com o cabeçalho para cada cena. ---

def valor_cor(v, vmax=1.0):
    """Número -> cor: positivo azul, negativo vermelho, perto de zero
    quase branco; intensidade = magnitude (teto em vmax)."""
    t = min(abs(v) / vmax, 1.0) if vmax else 0.0
    base = BLUE if v >= 0 else RED
    return interpolate_color(WHITE, base, 0.25 + 0.75 * t)


def _ponto_na_borda(obj, direcao):
    """Ponto onde o raio centro+direcao sai da caixa envolvente de obj."""
    c = obj.get_center()
    dx, dy = direcao[0], direcao[1]
    ts = []
    if abs(dx) > 1e-6:
        ts.append((obj.width / 2) / abs(dx))
    if abs(dy) > 1e-6:
        ts.append((obj.height / 2) / abs(dy))
    return c + direcao * (min(ts) if ts else 0)


def seta_entre(a, b, rotulo=None, cor=GREY_B, fs=26):
    """Seta da borda de a até a borda de b (respiro 0.08 nas pontas,
    comprimento visível) com rótulo fora da linha, deslocado na
    perpendicular para cima. Devolve VGroup(seta[, rótulo])."""
    ca, cb = a.get_center(), b.get_center()
    d = cb - ca
    norma = np.linalg.norm(d[:2])
    direcao = d / norma if norma > 1e-6 else RIGHT
    inicio = _ponto_na_borda(a, direcao) + direcao * 0.08
    fim = _ponto_na_borda(b, -direcao) - direcao * 0.08
    seta = Arrow(inicio, fim, buff=0, color=cor, stroke_width=4,
                 max_tip_length_to_length_ratio=0.18)
    grupo = VGroup(seta)
    if rotulo is not None:
        t = Text(rotulo, font_size=fs, color=cor)
        perp = np.array([-direcao[1], direcao[0], 0.0])
        if perp[1] < 0:
            perp = -perp
        meio = (inicio + fim) / 2
        t.move_to(meio + perp * (t.height / 2 + 0.15))
        grupo.add(t)
    return grupo


def _esticar_fundo(item, largura=None, altura=None):
    """Uniformiza sem distorcer o texto: numa caixa()/chip() (VGroup
    fundo+texto) só o fundo estica e o texto recentra; objeto simples
    escala proporcionalmente."""
    if isinstance(item, VGroup) and len(item.submobjects) >= 2:
        fundo = item.submobjects[0]
        if largura is not None:
            fundo.stretch_to_fit_width(largura)
        if altura is not None:
            fundo.stretch_to_fit_height(altura)
        for resto in item.submobjects[1:]:
            resto.move_to(fundo.get_center())
    elif largura is not None:
        item.scale(largura / item.width)
    elif altura is not None:
        item.scale(altura / item.height)


def coluna(itens, buff=0.25):
    """Blocos empilhados com respiro >=0.25 e todos da mesma largura
    (a do maior bloco) — regra 'blocos do mesmo tamanho' num passo."""
    itens = list(itens)
    largura = max(i.width for i in itens)
    for i in itens:
        if i.width < largura - 1e-6:
            _esticar_fundo(i, largura=largura)
    return VGroup(*itens).arrange(DOWN, buff=buff)


def fileira(itens, buff=0.25):
    """Blocos lado a lado com respiro >=0.25 e todos da mesma altura."""
    itens = list(itens)
    altura = max(i.height for i in itens)
    for i in itens:
        if i.height < altura - 1e-6:
            _esticar_fundo(i, altura=altura)
    return VGroup(*itens).arrange(RIGHT, buff=buff)


def destaque(obj, cor=YELLOW, buff=0.18):
    """Destaque com teto: moldura entra, pulsa uma vez e sai; nunca
    cobre o diagrama. Amarelo é só para o foco do beat (um por vez).
    Uso: self.play(destaque(bloco))"""
    moldura = SurroundingRectangle(obj, buff=buff, color=cor,
                                   stroke_width=4, corner_radius=0.12)
    return Succession(
        Create(moldura, run_time=0.35),
        moldura.animate.set_stroke(width=7),
        moldura.animate.set_stroke(width=4),
        FadeOut(moldura, run_time=0.35),
    )


def cascata(grupo, anim=FadeIn, lag=None, run_time=1.2, **kw):
    """Entrada em cascata padronizada: lag proporcional ao tamanho do
    grupo (grupos grandes cascateiam suave, sem arrastar)."""
    itens = list(grupo.submobjects) if isinstance(grupo, VGroup) else list(grupo)
    if lag is None:
        lag = min(0.15, 1.0 / max(len(itens), 1))
    return LaggedStart(*[anim(i, **kw) for i in itens],
                       lag_ratio=lag, run_time=run_time)


def trocar_texto(scene, antigo, novo_texto, fs=None, cor=None, run_time=0.6):
    """Troca um texto por outro na mesma posição (FadeOut+FadeIn, nunca
    Transform entre textos) e DEVOLVE a referência nova:
    leg = trocar_texto(self, leg, 'novo texto')."""
    if fs is None:
        fs = getattr(antigo, "font_size", 30) if antigo is not None else 30
    if cor is None and antigo is not None:
        cor = antigo.get_color()
    novo = Text(novo_texto, font_size=fs, color=cor or WHITE)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    if antigo is None:
        scene.play(FadeIn(novo, shift=UP * 0.15), run_time=run_time)
        return novo
    novo.move_to(antigo.get_center())
    scene.play(AnimationGroup(FadeOut(antigo, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15),
                              lag_ratio=0.35),
               run_time=run_time)
    return novo


def anotacao(texto):
    """Explicação curta do papel de um elemento (não só o nome):
    font 25, GREY_B, posicionar ao lado com next_to, fora de setas."""
    return Text(texto, font_size=25, color=GREY_B)



# --- componente terminal (scenes/_terminal.py) ---
FONTE_MONO = "DejaVu Sans Mono"
COR_FUNDO = "#0d1117"
COR_BARRA = "#161b22"
COR_BORDA = "#30363d"
COR_PROMPT = "#3fb950"
COR_COMANDO = "#e6edf3"
COR_SAIDA = "#8b949e"
COR_CURSOR = "#3fb950"


def _linha(texto, cor, fs=28):
    return Text(texto, font=FONTE_MONO, font_size=fs, color=cor)


def _janela_terminal(titulo, largura, altura):
    """Janela + barra de título + três pontinhos. Retorna (grupo, topo_y)
    onde topo_y é o y da primeira linha de conteúdo."""
    janela = RoundedRectangle(
        corner_radius=0.18, width=largura, height=altura,
        color=COR_BORDA, fill_color=COR_FUNDO, fill_opacity=1,
        stroke_width=2,
    )
    barra_h = 0.55
    barra = RoundedRectangle(
        corner_radius=0.18, width=largura, height=barra_h,
        color=COR_BORDA, fill_color=COR_BARRA, fill_opacity=1,
        stroke_width=2,
    )
    barra.move_to(janela.get_top() + DOWN * (barra_h / 2))
    # cobre os cantos inferiores arredondados da barra
    tampa = Rectangle(
        width=largura - 0.04, height=0.2,
        fill_color=COR_BARRA, fill_opacity=1, stroke_width=0,
    ).move_to(barra.get_bottom() + UP * 0.1)
    pontos = VGroup(*[
        Dot(radius=0.09, color=c)
        for c in ["#ff5f57", "#febc2e", "#28c840"]
    ]).arrange(RIGHT, buff=0.18)
    pontos.move_to(barra.get_left() + RIGHT * 0.65)
    titulo_t = Text(titulo, font=FONTE_MONO, font_size=24, color=COR_SAIDA)
    titulo_t.move_to(barra.get_center())
    grupo = VGroup(janela, barra, tampa, pontos, titulo_t)
    topo_y = janela.get_top()[1] - barra_h - 0.55
    return grupo, topo_y


def terminal(scene, comando, saida, prompt="pepper@sprawl:~$",
             titulo="terminal — zsh", largura=11.6, altura=5.7,
             centro=ORIGIN, espera_final=1.2):
    """Anima: janela entra, comando é digitado, saída linha a linha,
    cursor piscando no prompt seguinte. Retorna o VGroup da janela."""
    grupo, topo_y = _janela_terminal(titulo, largura, altura)
    grupo.move_to(centro)
    # recalcula topo após mover
    topo_y += centro[1]
    margem_x = centro[0] - largura / 2 + 0.45
    largura_util = largura - 0.9
    dy = 0.52

    scene.play(FadeIn(grupo, shift=UP * 0.25), run_time=0.7)

    # prompt + comando digitado
    p = _linha(prompt + " ", COR_PROMPT)
    p.move_to([margem_x + p.width / 2, topo_y, 0])
    cmd = _linha(comando, COR_COMANDO)
    if cmd.width > largura_util - p.width:
        cmd.scale_to_fit_width(largura_util - p.width)
    cmd.next_to(p, RIGHT, buff=0.18)
    cmd.set_y(topo_y)
    scene.play(FadeIn(p), run_time=0.3)
    scene.play(AddTextLetterByLetter(cmd), run_time=max(0.8, len(comando) * 0.045))
    scene.wait(0.35)

    # saída linha a linha
    y = topo_y - dy
    for linha in saida:
        t = _linha(linha if linha else " ", COR_SAIDA)
        if t.width > largura_util:
            t.scale_to_fit_width(largura_util)
        t.move_to([margem_x + t.width / 2, y, 0])
        scene.play(FadeIn(t, shift=RIGHT * 0.12), run_time=0.28)
        y -= dy

    # prompt seguinte + cursor piscando
    p2 = _linha(prompt + " ", COR_PROMPT)
    p2.move_to([margem_x + p2.width / 2, y, 0])
    cursor = Rectangle(width=0.16, height=0.34, fill_color=COR_CURSOR,
                       fill_opacity=1, stroke_width=0)
    cursor.next_to(p2, RIGHT, buff=0.08)
    cursor.set_y(y)
    scene.play(FadeIn(p2), FadeIn(cursor), run_time=0.3)
    for _ in range(2):
        scene.play(FadeOut(cursor), run_time=0.35)
        scene.play(FadeIn(cursor), run_time=0.35)
    scene.wait(espera_final)
    return grupo




# --- renderizador de especificação (visual por tipo, guardrails do guia) ---
PALETA = ["#FF5A5A", "#FFB454", "#35D3E8", "#4C8DFF", "#3ED598", "#9A7BFF"]

def _legenda(scene, texto, atual=None):
    if atual is None:
        leg = Text(texto, font_size=30, color=GREY_A)
        if leg.width > 12.4:
            leg.scale_to_fit_width(12.4)
        leg.move_to([0, -3.12, 0])
        scene.play(FadeIn(leg, shift=UP * 0.15), run_time=0.6)
        return leg
    novo = Text(texto, font_size=30, color=GREY_A)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    novo.move_to(atual.get_center())
    scene.play(AnimationGroup(FadeOut(atual, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15), lag_ratio=0.35),
               run_time=0.6)
    return novo

def _nota(texto, largura_max):
    n = anotacao(texto)
    if n.width > largura_max:
        n.scale_to_fit_width(largura_max)
    return n

def _beats(scene, spec, alvos):
    """Legendas em 3 beats + destaque sequencial, mirando spec['duracao']."""
    legendas = spec["legendas"]
    leg = _legenda(scene, legendas[0])
    restante = spec["duracao"] - 2.1 - 2.2 - 0.6
    n = max(len(alvos), 1)
    espera = max(1.2, (restante - n * 1.15 - 1.2) / 3)
    scene.wait(espera)
    metade = max(1, n // 2)
    for i, alvo in enumerate(alvos):
        if i == metade and len(legendas) > 1:
            leg = _legenda(scene, legendas[1], leg)
            scene.wait(espera)
        scene.play(destaque(alvo, cor=spec["destaque"], buff=0.12))
    if len(legendas) > 2:
        leg = _legenda(scene, legendas[2], leg)
    scene.wait(espera + 0.8)

def render_spec(scene, spec):
    abertura(scene, spec["titulo"],
             Text(spec["subtitulo"], font_size=32, color=GREY_B))
    tipo, itens = spec["tipo"], spec["itens"]
    cores = spec["cores"]
    if tipo == "terminal":
        terminal(scene, spec["comando"], spec["saida"],
                 centro=np.array([0, 0.45, 0]), altura=5.5, espera_final=0.8)
        _beats(scene, dict(spec, duracao=spec["duracao"] - 6.5), [])
        return
    if tipo == "fluxo":
        caixas = [caixa(r, cor=cores[i % len(cores)], fs=26)
                  for i, (r, _) in enumerate(itens)]
        grupo = fileira(caixas, buff=0.55)
        if grupo.width > 12.5:
            grupo.scale_to_fit_width(12.5)
        grupo.move_to([0, 1.25, 0])
        notas = VGroup()
        centros = [c.get_center()[0] for c in caixas]
        passo = min(abs(centros[i + 1] - centros[i])
                    for i in range(len(centros) - 1)) if len(centros) > 1 else 4.0
        for c, (_, nota) in zip(caixas, itens):
            nt = _nota(nota, passo - 0.35)
            nt.move_to([c.get_center()[0], 0.18, 0])
            notas.add(nt)
        scene.play(cascata(grupo, run_time=1.4))
        setas = VGroup(*[seta_entre(caixas[i], caixas[i + 1], cor=GREY_B)
                         for i in range(len(caixas) - 1)])
        scene.play(FadeIn(setas), cascata(notas, run_time=1.0))
        _beats(scene, spec, caixas)
        return
    if tipo == "coluna":
        caixas = [caixa(r, cor=cores[i % len(cores)], fs=27)
                  for i, (r, _) in enumerate(itens)]
        grupo = coluna(caixas, buff=0.32)
        grupo.move_to([-3.7, 0.55, 0])
        notas = VGroup()
        for c, (_, nota) in zip(caixas, itens):
            # anotacao colada na caixa (alinhada a esquerda), sem vazar da tela
            nt = _nota(nota, 6.45 - (c.get_right()[0] + 0.5))
            nt.next_to(c, RIGHT, buff=0.5)
            notas.add(nt)
        scene.play(cascata(grupo, run_time=1.4))
        scene.play(cascata(notas, run_time=1.0))
        _beats(scene, spec, caixas)
        return
    if tipo == "comparacao":
        esq = coluna([caixa(itens[0][0], cor=cores[0], fs=27),
                      caixa(itens[1][0], cor=cores[0], fs=27)], buff=1.05)
        dir_ = coluna([caixa(itens[2][0], cor=cores[1], fs=27),
                       caixa(itens[3][0], cor=cores[1], fs=27)], buff=1.05)
        esq.move_to([-3.4, 1.05, 0]); dir_.move_to([3.4, 1.05, 0])
        vs = Text("×", font_size=54, color=GREY_B).move_to([0, 1.05, 0])
        notas = VGroup()
        for c, (_, nota) in zip(list(esq) + list(dir_), itens):
            nt = _nota(nota, 4.6)
            nt.next_to(c, DOWN, buff=0.16)
            notas.add(nt)
        scene.play(cascata(esq, run_time=1.0), cascata(dir_, run_time=1.0),
                   FadeIn(vs))
        scene.play(cascata(notas, run_time=1.0))
        _beats(scene, spec, list(esq) + list(dir_))
        return
    if tipo == "grafo":
        nos = [caixa(r, cor=cores[i % len(cores)], fs=25, w=2.3)
               for i, (r, _) in enumerate(itens)]
        # posicoes derivadas das larguras reais: os dois nos do topo nunca
        # se encostam (respiro de 0.7 entre bordas, seta visivel) e os das
        # pontas ficam dentro da area segura x em [-6.45, 6.45]
        pos = [(-(6.45 - nos[0].width / 2), 0.0),
               (-(nos[1].width / 2 + 0.35), 1.75),
               (nos[2].width / 2 + 0.35, 1.75),
               (6.45 - nos[3].width / 2, 0.0)]
        for c, p in zip(nos, pos):
            c.move_to([p[0], p[1], 0])
        arestas = VGroup(*[seta_entre(nos[i], nos[i + 1], cor=GREY_B)
                           for i in range(len(nos) - 1)])
        notas = VGroup()
        for i, (c, (_, nota)) in enumerate(zip(nos, itens)):
            nt = _nota(nota, abs(pos[2][0] - pos[1][0]) - 0.35 if i in (1, 2) else 3.0)
            nt.next_to(c, UP if i in (1, 2) else DOWN, buff=0.22)
            if nt.get_right()[0] > 6.45:
                nt.shift(LEFT * (nt.get_right()[0] - 6.45))
            if nt.get_left()[0] < -6.45:
                nt.shift(RIGHT * (-6.45 - nt.get_left()[0]))
            notas.add(nt)
        scene.play(cascata(VGroup(*nos), run_time=1.4))
        scene.play(FadeIn(arestas), cascata(notas, run_time=1.0))
        # pacote do lado oposto da anotacao de cada no: nunca sobre o texto
        desvios = [UP * 0.8, DOWN * 0.8, DOWN * 0.8, UP * 0.8]
        pacote = Dot(nos[0].get_center() + desvios[0], color=spec["destaque"],
                     radius=0.13)
        scene.play(FadeIn(pacote), run_time=0.4)
        for c, dv in zip(nos[1:], desvios[1:]):
            scene.play(pacote.animate.move_to(c.get_center() + dv),
                       run_time=0.9)
        _beats(scene, dict(spec, duracao=spec["duracao"] - 3.1), nos)
        return
    if tipo == "grade":
        celulas = []
        for i, (r, _) in enumerate(itens):
            cor = valor_cor(0.9 - 0.45 * i, vmax=1.0) if i % 2 == 0 else cores[i % len(cores)]
            celulas.append(caixa(r, cor=cor, fs=27, w=3.4, h=1.05))
        linhas = VGroup(fileira(celulas[:2], buff=0.5),
                        fileira(celulas[2:], buff=0.5))
        grade = coluna(list(linhas), buff=0.75)
        grade.move_to([0, 1.05, 0])
        notas = VGroup()
        for c, (_, nota) in zip(celulas, itens):
            nt = _nota(nota, 3.65)
            nt.next_to(c, DOWN, buff=0.16)
            notas.add(nt)
        scene.play(cascata(grade, run_time=1.4))
        scene.play(cascata(notas, run_time=1.0))
        _beats(scene, spec, celulas)
        return
    if tipo == "camadas":
        camadas, rotulos = [], []
        for i, (r, nota) in enumerate(itens):
            w, h = 11.4 - 1.9 * i, 4.7 - 1.05 * i
            ret = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                                   color=cores[i % len(cores)],
                                   fill_color=cores[i % len(cores)],
                                   fill_opacity=0.07, stroke_width=3)
            ret.move_to([0, 0.55, 0])
            rot = Text(r, font_size=27, color=cores[i % len(cores)])
            rot.move_to(ret.get_corner(UL) + RIGHT * (rot.width / 2 + 0.3)
                        + DOWN * 0.27)
            camadas.append(ret); rotulos.append(rot)
        notas = VGroup(*[_nota(nota, 8.5) for _, nota in itens])
        for j, nt in enumerate(notas):
            nt.move_to([0, -2.35, 0])
        scene.play(cascata(VGroup(*camadas), run_time=1.6))
        scene.play(cascata(VGroup(*rotulos), run_time=1.0))
        leg = _legenda(scene, spec["legendas"][0])
        espera = max(1.5, (spec["duracao"] - 12.5) / 3)
        scene.wait(espera)
        for i, ret in enumerate(camadas):
            scene.play(destaque(ret, cor=spec["destaque"], buff=0.06))
            if i == 1:
                leg = _legenda(scene, spec["legendas"][1], leg)
                scene.wait(espera)
        leg = _legenda(scene, spec["legendas"][2], leg)
        scene.wait(espera + 0.8)
        return
    raise ValueError(tipo)

SPEC = {'titulo': 'Dentro da rede: Dijkstra na prática', 'subtitulo': 'RED-04 · parte 2 de 4', 'tipo': 'grafo', 'itens': [('o grafo', 'nós e enlaces com custo'), ('estado dos enlaces', 'todos sabem o mapa'), ('caminho mínimo', 'Dijkstra calcula as rotas'), ('convergência', 'o mapa novo se espalha')], 'legendas': ['OSPF (Open Shortest Path First): todos veem o mapa.', 'Dijkstra roda de verdade aqui.', 'Enlace caído, rotas recalculadas.'], 'duracao': 28.0, 'cores': ['#35D3E8', '#4C8DFF', '#2EC4B6', '#7BD3F7'], 'destaque': '#FFD60A'}


class Red04DentroDaRedeDijkstra(Scene):
    def construct(self):
        render_spec(self, SPEC)
