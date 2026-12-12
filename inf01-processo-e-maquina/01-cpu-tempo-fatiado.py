"""Cena da série (frentes Algoritmos / Topologia-infra).
Cabeçalho e helpers P0 copiados de scenes/_template.py: o render
recebe só o sceneCode. Guardrails em scenes/GUIA-DE-CENAS.md."""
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



# --- Componente de terminal (scenes/_terminal.py) ---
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



class INF01Parte1(Scene):
    def construct(self):
        abertura(self, 'CPU: tempo fatiado', Text('uma fatia para cada processo', font_size=32, color=GREY_B))
        terminal(self, 'top -o %CPU', ['PID  USER  %CPU  %MEM  COMMAND', '812  pepper  87.3   4.1  node', '913  pepper  41.0   2.8  postgres', '104  root     3.2   0.4  systemd', 'Tasks: 214 total, 2 running'], espera_final=0.8)
        self.wait(0.8)
        self.play(FadeOut(*self.mobjects), run_time=0.6)
        itens = [
            caixa('fatia de tempo', cor="#3ED598", fs=30),
            caixa('fila de prontos', cor=YELLOW, fs=30),
            caixa('contenção', cor=RED, fs=30),
        ]
        grupo = fileira(itens, buff=0.55).move_to(UP * 0.9)
        self.play(cascata(grupo, run_time=1.6))
        setas = VGroup(*[seta_entre(itens[i], itens[i + 1]) for i in range(len(itens) - 1)])
        self.play(cascata(setas, run_time=1.0))
        leg = Text('a CPU é fatiada entre processos', font_size=30, color=GREY_B).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(leg, shift=UP * 0.15), run_time=0.6)
        self.wait(4.6)
        a0 = anotacao('milissegundos por vez').next_to(itens[0], DOWN, buff=0.3)
        self.play(FadeIn(a0, shift=UP * 0.12), run_time=0.55)
        self.play(destaque(itens[0]), run_time=1.1)
        a1 = anotacao('esperando um núcleo').next_to(itens[1], DOWN, buff=0.3)
        self.play(FadeIn(a1, shift=UP * 0.12), run_time=0.55)
        self.play(destaque(itens[1]), run_time=1.1)
        a2 = anotacao('fila maior que os núcleos').next_to(itens[2], DOWN, buff=0.3)
        self.play(FadeIn(a2, shift=UP * 0.12), run_time=0.55)
        self.play(destaque(itens[2]), run_time=1.1)
        self.wait(2.2)
        leg = trocar_texto(self, leg, 'fila maior que núcleos é lentidão', fs=30, cor=GREY_B)
        self.wait(2.6)
        self.play(FadeOut(*self.mobjects), run_time=0.6)
