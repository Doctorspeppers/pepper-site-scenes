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



class TitansEscreverPorSurpresa(Scene):
    def construct(self):
        abertura(self, "Titans: escrever por surpresa", Text("só o inesperado merece memória", font_size=32, color=GREY_B))
        mem = caixa("memória MLP\nMₜ", GREEN, w=3.3, h=1.5, size=32).move_to(RIGHT*3.6+UP*0.9)
        amem = Text("mini-rede que guarda\no que surpreendeu", font_size=25, color=GREY_B).move_to(RIGHT*3.6+UP*2.35)
        self.play(FadeIn(mem), FadeIn(amem), run_time=1.4); self.wait(0.8)
        tokens = ["o", "gato", "dorme", "XORP!", "no", "tapete"]
        cores = [GREY_B, GREY_B, GREY_B, RED, GREY_B, GREY_B]
        objs = []
        for i,(t,cor) in enumerate(zip(tokens,cores)):
            objs.append(caixa(t, cor, w=1.7, h=0.75, size=27).move_to(LEFT*5.0+RIGHT*(i*2.0)+DOWN*1.35))
        self.play(LaggedStart(*[FadeIn(o, shift=UP*0.2) for o in objs], lag_ratio=0.15), run_time=2.2); self.wait(1.0)
        n = nota("tokens previsíveis passam sem deixar marca")
        self.play(FadeIn(n), run_time=0.9); self.wait(1.6)
        surp = objs[3]
        self.play(Indicate(surp, color=YELLOW, scale_factor=1.25), run_time=1.4); self.wait(0.6)
        self.play(Create(seta(surp.get_top(), mem.get_bottom()+LEFT*0.7, RED)), Indicate(mem, color=YELLOW), run_time=1.8); self.wait(1.0)
        porta = caixa("porta de\nesquecimento α", BLUE, w=3.3, h=1.5, size=30).move_to(LEFT*3.9+UP*1.35)
        aporta = Text("α alto apaga mais\ndo passado", font_size=25, color=GREY_B).move_to(LEFT*3.9+UP*2.8)
        self.play(FadeIn(porta), FadeIn(aporta), Create(seta(porta.get_right(), mem.get_left(), BLUE)), run_time=1.6); self.wait(1.2)
        eq = MathTex(r"M_t=(1-\alpha_t)M_{t-1}+S_t", color=YELLOW).scale(1.15).to_edge(DOWN, buff=0.4)
        anot = Text("Sₜ é a surpresa gravada neste token", font_size=25, color=GREY_B).move_to(DOWN*2.4)
        self.play(FadeOut(n), FadeIn(anot), Write(eq), run_time=1.8); self.wait(2.2)
        n2 = nota("surpresa grava; esquecimento limpa o antigo", GREEN)
        self.play(Succession(FadeOut(eq), FadeIn(n2)), run_time=1.2); self.wait(2.4)
