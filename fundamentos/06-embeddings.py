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


class Embeddings(Scene):
    def construct(self):
        abertura(self, "Embeddings", Text("significado como geometria", font_size=32, color=GREY_B))
        axes = Axes(x_range=[-4,4,1], y_range=[-3,3,1], x_length=8.2, y_length=5.4,
                    axis_config={"color": GREY_B}).shift(UP*0.35+LEFT*0.4)
        self.play(Create(axes), run_time=1.8)
        self.wait(0.8)
        # Posições iniciais "bagunçadas" determinísticas e afastadas:
        # o sorteio antigo fazia "mulher" e "gato" nascerem sobrepostos
        # (e "cachorro" cruzando o eixo). Cada rótulo nasce longe dos
        # vizinhos e dos eixos; depois tudo se organiza nos clusters.
        starts = {
            "rei": (-2.8,-1.9), "rainha": (1.0,0.55),
            "homem": (-3.1,0.5), "mulher": (0.45,-2.05),
            "gato": (-3.0,1.9), "cachorro": (-2.35,-0.7),
            "carro": (2.85,1.55), "ônibus": (-2.1,2.6),
        }
        # Direção do rótulo por palavra: sempre para FORA do paralelogramo,
        # nunca sobre as setas (rei/homem à esquerda, rainha/mulher à direita).
        # Paralelogramo deslocado à direita e ônibus/cachorro com rótulo
        # à esquerda: nenhum rótulo final cruza o eixo vertical.
        words = {
            "rei": (np.array([2.0,1.9]), YELLOW, LEFT), "rainha": (np.array([3.3,1.9]), YELLOW, RIGHT),
            "homem": (np.array([2.0,0.65]), BLUE, LEFT), "mulher": (np.array([3.3,0.65]), BLUE, RIGHT),
            "gato": (np.array([-2.5,-1.1]), GREEN, LEFT), "cachorro": (np.array([-1.5,-1.8]), GREEN, LEFT),
            "carro": (np.array([-2.4,1.7]), RED, LEFT), "ônibus": (np.array([-1.3,1.1]), RED, LEFT),
        }
        items = {}
        for w,(pos,color,direcao) in words.items():
            start = starts[w]
            dot = Dot(axes.c2p(*start), color=color, radius=0.09)
            label = Text(w, font_size=32, color=color).next_to(dot, direcao, buff=0.18)
            items[w] = (VGroup(dot,label), pos, color, direcao)
        self.play(LaggedStart(*[FadeIn(g) for g,_,_,_ in items.values()], lag_ratio=0.18), run_time=2.2)
        self.wait(1.0)
        anims = []
        for w,(g,pos,color,direcao) in items.items():
            target_dot = Dot(axes.c2p(*pos), color=color, radius=0.09)
            target_label = Text(w, font_size=32, color=color).next_to(target_dot, direcao, buff=0.18)
            anims.append(Transform(g, VGroup(target_dot, target_label)))
        self.play(*anims, run_time=4.5, rate_func=smooth)
        self.wait(1.5)
        def P(w): return axes.c2p(*words[w][0])
        # buff maior: setas nascem/morrem longe dos pontos e dos rótulos.
        arrows = VGroup(
            Arrow(P("homem"), P("rei"), color=YELLOW, buff=0.28, stroke_width=6),
            Arrow(P("mulher"), P("rainha"), color=YELLOW, buff=0.28, stroke_width=6),
            Arrow(P("homem"), P("mulher"), color=BLUE, buff=0.28, stroke_width=6),
            Arrow(P("rei"), P("rainha"), color=BLUE, buff=0.28, stroke_width=6),
        )
        eq = MathTex(r"\text{rei} - \text{homem} + \text{mulher} \approx \text{rainha}",
                     color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.35), run_time=3.2)
        self.wait(1.2)
        self.play(Write(eq)); self.wait(2.5)
        fecho = Text("direções no espaço viram relações de significado", font_size=34, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Transform(eq, fecho)); self.wait(3.0)
