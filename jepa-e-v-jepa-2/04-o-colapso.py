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



class OColapso(Scene):
    def construct(self):
        abertura(self, "O colapso", Text("a trapaça perfeita: tudo vira o mesmo ponto", font_size=32, color=GREY_B))
        centros = [LEFT*3.6+UP*1.3, RIGHT*0.2+UP*1.9, RIGHT*3.6+UP*1.0, LEFT*1.8+DOWN*0.9, RIGHT*2.2+DOWN*0.8]
        cores = [BLUE, TEAL, GREEN, YELLOW, RED]
        nuvens = VGroup(*[nuvem(c, n=14, esp=0.32, cor=cores[i], seed=20+i) for i,c in enumerate(centros)])
        tit = Text("imagens distintas no espaço latente", font_size=32, color=GREY_B).move_to(UP*3.1)
        self.play(FadeIn(tit), LaggedStart(*[FadeIn(nv) for nv in nuvens], lag_ratio=0.15), run_time=2.2); self.wait(1.2)
        n = nota("se o codificador ignora a entrada..."); self.play(FadeIn(n), run_time=0.8); self.wait(1.4)
        centro = Dot(UP*0.45, color=WHITE, radius=0.14)
        self.play(*[nv.animate.move_to(UP*0.45).scale(0.12) for nv in nuvens], run_time=2.6, rate_func=smooth)
        n_new = nota("tudo num ponto: perda zero, representação inútil", RED)
        self.play(FadeIn(centro), FadeOut(n), FadeIn(n_new), run_time=1.4); n = n_new; self.wait(2.0)
        ex = MathTex(r"(1,0),\ (0,1),\ (-1,0)\ \to\ (0,0),\quad \mathcal{L}=0", color=YELLOW).move_to(DOWN*1.85)
        self.play(Write(ex), run_time=1.8); self.wait(2.0)
        w_def = max(Text(s, font_size=30).width for s in ("stop-gradient", "EMA do alvo", "variância")) + 0.7
        defesas = VGroup(caixa("stop-gradient", GREEN, w=w_def, h=0.85), caixa("EMA do alvo", TEAL, w=w_def, h=0.85), caixa("variância", BLUE, w=w_def, h=0.85)).arrange(RIGHT, buff=0.45).move_to(UP*1.95)
        anot_sg = Text("não deixa gradiente\npassar pelo alvo", font_size=25, color=GREY_B).move_to(np.array([defesas[0].get_x(), 1.05, 0]))
        anot_ema = Text("alvo: média móvel\ndos pesos", font_size=25, color=GREY_B).move_to(np.array([defesas[1].get_x(), 1.05, 0]))
        anot_var = Text("força dimensões\na variarem", font_size=25, color=GREY_B).move_to(np.array([defesas[2].get_x(), 1.05, 0]))
        self.play(FadeOut(tit), LaggedStart(*[FadeIn(d, shift=DOWN*0.2) for d in defesas], lag_ratio=0.2), FadeIn(anot_sg), FadeIn(anot_ema), FadeIn(anot_var), run_time=2.0); self.wait(1.8)
        self.play(*[nuvens[i].animate.move_to(centros[i]).scale(8.0) for i in range(5)], FadeOut(centro), FadeOut(defesas), FadeOut(anot_sg), FadeOut(anot_ema), FadeOut(anot_var), run_time=2.4, rate_func=smooth); self.wait(1.0)
        n2 = nota("as defesas seguram a nuvem espalhada", GREEN)
        self.play(FadeOut(ex), FadeOut(n), run_time=0.6)
        self.play(FadeIn(n2), run_time=0.8); n = n2; self.wait(2.4)
