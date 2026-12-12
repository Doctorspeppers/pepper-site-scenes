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


class Backpropagation(Scene):
    def construct(self):
        abertura(self, "Backpropagation", Text("o erro volta", font_size=32, color=GREY_B))
        layers_x = [-4.2, 0.0, 4.2]
        # Rede deslocada para cima: a faixa inferior (y < -3.0) fica
        # reservada só para a legenda final, sem cobrir o rótulo "oculta".
        layers_y = [[1.75,-0.85],[2.25,0.35,-1.65],[0.15]]
        nodes = []
        for x, ys in zip(layers_x, layers_y):
            col = [Circle(radius=0.42, color=WHITE, fill_color=BLUE_E, fill_opacity=0.9).move_to([x,y,0]) for y in ys]
            nodes.append(col)
        edges = VGroup(); pairs = []
        for li in range(2):
            for a in nodes[li]:
                for b in nodes[li+1]:
                    edges.add(Line(a.get_center(), b.get_center(), color=GREY_B, stroke_width=3))
                    pairs.append((a,b))
        # Rótulos das camadas abaixo dos nós extremos: longe do topo e das arestas.
        labels = VGroup(Text("entrada", font_size=30).move_to([-4.2,-1.9,0]),
                        Text("oculta", font_size=30).move_to([0,-2.5,0]),
                        Text("saída", font_size=30).move_to([4.2,-0.8,0]))
        self.play(Create(edges), LaggedStart(*[FadeIn(n) for col in nodes for n in col], lag_ratio=0.1), FadeIn(labels), run_time=2.2)
        self.wait(1.0)
        fwd = Text("forward: valores fluem →", font_size=34, color=BLUE).to_edge(UP, buff=0.4)
        self.play(Write(fwd))
        dots = VGroup(*[Dot(a.get_center(), color=BLUE, radius=0.1) for a,b in pairs])
        self.play(LaggedStart(*[d.animate.move_to(b.get_center()) for d,(a,b) in zip(dots,pairs)], lag_ratio=0.12), run_time=4.0)
        self.wait(1.0)
        self.play(FadeOut(dots))
        bwd = Text("backward: δ volta ←  (regra da cadeia)", font_size=34, color=RED).to_edge(UP, buff=0.4)
        self.play(Transform(fwd, bwd))
        dots2 = VGroup(*[Dot(b.get_center(), color=RED, radius=0.1) for a,b in pairs])
        self.play(LaggedStart(*[d.animate.move_to(a.get_center()) for d,(a,b) in zip(dots2,pairs)], lag_ratio=0.12), run_time=4.0)
        self.wait(1.0)
        self.play(FadeOut(dots2), FadeOut(fwd))
        eq = MathTex(r"\delta^{(l)} = \left(W^{(l+1)\top}\delta^{(l+1)}\right)\odot \sigma'(z^{(l)})",
                     color=RED).to_edge(UP, buff=0.4)
        self.play(Write(eq)); self.wait(2.5)
        update = MathTex(r"W \leftarrow W - \eta\,\delta\,a^{\top}", color=GREEN).to_edge(UP, buff=0.4)
        self.play(Transform(eq, update)); self.wait(2.5)
        fecho = Text("forward calcula, backward culpa, update corrige", font_size=34, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(Write(fecho)); self.wait(2.8)
