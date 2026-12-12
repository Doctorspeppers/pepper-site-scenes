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



class ORSSM(Scene):
    def construct(self):
        abertura(self, "O RSSM", Text("memória determinística + incerteza estocástica", font_size=32, color=GREY_B))
        hs = [Dot(LEFT*5+i*2.5*RIGHT+UP*1.85, color=BLUE, radius=0.13) for i in range(5)]
        hlabs = VGroup(*[MathTex(r"h_%d"%i, color=BLUE).next_to(hs[i], UP, buff=0.22) for i in range(5)])
        setas_h = VGroup(*[seta(hs[i].get_right(), hs[i+1].get_left(), BLUE) for i in range(4)])
        tit1 = Text("h: linha sólida (GRU), memória determinística", font_size=30, color=BLUE).move_to(UP*3.1)
        anot_h = Text("GRU: memória que\ncarrega o passado", font_size=25, color=GREY_B).move_to(LEFT*4.65+DOWN*2.35)
        self.play(FadeIn(tit1), LaggedStart(*[FadeIn(h) for h in hs], lag_ratio=0.12), Create(setas_h), FadeIn(hlabs), FadeIn(anot_h), run_time=2.4); self.wait(1.2)
        nuvens = VGroup(*[nuvem(LEFT*5+i*2.5*RIGHT+DOWN*0.35, n=18, esp=0.34, cor=GREEN, seed=10+i) for i in range(5)])
        zlab = Text("z: nuvem amostrada, o que é incerto", font_size=30, color=GREEN).move_to(DOWN*1.55)
        vert = VGroup(*[seta(hs[i].get_bottom(), LEFT*5+i*2.5*RIGHT+UP*0.35, GREY_B) for i in range(5)])
        anot_z = Text("amostra: futuros\npossíveis", font_size=25, color=GREY_B).move_to(RIGHT*4.65+DOWN*2.35)
        self.play(Create(vert), LaggedStart(*[FadeIn(nv) for nv in nuvens], lag_ratio=0.15), FadeIn(zlab), FadeIn(anot_z), run_time=2.4); self.wait(1.4)
        self.play(FadeOut(tit1), FadeOut(zlab), FadeOut(anot_h), FadeOut(anot_z), run_time=0.8)
        eq1 = MathTex(r"p(z_t\mid h_t)\ \text{(prévia: imagina)}", color=GREEN).move_to(LEFT*3.1+DOWN*2.35)
        eq2 = MathTex(r"q(z_t\mid h_t,x_t)\ \text{(posterior: viu)}", color=YELLOW).move_to(RIGHT*3.1+DOWN*2.35)
        self.play(Write(eq1), run_time=1.5); self.wait(0.9)
        self.play(Write(eq2), run_time=1.5); self.wait(1.4)
        n = nota("custo KL: punir a prévia quando ela erra a posterior")
        self.play(FadeOut(eq1), FadeOut(eq2), FadeIn(n), run_time=1.2); self.wait(2.2)
        n2 = nota("RSSM = esqueleto certo + detalhe probabilístico", GREEN)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); self.wait(2.2)
