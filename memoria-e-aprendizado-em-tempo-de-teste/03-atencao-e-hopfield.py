"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def caixa(s, cor=BLUE, w=2.4, h=1.0, size=30):
    _linhas = [Text(_l, font_size=size, color=WHITE) for _l in s.split("\n")]
    t = VGroup(*_linhas).arrange(DOWN, buff=0.12) if len(_linhas) > 1 else _linhas[0]
    # Margem interna mínima (feedback do Pepper, 2026-12-11): 0.35 por lado;
    # a caixa cresce com o texto em vez de encolher a fonte.
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.12, width=largura, height=altura,
                         color=cor, fill_color=cor, fill_opacity=0.15,
                         stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def nota(s, cor=YELLOW):
    t = Text(s, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if t.width > 12.4:
        t.scale(12.4 / t.width)
    return t


def seta(a, b, cor=GREY_B):
    return Arrow(a, b, color=cor, buff=0.08, stroke_width=5,
                 max_tip_length_to_length_ratio=0.18)


def curva(fn, x0=-3.0, x1=3.0, centro=ORIGIN, sx=1.0, sy=1.0, cor=BLUE):
    pts = [centro + np.array([sx * x, sy * fn(x), 0.0])
           for x in np.linspace(x0, x1, 90)]
    v = VMobject(color=cor, stroke_width=5)
    v.set_points_smoothly(pts)
    return v


def eixos(centro=ORIGIN, w=6.0, h=4.0, xr=(-3, 3), yr=(-2, 2)):
    ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
              x_length=w, y_length=h, tips=False,
              axis_config={"color": GREY_B, "stroke_width": 3})
    ax.move_to(centro)
    return ax


def grade(cols, rows, cel=0.42, cor=GREY_B, centro=ORIGIN, preenchidos=()):
    sqs = VGroup()
    for j in range(rows):
        for i in range(cols):
            idx = j * cols + i
            op = 0.55 if idx in preenchidos else 0.0
            s = Square(side_length=cel, color=cor, fill_color=cor,
                       fill_opacity=op, stroke_width=2)
            s.move_to(centro + np.array([(i - (cols - 1) / 2) * cel,
                                         ((rows - 1) / 2 - j) * cel, 0.0]))
            sqs.add(s)
    return sqs


def nuvem(centro, n=26, esp=0.55, cor=BLUE, seed=1):
    rng = np.random.default_rng(seed)
    return VGroup(*[Dot(centro + np.array([x, y, 0.0]), color=cor, radius=0.055)
                    for x, y in rng.normal(0, esp, (n, 2))])


def barra(x, altura, cor, base=-1.8, larg=0.7):
    r = Rectangle(width=larg, height=max(altura, 0.05), color=cor,
                  fill_color=cor, fill_opacity=0.55, stroke_width=3)
    r.move_to(np.array([x, base + max(altura, 0.05) / 2, 0.0]))
    return r



class AtencaoEHopfield(Scene):
    def construct(self):
        abertura(self, "Atenção é Hopfield", Text("a mesma fórmula, com outros nomes", font_size=32, color=GREY_B))
        eq1 = MathTex(r"\xi^{\text{novo}} = X\,\mathrm{softmax}(\beta X^\top \xi)", color=BLUE).scale(1.2).move_to(UP*2.2)
        tit1 = Text("Hopfield moderno (2021)", font_size=31, color=BLUE).move_to(UP*3.15)
        self.play(FadeIn(tit1), Write(eq1), run_time=2.2); self.wait(1.6)
        anot = Text("ξ é a pista; X guarda os padrões; β controla o foco", font_size=25, color=GREY_B).move_to(DOWN*0.35)
        self.play(FadeIn(anot), run_time=0.9); self.wait(1.3)
        eq2 = MathTex(r"\mathrm{softmax}\left(\frac{QK^\top}{\sqrt d}\right)V", color=GREEN).scale(1.2).move_to(UP*0.55)
        tit2 = Text("atenção do Transformer", font_size=31, color=GREEN).move_to(UP*1.45)
        self.play(FadeIn(tit2), FadeOut(anot), TransformFromCopy(eq1, eq2), run_time=2.2); self.wait(1.4)
        mapa = Text("pista ξ vira consulta Q; padrões X viram K e V", font_size=31, color=YELLOW).move_to(DOWN*0.55)
        self.play(FadeIn(mapa), run_time=1.0); self.wait(1.8)
        b1 = barra(-2.2, 1.85, GREEN, base=-2.55, larg=1.15); b2 = barra(-0.4, 0.12, GREY_B, base=-2.55, larg=1.15)
        l1 = Text("0,982", font_size=31, color=GREEN).next_to(b1, UP, buff=0.18)
        l2 = Text("0,018", font_size=31, color=GREY_B).next_to(b2, UP, buff=0.18)
        ex = Text("(0,9 , 0,1)  →  pesos de atenção", font_size=31, color=YELLOW).move_to(RIGHT*3.6+DOWN*1.5)
        self.play(FadeOut(mapa), GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(l1), FadeIn(l2), FadeIn(ex), run_time=2.0); self.wait(1.8)
        n = nota("recuperar memória e atender são o mesmo gesto", GREEN)
        self.play(FadeIn(n), run_time=0.9); self.wait(5.4)
