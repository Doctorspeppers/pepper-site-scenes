"""Cena da serie Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def cx(txt, pos, cor=BLUE, w=2.6, h=0.95, fs=30):
    rotulo = Text(txt, font_size=fs, color=WHITE)
    # margem interna minima: 0.35 por lado (largura) e 0.18 por lado (altura)
    largura = max(w, rotulo.width + 0.7)
    altura = max(h, rotulo.height + 0.36)
    caixa = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    return VGroup(caixa, rotulo).move_to(pos)


def tx(txt, pos, cor=WHITE, fs=32):
    return Text(txt, font_size=fs, color=cor).move_to(pos)


def linha(a, b, cor=GREY_B, w=4, op=1.0):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float),
                color=cor, stroke_width=w, stroke_opacity=op)


def seta(a, b, cor=GREY_B, w=5):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float),
                 color=cor, buff=0.05, stroke_width=w,
                 max_tip_length_to_length_ratio=0.18)


def ponto(pos, cor=YELLOW, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)


def curva(pts, cor=BLUE, w=5, op=1.0):
    c = VMobject(color=cor, stroke_width=w, stroke_opacity=op)
    c.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    return c


def nota(scene, atual, txt, cor=GREY_B):
    nova = Text(txt, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if atual is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(atual, shift=DOWN * 0.15),
                   FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova



class DebateEPersuasao(Scene):
    def construct(self):
        abertura(self, "Debate e persuasão", Text("convergência não é verdade", font_size=32, color=GREY_B))
        n = nota(self, None, "opiniões se atraem quando os agentes debatem")
        alvo = VGroup(Circle(radius=0.45, color=GREEN, stroke_width=4), ponto([0,0,0], GREEN, 0.1)).move_to([4.9, 1.7, 0])
        rot_alvo = tx("verdade", [4.9, 2.55, 0], GREEN)
        rng = np.random.default_rng(7)
        iniciais = [[float(x), float(y), 0] for x, y in rng.normal((-2.6, 0.3), (1.15, 0.85), (11, 2))]
        opinioes = VGroup(*[ponto(p, BLUE, 0.11) for p in iniciais])
        confiante = ponto([-4.9, -1.7, 0], RED, 0.2)
        rot_conf = tx("confiante e errado", [-4.9, -2.45, 0], RED, 30)
        self.play(FadeIn(alvo), FadeIn(rot_alvo), run_time=0.9)
        anot = tx("cada ponto: a opinião de um agente", [-3.4, 2.85, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(o, scale=0.6) for o in opinioes], lag_ratio=0.12),
                  FadeIn(anot), run_time=1.6)
        self.wait(1.2)
        self.play(FadeIn(confiante, scale=1.6), FadeIn(rot_conf), run_time=1.0)
        self.wait(1.4)
        centro0 = np.mean(np.array(iniciais), axis=0)
        massa = VGroup(linha(centro0 + [-0.3,0,0], centro0 + [0.3,0,0], YELLOW, 5),
                       linha(centro0 + [0,-0.3,0], centro0 + [0,0.3,0], YELLOW, 5))
        rot_massa = tx("centro do grupo", [centro0[0] - 1.66, centro0[1] + 0.96, 0], YELLOW, 30)
        self.play(FadeIn(massa), FadeIn(rot_massa), run_time=0.9)
        self.wait(1.2)
        n = nota(self, n, "o confiante puxa o grupo para longe do alvo", RED)
        destinos = [[-4.9 + float(dx), -1.7 + float(dy), 0]
                    for dx, dy in rng.normal((0.55, 0.45), (0.55, 0.4), (11, 2))]
        centro1 = np.mean(np.array(destinos), axis=0)
        self.play(*[o.animate.move_to(d) for o, d in zip(opinioes, destinos)],
                  massa.animate.move_to(centro1), FadeOut(rot_massa), run_time=3.2)
        self.wait(1.2)
        distancia = DashedLine(centro1, [4.9, 1.7, 0], color=RED, stroke_width=4)
        anot_dist = tx("distância até a verdade", [0.6, -0.7, 0], GREY_B, 25)
        self.play(Create(distancia), Indicate(alvo, color=GREEN), FadeIn(anot_dist), run_time=1.4)
        n = nota(self, n, "consenso rápido pode ser só persuasão bem-sucedida", YELLOW)
        self.wait(3.0)
