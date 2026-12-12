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



class RefinarAGrade(Scene):
    def construct(self):
        abertura(self, "Refinar a grade", Text("mais nós, curva mais fiel", font_size=32, color=GREY_B))
        centro = UP*0.6
        ax = eixos(centro=centro, w=10.5, h=4.2, xr=(-3,3), yr=(-2,2))
        alvo = curva(lambda x: np.sin(2.1*x)*np.exp(-0.18*x*x), -3, 3, centro=centro, sx=1.68, sy=1.35, cor=GREY_B)
        alab = Text("curva-alvo", font_size=30, color=GREY_B).move_to(centro+LEFT*4.2+UP*1.75)
        self.play(Create(ax), Create(alvo), FadeIn(alab), run_time=2.0); self.wait(1.0)
        def aprox(nos):
            xs = np.linspace(-3,3,nos); ys = np.sin(2.1*xs)*np.exp(-0.18*xs*xs)
            return curva(lambda x: float(np.interp(x, xs, ys)), -3, 3, centro=centro, sx=1.68, sy=1.35, cor=GREEN)
        def nos_pts(nos):
            xs = np.linspace(-3,3,nos)
            return VGroup(*[Dot(centro+np.array([x*1.68, np.sin(2.1*x)*np.exp(-0.18*x*x)*1.35, 0]), color=YELLOW, radius=0.06) for x in xs])
        cur = aprox(5); pts = nos_pts(5)
        n = nota("grade grossa: 5 nós, erro grande", RED)
        anot_no = Text("nó = ponto onde a curva pode dobrar", font_size=25, color=GREY_B).move_to(UP*3.2)
        self.play(Create(cur), FadeIn(pts), FadeIn(n), FadeIn(anot_no), run_time=1.8); self.wait(1.8)
        for nos, txt, cor in [(9,"9 nós: o erro cai",YELLOW),(17,"17 nós: quase colada no alvo",GREEN),(33,"33 nós: detalhe fino, custo maior",GREEN)]:
            nova = aprox(nos); novos = nos_pts(nos)
            n_new = nota(txt, cor)
            self.play(Transform(cur, nova), Transform(pts, novos), FadeOut(n), run_time=1.6)
            self.play(FadeIn(n_new), run_time=0.7); n = n_new; self.wait(1.4)
        eq = MathTex(r"\text{erro}\ \sim\ G^{-k}\quad (G=\text{nós da grade})", color=YELLOW).to_edge(DOWN, buff=0.35)
        anot_new = Text("k: suavidade da curva", font_size=25, color=GREY_B).move_to(UP*3.2)
        self.play(FadeOut(n), FadeIn(eq), FadeOut(anot_no), FadeIn(anot_new), run_time=1.2); n = eq; anot_no = anot_new; self.wait(2.4)
        n2 = nota("refinar a grade é o botão de resolução da KAN", GREEN)
        self.play(FadeOut(n), run_time=0.6)
        self.play(FadeIn(n2), Indicate(cur, color=YELLOW), run_time=1.4); n = n2; self.wait(2.0)
