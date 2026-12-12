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



class VME_C(Scene):
    def construct(self):
        abertura(self, "V, M e C", Text("Ha & Schmidhuber, 2018: visão, memória, controle", font_size=32, color=GREY_B))
        frame = grade(6, 6, cel=0.36, cor=BLUE, centro=LEFT*5.1+UP*0.8, preenchidos=(7,8,13,20,27,28,35))
        flab = Text("frame 64×64", font_size=30, color=BLUE).next_to(frame, UP, buff=0.3)
        self.play(FadeIn(frame), FadeIn(flab), run_time=1.6); self.wait(0.9)
        w_vc = max(Text(s, font_size=30).width for s in ("V\nvisão", "C\ncontrole")) + 0.7
        vbox = caixa("V\nvisão", BLUE, w=w_vc, h=1.3).move_to(LEFT*2.6+UP*0.8)
        anot_v = Text("comprime o frame\nnum código z", font_size=25, color=GREY_B).move_to(LEFT*2.75+DOWN*0.7)
        self.play(Create(seta(frame.get_right(), vbox.get_left(), BLUE)), FadeIn(vbox), FadeIn(anot_v), run_time=1.4); self.wait(0.9)
        ax = eixos(centro=RIGHT*0.6+UP*0.8, w=3.0, h=3.0, xr=(-2,2), yr=(-2,2))
        z = Dot(RIGHT*0.1+UP*1.3, color=YELLOW, radius=0.1)
        zlab = MathTex(r"z_t", color=YELLOW).next_to(z, UP, buff=0.2)
        self.play(Create(seta(vbox.get_right(), RIGHT*-1.2+UP*0.8, YELLOW)), Create(ax), FadeIn(z), FadeIn(zlab), run_time=1.8); self.wait(1.0)
        traj = VGroup(*[seta(RIGHT*(0.1+i*0.55)+UP*(1.3-0.28*i), RIGHT*(0.55+i*0.55)+UP*(1.08-0.28*i), GREEN) for i in range(3)])
        mlab = Text("M: LSTM prevê o próximo z", font_size=30, color=GREEN).move_to(RIGHT*1.05+DOWN*1.5)
        self.play(LaggedStart(*[Create(s) for s in traj], lag_ratio=0.25), FadeIn(mlab), run_time=2.2); self.wait(1.2)
        cbox = caixa("C\ncontrole", RED, w=w_vc, h=1.3).move_to(RIGHT*4.6+UP*0.8)
        anot_c = Text("escolhe a ação", font_size=25, color=GREY_B).move_to(RIGHT*4.6+DOWN*0.55)
        self.play(Create(seta(RIGHT*2.3+UP*0.8, cbox.get_left(), RED)), FadeIn(cbox), FadeIn(anot_c), run_time=1.4); self.wait(0.9)
        eq = MathTex(r"a_t = W[z_t, h_t] + b", color=YELLOW).scale(1.15).to_edge(DOWN, buff=0.4)
        anot_h = Text("h: memória do M · a: ação", font_size=25, color=GREY_B).move_to(DOWN*2.7)
        self.play(Write(eq), FadeIn(anot_h), run_time=1.6); self.wait(2.0)
        n = nota("o controlador é só uma reta — a inteligência está no sonho", GREEN)
        self.play(FadeOut(eq), FadeIn(n), run_time=1.2); eq = n; self.wait(2.4)
