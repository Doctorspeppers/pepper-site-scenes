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



class ExemploNumericoDaKL(Scene):
    def construct(self):
        abertura(self, "Exemplo numérico da KL", Text("a porta está aberta? prévia vs. posterior", font_size=32, color=GREY_B))
        base = Line(LEFT*5.5+DOWN*1.8, RIGHT*5.5+DOWN*1.8, color=GREY_B, stroke_width=3)
        self.play(Create(base), run_time=1.0)
        q1 = barra(-3.4, 2.7, YELLOW, base=-1.8, larg=1.2); q2 = barra(-1.6, 0.3, YELLOW, base=-1.8, larg=1.2)
        p1 = barra(1.6, 2.4, GREEN, base=-1.8, larg=1.2); p2 = barra(3.4, 0.6, GREEN, base=-1.8, larg=1.2)
        labs = VGroup(Text("aberta", font_size=30).move_to(LEFT*3.4+DOWN*2.25), Text("fechada", font_size=30).move_to(LEFT*1.6+DOWN*2.25),
                      Text("aberta", font_size=30).move_to(RIGHT*1.6+DOWN*2.25), Text("fechada", font_size=30).move_to(RIGHT*3.4+DOWN*2.25))
        tq = Text("q: viu a porta (0,9 / 0,1)", font_size=29, color=YELLOW).move_to(LEFT*2.95+UP*2.9)
        tp = Text("p: imaginou (0,8 / 0,2)", font_size=29, color=GREEN).move_to(RIGHT*2.95+UP*2.9)
        anot_barra = Text("altura da barra = probabilidade", font_size=25, color=GREY_B).move_to(UP*1.95)
        self.play(FadeIn(tq), GrowFromEdge(q1, DOWN), GrowFromEdge(q2, DOWN), FadeIn(labs), FadeIn(anot_barra), run_time=2.0); self.wait(1.2)
        self.play(FadeIn(tp), GrowFromEdge(p1, DOWN), GrowFromEdge(p2, DOWN), run_time=2.0); self.wait(1.2)
        n = nota("prévia perto da posterior: KL ≈ 0,071 nats", GREEN)
        anot_new = Text("nat: unidade do custo KL", font_size=25, color=GREY_B).move_to(UP*1.95)
        self.play(FadeIn(n), FadeOut(anot_barra), FadeIn(anot_new), run_time=0.9); anot_barra = anot_new; self.wait(2.0)
        p1b = barra(1.6, 0.3, RED, base=-1.8, larg=1.2); p2b = barra(3.4, 2.7, RED, base=-1.8, larg=1.2)
        tp2 = Text("p: imaginou errado (0,1 / 0,9)", font_size=29, color=RED).move_to(RIGHT*2.95+UP*2.9)
        self.play(Transform(p1, p1b), Transform(p2, p2b), FadeOut(tp), FadeIn(tp2), run_time=2.0); tp = tp2; self.wait(1.2)
        n2 = nota("prévia invertida: KL ≈ 2,2 nats — punição pesada", RED)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); n = n2; self.wait(2.2)
        eq = MathTex(r"\mathrm{KL}(q\,\|\,p)=\sum q\log\frac{q}{p}", color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(n), FadeIn(eq), run_time=1.2); n = eq; self.wait(2.4)
