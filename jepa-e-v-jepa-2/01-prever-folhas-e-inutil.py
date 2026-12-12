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



class PreverFolhasEInutil(Scene):
    def construct(self):
        abertura(self, "Prever folhas é inútil", Text("o pixel imprevisível domina o erro", font_size=32, color=GREY_B))
        rua = Rectangle(width=8.6, height=4.4, color=GREY_B, stroke_width=3).move_to(LEFT*1.6+UP*0.65)
        estrada = VGroup(*[Line(LEFT*5.6+i*1.35*RIGHT+DOWN*0.9, LEFT*5.0+i*1.35*RIGHT+DOWN*0.9, color=YELLOW, stroke_width=5) for i in range(6)])
        carro = RoundedRectangle(corner_radius=0.15, width=1.7, height=0.75, color=BLUE, fill_color=BLUE, fill_opacity=0.5).move_to(LEFT*2.6+DOWN*0.15)
        rng = np.random.default_rng(3)
        folhas = VGroup(*[Dot(LEFT*1.6+np.array([x,y,0]), color=GREEN, radius=0.055) for x,y in zip(rng.uniform(-4,4,36), rng.uniform(0.9,2.0,36))])
        tit = Text("vídeo de uma rua", font_size=32, color=GREY_B).move_to(LEFT*1.6+UP*3.2)
        self.play(FadeIn(tit), Create(rua), Create(estrada), FadeIn(carro), run_time=2.0); self.wait(0.9)
        self.play(LaggedStart(*[FadeIn(f, scale=0.5) for f in folhas], lag_ratio=0.04), run_time=1.8); self.wait(1.0)
        flab = Text("folhas e reflexos: ruído", font_size=30, color=GREEN).move_to(LEFT*1.6+UP*2.55)
        anot_folhas = Text("reflexo, folha, sombra:\ndetalhe que não decide nada", font_size=25, color=GREY_B).move_to(LEFT*3.2+DOWN*2.45)
        self.play(FadeIn(flab), folhas.animate.shift(RIGHT*0.35), FadeIn(anot_folhas), run_time=1.4); self.wait(0.8)
        self.play(folhas.animate.shift(LEFT*0.6+DOWN*0.12), run_time=1.2); self.wait(0.8)
        b1 = barra(4.6, 2.9, RED, base=-1.7, larg=0.95); b2 = barra(6.0, 0.65, BLUE, base=-1.7, larg=0.95)
        bl1 = Text("folhas", font_size=29, color=RED).next_to(b1, DOWN, buff=0.2)
        bl2 = Text("carro", font_size=29, color=BLUE).next_to(b2, DOWN, buff=0.2)
        btit = Text("erro de pixel", font_size=30, color=GREY_B).move_to(RIGHT*5.3+UP*1.75)
        anot_erro = Text("erro somado por pixel", font_size=25, color=GREY_B).move_to(RIGHT*4.85+UP*2.4)
        self.play(FadeIn(btit), GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(bl1), FadeIn(bl2), FadeIn(anot_erro), run_time=2.0); self.wait(1.2)
        n = nota("prever pixel a pixel gasta capacidade com o imprevisível", RED)
        self.play(FadeIn(n), run_time=0.9); self.wait(2.0)
        n2 = nota("o que importa é o carro — não cada folha", GREEN)
        self.play(FadeOut(n), FadeIn(n2), Indicate(carro, color=YELLOW), run_time=1.8); n = n2; self.wait(2.2)
