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



class HopfieldLembrarAPartirDeMetade(Scene):
    def construct(self):
        abertura(self, "Hopfield: lembrar a partir de metade", Text("memória como paisagem de energia", font_size=32, color=GREY_B))
        centro = UP*0.65
        ax = eixos(centro=centro, w=10.5, h=4.3, xr=(-3,3), yr=(-2,2))
        def energia(x):
            return 0.16*x**4 - 1.15*x**2 + 0.35*np.cos(2.4*x) + 0.9
        cur = curva(energia, -2.7, 2.7, centro=centro, sx=1.72, sy=0.95, cor=BLUE)
        elab = MathTex(r"E(\xi)", color=BLUE).move_to(centro+LEFT*5.5+UP*1.8)
        self.play(Create(ax), Create(cur), FadeIn(elab), run_time=2.2); self.wait(1.0)
        vales = [-1.85, 1.85]
        for v, nome in zip(vales, ["padrão A", "padrão B"]):
            p = Dot(centro+np.array([v*1.72, energia(v)*0.95, 0]), color=GREEN, radius=0.1)
            lab = Text(nome, font_size=30, color=GREEN).next_to(p, DOWN, buff=0.3)
            self.play(FadeIn(p), FadeIn(lab), run_time=1.1); self.wait(0.7)
        anot = Text("vales = memórias guardadas; descer = lembrar", font_size=25, color=GREY_B).move_to(UP*3.25)
        self.play(FadeIn(anot), run_time=0.9); self.wait(1.1)
        bola = Dot(centro+np.array([-0.55*1.72, energia(-0.55)*0.95+0.25, 0]), color=YELLOW, radius=0.15)
        blab = Text("padrão parcial", font_size=30, color=YELLOW).next_to(bola, UP, buff=0.3)
        self.play(FadeIn(bola), FadeIn(blab), run_time=1.2); self.wait(1.0)
        caminho = [centro+np.array([x*1.72, energia(x)*0.95+0.12, 0]) for x in np.linspace(-0.55,-1.85,24)]
        traj = VMobject(color=YELLOW, stroke_width=4); traj.set_points_smoothly(caminho)
        self.play(Create(traj), bola.animate.move_to(caminho[-1]), FadeOut(blab), run_time=2.6, rate_func=smooth); self.wait(1.0)
        anot2 = Text("W guarda os padrões; s é o estado atual da rede", font_size=25, color=GREY_B).move_to(DOWN*2.0)
        self.play(FadeIn(anot2), run_time=0.9); self.wait(1.0)
        eq = MathTex(r"E=-\tfrac12\sum_{ij} w_{ij}s_i s_j,\qquad s\leftarrow\mathrm{sign}(Ws)", color=YELLOW).scale(0.95).to_edge(DOWN, buff=0.35)
        self.play(Write(eq), run_time=2.0); self.wait(2.2)
        n = nota("descer a energia completa a metade que faltava", GREEN)
        self.play(Succession(FadeOut(eq), FadeIn(n)), run_time=1.2); self.wait(2.4)
