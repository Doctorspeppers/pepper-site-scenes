from manim import *
import numpy as np

# Guardrail (ver scenes/GUIA-DE-CENAS.md): 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60

def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP*0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP*0.3), run_time=0.6)


class ARetaQueDecide(Scene):
    def construct(self):
        abertura(self, "A reta que decide",
                 MathTex(r"z = \mathbf{w}\cdot\mathbf{x} + b"))
        axes = Axes(x_range=[-4,4,1], y_range=[-3,3,1], x_length=9, y_length=5.4,
                    axis_config={"color": GREY_B}).shift(UP*0.35)
        rng = np.random.default_rng(7)
        blue = [Dot(axes.c2p(x,y), color=BLUE, radius=0.07) for x,y in rng.normal((-1.7,1.1),0.55,(14,2))]
        red = [Dot(axes.c2p(x,y), color=RED, radius=0.07) for x,y in rng.normal((1.7,-1.1),0.55,(14,2))]
        theta = ValueTracker(0.2); b = ValueTracker(0.0)
        def line_and_w():
            t, bb = theta.get_value(), b.get_value()
            w = np.array([np.cos(t), np.sin(t)])
            p0 = -bb*w; d = np.array([-w[1], w[0]])
            line = Line(axes.c2p(*(p0-4*d)), axes.c2p(*(p0+4*d)), color=YELLOW, stroke_width=5)
            arrow = Arrow(axes.c2p(*p0), axes.c2p(*(p0+1.4*w)), color=GREEN, buff=0, stroke_width=6)
            label = MathTex(r"\mathbf{w}", color=GREEN).next_to(arrow.get_end(), UR, buff=0.12)
            return VGroup(line, arrow, label)
        dyn = always_redraw(line_and_w)
        self.play(Create(axes), LaggedStart(*[FadeIn(d, scale=0.5) for d in blue+red], lag_ratio=0.08), run_time=2.5)
        self.wait(1.0)
        self.play(Create(dyn), run_time=1.5)
        self.wait(1.2)
        self.play(theta.animate.set_value(2.25), b.animate.set_value(0.15), run_time=6, rate_func=smooth)
        self.wait(1.0)
        ok = Text("z > 0  de um lado,  z < 0  do outro", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(ok)); self.wait(1.6)
        # Exemplo numérico: um ponto de cada lado, sinal de z decide a classe.
        exemplo = VGroup(
            MathTex(r"\mathbf{x}=(2,1):\ z>0\ \Rightarrow\ \text{vermelho}", color=RED),
            MathTex(r"\mathbf{x}=(-2,-1):\ z<0\ \Rightarrow\ \text{azul}", color=BLUE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).scale(0.85).to_corner(UL, buff=0.4)
        fundo = BackgroundRectangle(exemplo, color=BLACK, fill_opacity=0.75, buff=0.2)
        self.play(FadeIn(fundo), FadeIn(exemplo, shift=RIGHT*0.3), run_time=1.5)
        self.wait(3.0)
        fecho = Text("aprender = girar e deslizar essa reta", font_size=34, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Transform(ok, fecho)); self.wait(2.5)
