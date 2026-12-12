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
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura).
    # Blocos irmãos do mesmo diagrama recebem o mesmo w/h nas chamadas.
    # texto centrado linha a linha dentro da caixa (feedback Pepper)
    rotulo = VGroup(*[Text(l, font_size=fs, color=WHITE) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
    largura = max(w, rotulo.width + 0.7)
    altura = max(h, rotulo.height + 0.36)
    caixa = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    return VGroup(caixa, rotulo).move_to(pos)


def tx(txt, pos, cor=WHITE, fs=32):
    return VGroup(*[Text(l, font_size=fs, color=cor) for l in txt.split("\n")]).arrange(DOWN, buff=0.09).move_to(pos)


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



class OPassoParaTras(Scene):
    def construct(self):
        abertura(self, "O passo para trás", Text("Reflexion: um laço sobre o laço", font_size=32, color=GREY_B))
        n = nota(self, None, "por dentro, o laço rapido de cada tentativa")
        interno = cx("laço ReAct", [0, 0.15, 0], BLUE, 2.7, 1.15, 28)
        nota_interno = tx("pensar, agir, observar", [0, -1.95, 0], GREY_B, 25)
        arco_in = Arc(radius=1.7, start_angle=0.4, angle=5.2, color=BLUE, stroke_width=5).move_to([0, 0.15, 0])
        self.play(FadeIn(interno), FadeIn(nota_interno), Create(arco_in), run_time=1.6)
        self.wait(1.4)
        self.play(Rotate(arco_in, angle=TAU, about_point=[0, 0.15, 0]), run_time=2.2)
        n = nota(self, n, "por fora, um laço lento sobre tentativas inteiras", YELLOW)
        ator = cx("ator", [-4.6, 1.9, 0], ORANGE, 2.9, 0.95)
        avaliador = cx("avaliador", [4.6, 1.9, 0], RED, 2.9, 0.95)
        reflexao = cx("reflexão", [0, -2.45, 0], GREEN, 2.9, 0.95)
        nota_ator = tx("tenta a tarefa", [-4.6, 2.85, 0], GREY_B, 25)
        nota_avaliador = tx("diz se deu certo", [4.6, 2.85, 0], GREY_B, 25)
        nota_reflexao = tx("lição p/ a próxima\ntentativa", [3.05, -2.45, 0], GREY_B, 23)
        arco_out = Arc(radius=3.1, start_angle=0.5, angle=5.3, color=YELLOW, stroke_width=4, stroke_opacity=0.55).move_to([0, 0.15, 0])
        arco_out.scale([1.35, 0.62, 1])  # nao cruza as caixas
        self.play(FadeOut(nota_interno), Create(arco_out), FadeIn(ator), FadeIn(avaliador), FadeIn(reflexao),
                  FadeIn(nota_ator), FadeIn(nota_avaliador), FadeIn(nota_reflexao), run_time=1.8)
        self.wait(1.2)
        for caixa, cor in [(ator, ORANGE), (avaliador, RED), (reflexao, GREEN)]:
            self.play(Indicate(caixa, color=cor, scale_factor=1.12), run_time=1.1)
            self.wait(0.7)
        pulso = ponto([-4.6, 1.25, 0], YELLOW, 0.11)  # borda da caixa, nao o texto
        self.play(FadeIn(pulso), run_time=0.4)
        for destino in ([4.6, 1.25, 0], [0, -3.1, 0], [-4.6, 1.25, 0]):
            self.play(pulso.animate.move_to(destino), run_time=1.3)
            self.wait(0.4)
        n = nota(self, n, "tentar, julgar, refletir: e tentar de novo", GREEN)
        self.wait(3.0)
