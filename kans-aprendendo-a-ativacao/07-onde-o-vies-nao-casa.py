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



class OndeOViesNaoCasa(Scene):
    def construct(self):
        abertura(self, "Onde o viés não casa", Text("pixels brutos e linguagem cobram outro preço", font_size=32, color=GREY_B))
        img = grade(8, 8, cel=0.34, cor=BLUE, centro=LEFT*3.9+UP*0.75,
                    preenchidos=(9,10,17,18,27,36,45,46,53,54))
        ilab = Text("pixels brutos", font_size=30, color=BLUE).next_to(img, UP, buff=0.3)
        self.play(FadeIn(img), FadeIn(ilab), run_time=1.6); self.wait(1.0)
        w_km = max(Text(s, font_size=30).width for s in ("KAN", "MLP")) + 0.7
        kan = caixa("KAN", GREEN, w=w_km, h=1.0).move_to(LEFT*0.6+UP*1.65)
        mlp = caixa("MLP", BLUE, w=w_km, h=1.0).move_to(LEFT*0.6+DOWN*0.55)
        anot_kan = Text("curva por aresta:\nmais contas", font_size=25, color=GREY_B).move_to(LEFT*0.6+UP*0.55)
        self.play(Create(seta(img.get_right()+UP*0.9, kan.get_left(), GREEN)), FadeIn(kan), FadeIn(anot_kan), run_time=1.4); self.wait(0.7)
        anot_mlp = Text("só pesos:\nmatriz rápida", font_size=25, color=GREY_B).move_to(LEFT*0.6+DOWN*1.6)
        self.play(Create(seta(img.get_right()+DOWN*1.3, mlp.get_left(), BLUE)), FadeIn(mlp), FadeIn(anot_mlp), run_time=1.4); self.wait(1.0)
        barra_kan = barra(3.1, 0.55, GREEN, base=-1.5, larg=1.1)
        barra_mlp = barra(5.0, 2.9, BLUE, base=-1.5, larg=1.1)
        bl1 = Text("KAN", font_size=30, color=GREEN).next_to(barra_kan, DOWN, buff=0.2)
        bl2 = Text("MLP", font_size=30, color=BLUE).next_to(barra_mlp, DOWN, buff=0.2)
        tit = Text("velocidade de treino", font_size=30, color=GREY_B).move_to(RIGHT*4.05+UP*2.55)
        self.play(FadeIn(tit), GrowFromEdge(barra_kan, DOWN), GrowFromEdge(barra_mlp, DOWN), FadeIn(bl1), FadeIn(bl2), run_time=2.2); self.wait(1.2)
        n = nota("matriz densa roda no hardware; spline, nem tanto", YELLOW)
        self.play(FadeIn(n), run_time=0.9); self.wait(2.0)
        n2 = nota("viés certo no problema certo: fórmula sim, pixel não", GREEN)
        self.play(FadeOut(n), FadeIn(n2), Indicate(kan, color=YELLOW), run_time=1.8); n = n2; self.wait(5.4)
