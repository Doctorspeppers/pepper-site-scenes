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
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura);
    # a caixa cresce para caber o texto, nunca encolhe o texto.
    _lines = [Text(_l, font_size=size, color=WHITE) for _l in s.split("\n")]
    t = VGroup(*_lines).arrange(DOWN, buff=0.12) if len(_lines) > 1 else _lines[0]
    r = RoundedRectangle(corner_radius=0.12, width=max(w, t.width + 0.7),
                         height=max(h, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.15, stroke_width=3)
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



class OTeoremaDe1957(Scene):
    def construct(self):
        abertura(self, "O teorema de 1957", Text("Kolmogorov–Arnold: muitas variáveis, só curvas de uma", font_size=32, color=GREY_B))
        ax = eixos(centro=LEFT*3.6+UP*0.5, w=4.6, h=3.6, xr=(-2,2), yr=(-2,2))
        sup = VGroup(*[curva(lambda x, k=k: 0.55*np.sin(1.8*x+k*0.7)+k*0.28-0.55, -2, 2, centro=LEFT*3.6+UP*0.5, sx=1.1, sy=0.9, cor=BLUE) for k in range(5)])
        flab = MathTex(r"f(x,y)", color=BLUE).next_to(ax, UP, buff=0.25)
        self.play(Create(ax), LaggedStart(*[Create(c) for c in sup], lag_ratio=0.15), FadeIn(flab), run_time=2.6); self.wait(1.0)
        n = nota("uma função de várias variáveis..."); self.play(FadeIn(n), run_time=0.8); self.wait(1.4)
        arr = seta(LEFT*1.0+UP*0.5, RIGHT*0.2+UP*0.5, YELLOW)
        self.play(Create(arr), run_time=1.0); self.wait(0.6)
        cam1 = VGroup(*[curva(lambda x, k=k: 0.5*np.sin(2*x+k), -1.4, 1.4, centro=RIGHT*2.2+UP*(1.9-k*0.95), sx=0.75, sy=0.42, cor=GREEN) for k in range(3)])
        lab1 = Text("curvas de x e de y", font_size=30, color=GREEN).next_to(cam1, UP, buff=0.3)
        self.play(LaggedStart(*[Create(c) for c in cam1], lag_ratio=0.2), FadeIn(lab1), run_time=2.2); self.wait(1.0)
        soma = caixa("soma", YELLOW, w=1.5, h=0.8).move_to(RIGHT*4.75+UP*0.95)
        setas = VGroup(*[seta(RIGHT*3.3+UP*(1.9-k*0.95), soma.get_left(), GREY_B) for k in range(3)])
        self.play(Create(setas), FadeIn(soma), run_time=1.6); self.wait(1.0)
        cam2 = curva(lambda x: 0.8*np.tanh(1.4*x), -1.4, 1.4, centro=RIGHT*4.3+DOWN*0.9, sx=0.85, sy=0.7, cor=RED)
        lab2 = MathTex(r"\Phi_q(\cdot)", color=RED).scale(0.85).move_to(RIGHT*5.85+DOWN*0.35)
        anot_phi = Text("Φ: curva final", font_size=25, color=GREY_B).move_to(RIGHT*4.3+DOWN*1.95)
        self.play(Create(seta(soma.get_bottom(), RIGHT*4.75+DOWN*0.1, GREY_B)), Create(cam2), FadeIn(lab2), FadeIn(anot_phi), run_time=1.8); self.wait(1.0)
        eq = MathTex(r"f=\sum_q \Phi_q\left(\sum_p \phi_{q,p}(x_p)\right)", color=YELLOW).scale(1.05).move_to(DOWN*2.55)
        self.play(FadeOut(n), Write(eq), run_time=2.2); self.wait(2.2)
        n2 = nota("somas e funções de uma variável bastam — em teoria", GREEN)
        self.play(FadeOut(eq), FadeIn(n2), run_time=1.2); self.wait(2.2)
