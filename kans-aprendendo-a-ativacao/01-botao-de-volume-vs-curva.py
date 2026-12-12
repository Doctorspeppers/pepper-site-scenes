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



class BotaoDeVolumeVsCurva(Scene):
    def construct(self):
        abertura(self, "Botão de volume vs. curva", Text("MLP pesa a aresta; KAN aprende a função", font_size=32, color=GREY_B))
        mlp_t = Text("MLP", font_size=36, color=BLUE).move_to(LEFT*3.4+UP*2.9)
        kan_t = Text("KAN", font_size=36, color=GREEN).move_to(RIGHT*3.4+UP*2.9)
        a1 = Dot(LEFT*5.2+UP*0.7, color=BLUE, radius=0.11); b1 = Dot(LEFT*1.6+UP*0.7, color=BLUE, radius=0.11)
        a2 = Dot(RIGHT*1.6+UP*0.7, color=GREEN, radius=0.11); b2 = Dot(RIGHT*5.2+UP*0.7, color=GREEN, radius=0.11)
        reta = Line(a1.get_center(), b1.get_center(), color=BLUE, stroke_width=6)
        wlab = MathTex(r"w\cdot x", color=BLUE).next_to(reta, UP, buff=0.25)
        anot_w = Text("um número multiplica x", font_size=25, color=GREY_B).move_to(LEFT*3.4+UP*2.25)
        self.play(FadeIn(mlp_t), FadeIn(a1), FadeIn(b1), Create(reta), FadeIn(wlab), FadeIn(anot_w), run_time=1.6); self.wait(1.0)
        sinal = curva(lambda x: 0.45*np.sin(2.2*x), -1, 1, centro=LEFT*3.4+DOWN*1.2, sx=1.7, sy=1.0, cor=YELLOW)
        sinal2 = curva(lambda x: 0.9*x, -1, 1, centro=LEFT*3.4+DOWN*1.2, sx=1.7, sy=1.0, cor=BLUE)
        lab1 = Text("sinal só amplifica", font_size=30, color=BLUE).next_to(sinal, DOWN, buff=0.6)
        self.play(Create(sinal), run_time=1.4); self.wait(0.8)
        self.play(Transform(sinal, sinal2), FadeIn(lab1), run_time=1.8); self.wait(1.2)
        phi = curva(lambda x: 0.75*np.sin(1.6*x)+0.25*x, -1.6, 1.6, centro=RIGHT*3.4+UP*0.7, sx=1.05, sy=0.85, cor=GREEN)
        plab = MathTex(r"\phi(x)", color=GREEN).scale(0.8).move_to(RIGHT*3.4+UP*1.72)
        anot_phi = Text("curva aprendida, não fixa", font_size=25, color=GREY_B).move_to(RIGHT*3.4+UP*2.32)
        self.play(FadeIn(kan_t), FadeIn(a2), FadeIn(b2), Create(phi), FadeIn(plab), FadeIn(anot_phi), run_time=1.8); self.wait(1.0)
        phi2 = curva(lambda x: 0.55*x*x-0.7, -1.6, 1.6, centro=RIGHT*3.4+UP*0.7, sx=1.05, sy=0.85, cor=GREEN)
        sinal3 = curva(lambda x: 0.8*np.sin(2.6*x)*np.exp(-0.4*x*x), -1, 1, centro=RIGHT*3.4+DOWN*1.2, sx=1.7, sy=1.0, cor=YELLOW)
        lab2 = Text("sinal é deformado", font_size=30, color=GREEN).next_to(sinal3, DOWN, buff=0.35)
        self.play(Transform(phi, phi2), run_time=2.0); self.wait(0.8)
        self.play(Create(sinal3), FadeIn(lab2), run_time=1.6); self.wait(1.2)
        n = nota("na KAN, a ativação mora na aresta — e é aprendida")
        self.play(FadeIn(n, shift=UP*0.2), run_time=1.0); self.wait(2.4)
        self.play(Indicate(phi, color=YELLOW), run_time=1.6); self.wait(1.6)
