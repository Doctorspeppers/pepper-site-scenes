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


class OProblemaXor(Scene):
    def construct(self):
        abertura(self, "O problema XOR")
        axes = Axes(x_range=[-0.4,1.4,0.5], y_range=[-0.4,1.4,0.5], x_length=5.8, y_length=5.0,
                    axis_config={"color": GREY_B}).shift(UP*0.3+LEFT*2.2)
        pts = [((0,0),RED),((1,1),RED),((0,1),BLUE),((1,0),BLUE)]
        dots = VGroup(*[Dot(axes.c2p(*p), color=c, radius=0.13) for p,c in pts])
        labels = VGroup(*[Text(f"{p}", font_size=26).next_to(axes.c2p(*p), UR, buff=0.12) for p,_ in pts])
        self.play(Create(axes), FadeIn(dots), FadeIn(labels), run_time=2.0)
        self.wait(1.2)
        for a,b in [((-0.3,0.5),(1.3,0.5)), ((0.5,-0.3),(0.5,1.3)), ((-0.3,1.3),(1.3,-0.3))]:
            line = Line(axes.c2p(*a), axes.c2p(*b), color=YELLOW, stroke_width=5)
            cross = Text("✗", color=RED, font_size=54).move_to(axes.c2p(0.5,0.5))
            self.play(Create(line), run_time=1.2); self.wait(0.5); self.play(FadeIn(cross, scale=1.6), run_time=0.6)
            self.wait(0.6); self.play(FadeOut(line), FadeOut(cross), run_time=0.6)
        msg = Text("nenhuma reta separa o XOR", font_size=34, color=RED).to_edge(DOWN, buff=0.35)
        self.play(Write(msg)); self.wait(1.8)
        boundary = VMobject(color=GREEN, stroke_width=6)
        boundary.set_points_as_corners([axes.c2p(-0.3,0.15), axes.c2p(0.5,0.95), axes.c2p(1.3,0.15)])
        boundary2 = VMobject(color=GREEN, stroke_width=6)
        boundary2.set_points_as_corners([axes.c2p(-0.3,0.85), axes.c2p(0.5,0.05), axes.c2p(1.3,0.85)])
        side = VGroup(
            Text("camada oculta", font_size=36, color=GREEN),
            MathTex(r"h_1=\mathrm{ReLU}(x_1+x_2-\tfrac12)"),
            MathTex(r"h_2=\mathrm{ReLU}(-x_1-x_2+\tfrac32)"),
            Text("a reta dobra,\no espaço se abre", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT*3.9+UP*0.55)
        self.play(Transform(msg, Text("com ReLU, a fronteira dobra", font_size=34, color=GREEN).to_edge(DOWN, buff=0.35)),
                  Create(boundary), Create(boundary2), FadeIn(side, shift=LEFT), run_time=3)
        self.wait(2.0)
        # Destaca cada dobra: cada ReLU corta o plano uma vez.
        for fronteira, rotulo in [(boundary, "dobra 1: h1"), (boundary2, "dobra 2: h2")]:
            destaque = fronteira.copy().set_stroke(color=YELLOW, width=10)
            texto = Text(rotulo, font_size=32, color=YELLOW).next_to(side, DOWN, buff=0.4)
            self.play(Create(destaque), FadeIn(texto), run_time=1.2)
            self.wait(1.2)
            self.play(FadeOut(destaque), FadeOut(texto), run_time=0.6)
        fecho = Text("duas dobras, quatro cantos separados", font_size=34, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Transform(msg, fecho)); self.wait(2.5)
