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



class NeuronioLifDisparando(Scene):
    def construct(self):
        abertura(self, "Neurônio LIF disparando", Text("vaza, acumula, cruza o limiar, reseta", font_size=32, color=GREY_B))
        centro = UP*0.7
        ax = eixos(centro=centro, w=10.5, h=4.2, xr=(0,8), yr=(-2,2))
        limiar = DashedLine(centro+LEFT*5.1+UP*1.35, centro+RIGHT*5.1+UP*1.35, color=RED, stroke_width=4)
        llab = MathTex(r"\vartheta=1{,}0", color=RED).move_to(centro+RIGHT*4.35+UP*1.72)
        ulab = MathTex(r"U(t)", color=BLUE).move_to(centro+LEFT*5.55+UP*1.85)
        self.play(Create(ax), Create(limiar), FadeIn(llab), FadeIn(ulab), run_time=1.8); self.wait(0.9)
        valores = [0.30, 0.57, 0.81, 1.03]
        pts = [centro+np.array([-4.3+i*1.9, -1.55+v*2.55, 0]) for i,v in enumerate(valores)]
        pontos = VGroup(*[Dot(p, color=BLUE, radius=0.11) for p in pts])
        labs = VGroup(*[Text(("%.2f"%v).replace(".",","), font_size=29, color=BLUE).next_to(pts[i], UP, buff=0.22) for i,v in enumerate(valores)])
        linhas = VGroup(*[Line(pts[i], pts[i+1], color=BLUE, stroke_width=4) for i in range(3)])
        self.play(LaggedStart(*[FadeIn(p) for p in pontos], lag_ratio=0.2), Create(linhas), FadeIn(labs), run_time=2.8); self.wait(1.2)
        anot = Text("U(t): potencial da membrana — soma entrada e vaza", font_size=25, color=GREY_B).move_to(UP*3.3)
        n = nota("0,30 → 0,57 → 0,81 → 1,03: cruzou o limiar")
        self.play(FadeIn(anot), FadeIn(n), run_time=0.9); self.wait(1.8)
        spike = Line(pts[-1], pts[-1]+UP*1.15, color=YELLOW, stroke_width=8)
        slab = Text("spike!", font_size=34, color=YELLOW).move_to(pts[-1]+RIGHT*1.3+UP*0.85)
        reset = Line(pts[-1]+UP*1.15, centro+RIGHT*4.3+DOWN*1.55, color=YELLOW, stroke_width=4)
        self.play(Create(spike), FadeIn(slab), run_time=1.2); self.wait(0.9)
        self.play(Create(reset), Succession(FadeOut(n), FadeIn(n := nota("disparou e resetou: o sinal é o evento, não o valor", YELLOW))), run_time=1.6); self.wait(2.0)
        eq = MathTex(r"\tau_m\dot U=-(U-U_{\text{repouso}})+RI", color=YELLOW).to_edge(DOWN, buff=0.35)
        anot2 = Text("τm: tempo do vazamento · R·I: corrente de entrada", font_size=25, color=GREY_B).move_to(DOWN*2.45)
        self.play(FadeIn(anot2), Succession(FadeOut(n), FadeIn(eq)), run_time=1.2); self.wait(5.4)
