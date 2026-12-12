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



class TTTOEstadoOcultoViraPesos(Scene):
    def construct(self):
        abertura(self, "TTT: o estado oculto vira pesos", Text("test-time training: aprender enquanto lê", font_size=32, color=GREY_B))
        tit1 = Text("atenção: tabela cresce", font_size=31, color=RED).move_to(LEFT*3.7+UP*3.0)
        g1 = grade(4, 4, cel=0.42, cor=RED, centro=LEFT*3.7+UP*1.55, preenchidos=tuple(range(16)))
        self.play(FadeIn(tit1), FadeIn(g1), run_time=1.6); self.wait(0.9)
        g2 = grade(8, 8, cel=0.42, cor=RED, centro=LEFT*3.7+UP*1.15, preenchidos=tuple(range(64)))
        self.play(Transform(g1, g2), run_time=2.0); self.wait(1.0)
        clab = MathTex(r"\text{custo}\sim n^2", color=RED).move_to(LEFT*3.7+DOWN*1.15)
        anot1 = Text("cada token olha todos\nos anteriores: n×n pares", font_size=25, color=GREY_B).move_to(LEFT*3.7+DOWN*2.1)
        self.play(Write(clab), FadeIn(anot1), run_time=1.2); self.wait(1.4)
        tit2 = Text("TTT: pesos atualizam", font_size=31, color=GREEN).move_to(RIGHT*3.7+UP*3.0)
        bloco = caixa("Wₜ", GREEN, w=2.6, h=1.9, size=40).move_to(RIGHT*3.7+UP*1.35)
        self.play(FadeIn(tit2), FadeIn(bloco), run_time=1.6); self.wait(0.9)
        tokens = VGroup(*[caixa(t, YELLOW, w=1.1, h=0.62, size=28).move_to(RIGHT*1.9+RIGHT*(i*1.45)+DOWN*0.55) for i,t in enumerate(["x1","x2","x3"])])
        anot2 = Text("estado = pesos de uma mini-rede,\natualizados a cada token", font_size=25, color=GREY_B).move_to(RIGHT*3.7+DOWN*1.85)
        self.play(LaggedStart(*[FadeIn(t) for t in tokens], lag_ratio=0.2), FadeIn(anot2), run_time=1.6); self.wait(0.8)
        for i in range(3):
            self.play(Indicate(tokens[i], color=WHITE), Indicate(bloco, color=YELLOW), run_time=0.9)
        self.wait(0.6)
        eq = MathTex(r"W_t = W_{t-1} - \eta\,\nabla \ell(W_{t-1}; x_t)", color=YELLOW).scale(1.05).to_edge(DOWN, buff=0.4)
        anot3 = Text("η: tamanho do passo; ℓ: erro de previsão no token", font_size=25, color=GREY_B).move_to(DOWN*2.35)
        self.play(FadeOut(anot1), FadeOut(anot2), FadeIn(anot3), Write(eq), run_time=2.0); self.wait(2.2)
        n = nota("estado de tamanho fixo — mas que aprende a cada token", GREEN)
        self.play(Succession(FadeOut(eq), FadeIn(n)), run_time=1.2); self.wait(2.4)
