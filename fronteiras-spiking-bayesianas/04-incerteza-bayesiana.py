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



class IncertezaBayesiana(Scene):
    def construct(self):
        abertura(self, "Incerteza bayesiana", Text("não um peso: uma distribuição sobre pesos", font_size=32, color=GREY_B))
        centro = LEFT*2.9+UP*0.65
        ax = eixos(centro=centro, w=6.4, h=4.1, xr=(-3,3), yr=(-2,2))
        unica = curva(lambda x: 0.85*np.sin(1.25*x), -2.7, 2.7, centro=centro, sx=1.05, sy=1.15, cor=BLUE)
        ulab = Text("uma previsão", font_size=30, color=BLUE).move_to(centro+UP*2.45)
        self.play(Create(ax), Create(unica), FadeIn(ulab), run_time=2.0); self.wait(1.2)
        rng = np.random.default_rng(6)
        feixe = VGroup()
        for i in range(9):
            a, b, c = rng.normal(0.85,0.22), rng.normal(1.25,0.16), rng.normal(0,0.28)
            feixe.add(curva(lambda x, a=a, b=b, c=c: a*np.sin(b*x)+c, -2.7, 2.7, centro=centro, sx=1.05, sy=1.15, cor=TEAL))
        for c in feixe: c.set_stroke(opacity=0.45, width=3)
        flab = Text("feixe amostrado de p(w|D)", font_size=30, color=TEAL).move_to(centro+UP*2.45)
        self.play(LaggedStart(*[Create(c) for c in feixe], lag_ratio=0.1), Succession(FadeOut(ulab), FadeIn(flab)), run_time=2.6); self.wait(1.4)
        valores = [0.90, 0.85, 0.92, 0.88, 0.40]
        barras = VGroup(*[barra(3.15+i*0.72, v*2.7, RED if v<0.5 else GREEN, base=-1.55, larg=0.52) for i,v in enumerate(valores)])
        media = DashedLine(RIGHT*2.75+UP*0.58, RIGHT*6.35+UP*0.58, color=YELLOW, stroke_width=4)
        mlab = Text("média 0,79", font_size=30, color=YELLOW).move_to(RIGHT*4.55+UP*1.05)
        vtit = Text("5 amostras", font_size=30, color=GREY_B).move_to(RIGHT*4.55+UP*2.6)
        anot = Text("cada barra: previsão\nde um peso amostrado", font_size=25, color=GREY_B).move_to(RIGHT*4.55+UP*1.95)
        self.play(FadeIn(vtit), FadeIn(anot), LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.15), run_time=2.2); self.wait(0.9)
        self.play(Create(media), FadeIn(mlab), run_time=1.4); self.wait(1.4)
        eq = MathTex(r"p(y\mid x,\mathcal{D})=\int p(y\mid x,w)\,p(w\mid\mathcal{D})\,dw", color=YELLOW).scale(0.95).to_edge(DOWN, buff=0.35)
        anot2 = Text("média sobre todos os pesos plausíveis, não um só", font_size=25, color=GREY_B).move_to(DOWN*2.4)
        self.play(FadeIn(anot2), Write(eq), run_time=2.0); self.wait(2.2)
        n = nota("a dispersão é a resposta: sei que não sei", GREEN)
        self.play(Succession(FadeOut(eq), FadeIn(n)), Indicate(barras[4], color=WHITE), run_time=1.8); self.wait(2.2)
