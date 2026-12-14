"""A válvula e o seu limite — frente História (Quem construiu isto), sépia/dourado.
Cabeçalho e helpers P0 copiados de scenes/_template.py."""
"""Template de cena da série. Copie o cabeçalho para cada arquivo de cena
(o render recebe só o sceneCode, sem imports locais).
Checklist completo em scenes/GUIA-DE-CENAS.md."""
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



DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')


TEAL_H = ManimColor('#2EC4B6')
VERM = ManimColor('#E4572E')

def rotulo(txt, cor=WHITE, fs=30):
    return Text(txt, font_size=fs, color=cor)

def onda(x0, y0, largura, amp, cor, ciclos=2):
    pts = []
    for i in range(81):
        t = i / 80
        pts.append([x0 + largura * t, y0 + amp * np.sin(2 * np.pi * ciclos * t), 0])
    w = VMobject(color=cor, stroke_width=5)
    w.set_points_smoothly([np.array(p) for p in pts])
    return w

def fluxo(pontos, cor, n=6, raio=0.07):
    return VGroup(*[Dot(pontos[0], color=cor, radius=raio) for _ in range(n)])

def mover_fluxo(dots, destino, run_time=1.6):
    return LaggedStart(*[d.animate.move_to(destino) for d in dots],
                       lag_ratio=0.12, run_time=run_time)



# --- Âncoras nomeadas (referência única de layout, 2026-12-14):
# todo posicionamento deriva daqui, sem coordenadas soltas. ---
AREA_X = 6.2
AREA_TOPO = 3.35
AREA_BASE = -3.35
CENTRO = ORIGIN
ESQ = LEFT * 4.6
DIR = RIGHT * 4.6
MEIO_ESQ = LEFT * 2.3
MEIO_DIR = RIGHT * 2.3
LINHA_TITULO = 3.0
LINHA_BASE = -2.6

class ValvulaLimite(Scene):
    def construct(self):
        abertura(self, "A válvula e o seu limite", Text("válvulas", font_size=32, color=GREY_B))
        # --- a válvula por dentro: filamento aquece, elétrons fluem ---
        tubo = RoundedRectangle(corner_radius=0.55, width=2.6, height=4.9,
                                color=SEPIA, stroke_width=4,
                                fill_color=SEPIA, fill_opacity=0.08).move_to(MEIO_ESQ + UP * 0.25)
        base = Rectangle(width=3.0, height=0.45, color=GREY_B, fill_color=GREY_B,
                         fill_opacity=0.35).move_to(MEIO_ESQ + DOWN * 2.45)
        pinos = VGroup(*[Line(MEIO_ESQ + RIGHT * (-0.85 + i * 0.57) + DOWN * 2.65,
                              MEIO_ESQ + RIGHT * (-0.85 + i * 0.57) + DOWN * 3.1,
                              color=GREY_B, stroke_width=4) for i in range(4)])
        fil_pts = [[-2.55 + (0.45 if i % 2 else -0.45), -1.55 + i * 0.46, 0] for i in range(8)]
        filamento = VMobject(color=GREY_B, stroke_width=6)
        filamento.set_points_as_corners([np.array(p) for p in fil_pts])
        placa = Line([-1.35, -1.7, 0], [-1.35, 2.1, 0], color=DOURO, stroke_width=7)
        lab = rotulo("válvula", DOURO, 34).move_to(ESQ + UP * 0.25)
        self.play(Create(tubo), FadeIn(base), FadeIn(pinos), Create(filamento),
                  Create(placa), FadeIn(lab), run_time=1.6)
        # aquece: filamento incandesce e o calor sobe
        calor = VGroup(*[onda(-3.15 + i * 0.85, 3.0, 0.5, 0.14, VERM, ciclos=1).rotate(PI / 2, about_point=[-3.15 + i * 0.85, 3.0, 0]) for i in range(3)])
        termometro = Rectangle(width=0.5, height=3.9, color=GREY_B, stroke_width=3).move_to(MEIO_DIR + UP * 0.15)
        mercurio = Rectangle(width=0.32, height=0.3, color=VERM, fill_color=VERM,
                             fill_opacity=0.9).move_to(MEIO_DIR + DOWN * 1.65)
        lab_calor = rotulo("calor", VERM, 30).move_to(MEIO_DIR + UP * 2.5)
        eletrons = fluxo([[-1.95, -1.3, 0]], DOURO, n=7)
        destinos = VGroup(*[Dot([-1.45, -1.3 + i * 0.48, 0], radius=0.01) for i in range(7)])
        self.play(filamento.animate.set_color(VERM), Create(calor),
                  FadeIn(termometro), FadeIn(mercurio), FadeIn(lab_calor), run_time=1.4)
        self.play(mercurio.animate.stretch_to_fit_height(3.5).move_to(MEIO_DIR + DOWN * 0.05),
                  LaggedStart(*[e.animate.move_to([-1.45, -1.3 + i * 0.48, 0])
                                for i, e in enumerate(eletrons)], lag_ratio=0.1, run_time=1.6),
                  run_time=1.6)
        self.wait(0.6)
        # --- 18 mil delas: a grade do ENIAC, falhando uma a uma ---
        self.play(FadeOut(VGroup(tubo, base, pinos, filamento, placa, calor,
                                 termometro, mercurio, lab_calor, eletrons, destinos)),
                  lab.animate.move_to(CENTRO + UP * LINHA_TITULO), run_time=0.8)
        lab = trocar_texto(self, lab, "ENIAC · 18.000", fs=36, cor=DOURO)
        grade = VGroup()
        for r in range(4):
            for c in range(9):
                v = RoundedRectangle(corner_radius=0.16, width=0.72, height=1.05,
                                     color=SEPIA, stroke_width=3,
                                     fill_color=VERM, fill_opacity=0.55)
                v.move_to([-5.2 + c * 1.3, 1.7 - r * 1.45, 0])
                grade.add(v)
        self.play(cascata(grade, run_time=1.8), run_time=1.8)
        falhas = [3, 11, 17, 24, 30]
        xis = VGroup()
        for i in falhas:
            c = grade[i].get_center()
            xis.add(VGroup(Line(c + [-0.25, -0.35, 0], c + [0.25, 0.35, 0], color=RED, stroke_width=6),
                           Line(c + [-0.25, 0.35, 0], c + [0.25, -0.35, 0], color=RED, stroke_width=6)))
        self.play(LaggedStart(*[grade[i].animate.set_fill(BLACK, opacity=0.9).set_stroke(GREY_D)
                                for i in falhas], lag_ratio=0.25, run_time=2.0),
                  cascata(xis, run_time=2.0), run_time=2.0)
        self.wait(0.8)
        # --- o interruptor precisa encolher: válvula grande -> cristal ---
        self.play(FadeOut(grade), FadeOut(xis), run_time=0.7)
        lab = trocar_texto(self, lab, "encolher", fs=36, cor=DOURO)
        grande = RoundedRectangle(corner_radius=0.5, width=2.2, height=4.2, color=VERM,
                                  stroke_width=4, fill_color=VERM, fill_opacity=0.25).move_to(ESQ + DOWN * 0.2)
        fil2 = VMobject(color=VERM, stroke_width=6)
        fil2.set_points_as_corners([np.array([-4.6 + (0.42 if i % 2 else -0.42), -1.55 + i * 0.45, 0]) for i in range(7)])
        seta = Arrow(ESQ + RIGHT * 1.35 + DOWN * 0.2, CENTRO + LEFT * 1.65 + DOWN * 0.2,
                     buff=0.05, color=DOURO, stroke_width=7)
        cristal = Polygon([0, 1.15, 0], [1.2, 0.45, 0], [1.2, -0.85, 0],
                          [0, -1.55, 0], [-1.2, -0.85, 0], [-1.2, 0.45, 0],
                          color=TEAL_H, stroke_width=4, fill_color=TEAL_H, fill_opacity=0.3)
        lab_cristal = rotulo("semicondutor", TEAL_H, 30).move_to(CENTRO + DOWN * 2.15)
        self.play(FadeIn(grande), Create(fil2), run_time=1.0)
        self.play(grande.animate.scale(0.45).move_to(ESQ + DOWN * 1.2),
                  fil2.animate.scale(0.45).move_to(ESQ + DOWN * 1.2),
                  Create(seta), run_time=1.6)
        self.play(FadeIn(cristal, scale=0.6), FadeIn(lab_cristal), run_time=1.0)
        # a chave no cristal abre e fecha: corrente passa / não passa
        fio = Line(CENTRO + RIGHT * 1.2 + DOWN * 0.2, DIR + DOWN * 0.2, color=GREY_B, stroke_width=4)
        lampada = Circle(radius=0.5, color=DOURO, stroke_width=4,
                         fill_color=DOURO, fill_opacity=0.1).move_to(DIR + DOWN * 0.2)
        pulsos = fluxo([[1.45, -0.2, 0]], DOURO, n=5)
        self.play(Create(fio), FadeIn(lampada), run_time=0.8)
        self.play(mover_fluxo(pulsos, DIR + DOWN * 0.2, 1.4),
                  lampada.animate.set_fill(DOURO, opacity=0.95), run_time=1.4)
        self.play(lampada.animate.set_fill(DOURO, opacity=0.1), FadeOut(pulsos), run_time=0.7)
        pulsos2 = fluxo([[1.45, -0.2, 0]], DOURO, n=5)
        self.play(mover_fluxo(pulsos2, DIR + DOWN * 0.2, 1.4),
                  lampada.animate.set_fill(DOURO, opacity=0.95), run_time=1.4)
        self.wait(0.9)
