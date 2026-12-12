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


class Ativacoes(Scene):
    def construct(self):
        abertura(self, "Funções de ativação", Text("e suas derivadas", font_size=32, color=GREY_B))
        funcs = [
            ("degrau", lambda x: 1.0 if x >= 0 else 0.0, lambda x: 0.0),
            ("sigmoide", lambda x: 1/(1+np.exp(-x)), lambda x: (lambda s: s*(1-s))(1/(1+np.exp(-x)))),
            ("tanh", lambda x: np.tanh(x), lambda x: 1-np.tanh(x)**2),
            ("ReLU", lambda x: max(0.0, x), lambda x: 1.0 if x > 0 else 0.0),
        ]
        groups = VGroup()
        for name,f,df in funcs:
            ax = Axes(x_range=[-3,3,1], y_range=[-1.2,1.6,1], x_length=2.9, y_length=2.7,
                      axis_config={"color": GREY_B, "include_ticks": False})
            if name == "degrau":
                graph = VGroup(ax.plot(lambda x: 0.0, x_range=[-3,0], color=BLUE),
                               ax.plot(lambda x: 1.0, x_range=[0,3], color=BLUE))
                dgraph = ax.plot(lambda x: 0.0, x_range=[-3,3], color=YELLOW)
            elif name == "ReLU":
                graph = ax.plot(lambda x: max(0.0,x), x_range=[-3,1.5], color=BLUE)
                dgraph = VGroup(ax.plot(lambda x: 0.0, x_range=[-3,0], color=YELLOW),
                                ax.plot(lambda x: 1.0, x_range=[0,3], color=YELLOW))
            else:
                graph = ax.plot(f, x_range=[-3,3], color=BLUE)
                dgraph = ax.plot(df, x_range=[-3,3], color=YELLOW)
            label = Text(name, font_size=32).next_to(ax, DOWN, buff=0.18)
            groups.add(VGroup(ax, graph, dgraph, label))
        groups.arrange(RIGHT, buff=0.45).shift(UP*0.55)
        self.play(LaggedStart(*[FadeIn(g, shift=UP) for g in groups], lag_ratio=0.25), run_time=3.2)
        self.wait(1.0)
        legend = VGroup(
            VGroup(Line(LEFT*0.3, RIGHT*0.3, color=BLUE, stroke_width=6), Text("função", font_size=30)).arrange(RIGHT, buff=0.2),
            VGroup(Line(LEFT*0.3, RIGHT*0.3, color=YELLOW, stroke_width=6), Text("derivada", font_size=30)).arrange(RIGHT, buff=0.2),
        ).arrange(RIGHT, buff=0.8).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(legend)); self.wait(1.0)
        # Passa por cada função: a derivada (amarelo) é o que o gradiente enxerga.
        for grupo, nome in zip(groups, ["degrau", "sigmoide", "tanh", "ReLU"]):
            caixa = SurroundingRectangle(grupo, color=YELLOW, buff=0.12)
            self.play(Create(caixa), run_time=0.7)
            self.wait(1.4)
            self.play(FadeOut(caixa), run_time=0.4)
        note = Text("sem derivada, sem aprendizado: o degrau trava o gradiente", font_size=32, color=YELLOW).next_to(legend, UP, buff=0.35)
        self.play(Write(note)); self.wait(2.2)
        fecho = Text("ativação é onde a rede ganha o direito de dobrar o espaço", font_size=32, color=GREEN).next_to(legend, UP, buff=0.35)
        self.play(Transform(note, fecho)); self.wait(2.8)
