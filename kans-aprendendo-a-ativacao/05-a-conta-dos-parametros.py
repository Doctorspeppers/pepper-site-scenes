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



class AContaDosParametros(Scene):
    def construct(self):
        abertura(self, "A conta dos parâmetros", Text("cada aresta KAN custa uma curva inteira", font_size=32, color=GREY_B))
        def rede(centro, cor, n=5):
            esq = [centro+LEFT*1.5+UP*(1.4-i*0.7) for i in range(n)]
            dir_ = [centro+RIGHT*1.5+UP*(1.4-i*0.7) for i in range(n)]
            linhas = VGroup(*[Line(a,b,color=cor,stroke_width=2,stroke_opacity=0.55) for a in esq for b in dir_])
            pontos = VGroup(*[Dot(p,color=cor,radius=0.08) for p in esq+dir_])
            return VGroup(linhas, pontos)
        mlp = rede(LEFT*3.4+UP*0.7, BLUE); kan = rede(RIGHT*3.4+UP*0.7, GREEN)
        t1 = Text("MLP 10 → 10", font_size=32, color=BLUE).move_to(LEFT*3.4+UP*2.9)
        t2 = Text("KAN 10 → 10", font_size=32, color=GREEN).move_to(RIGHT*3.4+UP*2.9)
        self.play(FadeIn(t1), FadeIn(mlp), run_time=1.8); self.wait(0.8)
        c1 = Text("110 parâmetros", font_size=34, color=BLUE).move_to(LEFT*3.4+DOWN*1.55)
        anot_c1 = Text("100 pesos + 10 vieses", font_size=25, color=GREY_B).move_to(LEFT*3.4+DOWN*2.3)
        self.play(FadeIn(c1, shift=UP*0.2), FadeIn(anot_c1), run_time=1.0); self.wait(1.4)
        self.play(FadeIn(t2), FadeIn(kan), run_time=1.8); self.wait(0.8)
        c2 = Text("≈ 1.000 parâmetros", font_size=34, color=GREEN).move_to(RIGHT*3.4+DOWN*1.55)
        anot_c2 = Text("100 arestas × ~10 coeficientes", font_size=25, color=GREY_B).move_to(RIGHT*3.4+DOWN*2.3)
        self.play(FadeIn(c2, shift=UP*0.2), FadeIn(anot_c2), run_time=1.0); self.wait(1.4)
        n = nota("~10x por aresta: spline com vários coeficientes", YELLOW)
        self.play(FadeIn(n), run_time=0.9); self.wait(2.0)
        self.play(FadeOut(mlp), FadeOut(kan), FadeOut(t1), FadeOut(t2), FadeOut(c1), FadeOut(c2), FadeOut(anot_c1), FadeOut(anot_c2), run_time=1.2)
        mini = rede(ORIGIN+UP*0.6, GREEN, n=3)
        mt = Text("KAN minúscula", font_size=34, color=GREEN).move_to(UP*2.9)
        eq = MathTex(r"f(x,y)=\sin(x^2+y^2)", color=YELLOW).move_to(DOWN*1.7)
        anot_mini = Text("2 entradas, poucas curvas", font_size=25, color=GREY_B).move_to(DOWN*1.05)
        self.play(FadeIn(mt), FadeIn(mini), Write(eq), FadeIn(anot_mini), run_time=2.0); self.wait(1.4)
        n2 = nota("em fórmula suave, poucas curvas vencem muitos pesos", GREEN)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); self.wait(2.4)
