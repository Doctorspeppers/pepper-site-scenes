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



class TreinarNoSonhoETransferir(Scene):
    def construct(self):
        abertura(self, "Treinar no sonho e transferir", Text("a pista imaginada é borrada — e isso ajuda", font_size=32, color=GREY_B))
        def pista(centro, cor, op=1.0):
            return Ellipse(width=7.6, height=3.4, color=cor, stroke_width=6, stroke_opacity=op).move_to(centro)
        p = pista(UP*0.75, BLUE, 0.75)
        tit = Text("pista do sonho", font_size=32, color=BLUE).move_to(UP*3.05)
        carro = Dot(LEFT*3.8+UP*0.75, color=YELLOW, radius=0.15)
        anot_pol = Text("política = quem decide\na direção", font_size=25, color=GREY_B).move_to(UP*0.75)
        self.play(FadeIn(tit), Create(p), FadeIn(carro), FadeIn(anot_pol), run_time=1.8); self.wait(0.8)
        pontos = [LEFT*3.8+UP*0.75, LEFT*2.2+UP*2.25, RIGHT*1.5+UP*2.4, RIGHT*3.8+UP*0.9, RIGHT*2.0+DOWN*0.85, LEFT*2.0+DOWN*0.85, LEFT*3.8+UP*0.75]
        for pt in pontos[1:]:
            self.play(carro.animate.move_to(pt), run_time=0.85, rate_func=smooth)
        self.wait(0.8)
        tau = MathTex(r"\tau\ \uparrow", color=RED).move_to(RIGHT*5.5+UP*2.6)
        borrada = VGroup(*[pista(UP*0.75+np.array([dx,dy,0]), BLUE, 0.28) for dx,dy in [(0.18,0.1),(-0.18,-0.08),(0.1,-0.16)]])
        n = nota("temperatura τ: sonho mais imperfeito, política mais robusta")
        anot_sonho = Text("treina aqui; o carro real nem aparece", font_size=25, color=GREY_B).move_to(DOWN*2.2)
        self.play(FadeIn(tau), FadeIn(borrada), FadeIn(n), FadeIn(anot_sonho), run_time=1.8); self.wait(2.0)
        tit_new = Text("pista real", font_size=32, color=GREEN).move_to(UP*3.05)
        self.play(FadeOut(borrada), FadeOut(tau), FadeOut(anot_pol), FadeOut(anot_sonho), Transform(p, pista(UP*0.75, GREEN, 1.0)), FadeOut(tit), FadeIn(tit_new), run_time=1.8); tit = tit_new; self.wait(0.8)
        for pt in pontos[1:]:
            self.play(carro.animate.move_to(pt), run_time=0.8, rate_func=smooth)
        bandeira = Text("volta completa!", font_size=34, color=GREEN).move_to(UP*0.75)
        self.play(FadeIn(bandeira, scale=1.2), run_time=1.2); self.wait(1.4)
        n2 = nota("treinou sem tocar na pista real — e transferiu", GREEN)
        self.play(FadeOut(n), run_time=0.5)
        self.play(FadeIn(n2), run_time=0.7); self.wait(2.4)
