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



class DemonstradoVsPrometido(Scene):
    def construct(self):
        abertura(self, "Demonstrado vs. prometido", Text("o que o JEPA já mostrou — e o que falta", font_size=32, color=GREY_B))
        fulcro = Triangle(color=GREY_B, fill_color=GREY_B, fill_opacity=0.5).scale(0.55).move_to(DOWN*1.35)
        barra_bal = Line(LEFT*4.6+UP*1.15, RIGHT*4.6+UP*0.55, color=GREY_B, stroke_width=6)
        self.play(Create(barra_bal), FadeIn(fulcro), run_time=1.6); self.wait(0.8)
        w_bal = max(Text(s, font_size=30).width for s in ("representação\nforte", "planejamento\ncurto", "mundo físico\ncompleto", "raciocínio\ngeral")) + 0.7
        esq = VGroup(caixa("representação\nforte", GREEN, w=w_bal, h=0.95, size=27), caixa("planejamento\ncurto", GREEN, w=w_bal, h=0.95, size=27)).arrange(DOWN, buff=0.3).move_to(LEFT*3.7+UP*2.42)
        dir_ = VGroup(caixa("mundo físico\ncompleto", YELLOW, w=w_bal, h=0.95, size=27), caixa("raciocínio\ngeral", YELLOW, w=w_bal, h=0.95, size=27)).arrange(DOWN, buff=0.3).move_to(RIGHT*3.7+UP*2.12)
        le = Text("demonstrado", font_size=32, color=GREEN).move_to(LEFT*3.7+UP*0.55)
        ld = Text("prometido", font_size=32, color=YELLOW).move_to(RIGHT*3.7+UP*0.05)
        anot_dem = Text("o lado demonstrado\npesa mais, por ora", font_size=25, color=GREY_B).move_to(LEFT*3.7+DOWN*1.0)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN*0.2) for c in esq], lag_ratio=0.2), FadeIn(le), FadeIn(anot_dem), run_time=2.0); self.wait(1.2)
        anot_prom = Text("ainda é promessa,\nnão resultado", font_size=25, color=GREY_B).move_to(RIGHT*3.7+DOWN*1.0)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN*0.2) for c in dir_], lag_ratio=0.2), FadeIn(ld), FadeIn(anot_prom), run_time=2.0); self.wait(1.4)
        n = nota("o programa completo de LeCun segue em aberto")
        self.play(FadeIn(n), run_time=0.9); self.wait(2.0)
        mem = caixa("memória?", RED, w=2.6, h=0.95, size=34).move_to(DOWN*2.35)
        self.play(FadeOut(n), FadeIn(mem, scale=1.15), run_time=1.4); self.wait(1.2)
        n2 = nota("falta lembrar durante o uso — próximo post", RED)
        self.play(FadeOut(mem), FadeIn(n2), run_time=1.2); mem = n2; self.wait(5.6)
