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



class OEnxameEoFeromonio(Scene):
    def construct(self):
        abertura(self, "O enxame e o feromônio", Text("coordenação pelo ambiente", font_size=32, color=GREY_B))
        n = nota(self, None, "ninguém manda: cada um deixa um rastro")
        ninho = cx("ninho", [-5.3, -1.9, 0], BLUE, 2.2, 0.85, 30)
        comida = VGroup(Circle(radius=0.42, color=GREEN, stroke_width=4), ponto([0,0,0], GREEN, 0.1)).move_to([5.3, 1.9, 0])
        rot_comida = tx("objetivo", [5.3, 2.75, 0], GREEN)
        self.play(FadeIn(ninho), FadeIn(comida), FadeIn(rot_comida), run_time=1.1)
        self.wait(1.0)
        rng = np.random.default_rng(23)
        trilhas = VGroup(); agentes = VGroup()
        for _ in range(16):
            meio = [float(rng.uniform(-3.2, 3.2)), float(rng.uniform(-1.9, 1.9)), 0]
            trilhas.add(curva([[-4.4, -1.7, 0], meio, [4.8, 1.7, 0]], GREY_B, 2, 0.28))
            agentes.add(ponto(meio, BLUE_B, 0.07))
        self.play(LaggedStart(*[Create(t) for t in trilhas], lag_ratio=0.12), run_time=3.0)
        anot = tx("cada ponto: um agente explorando", [0, 2.95, 0], GREY_B, 25)
        self.play(FadeIn(agentes), FadeIn(anot), run_time=0.8)
        self.wait(1.4)
        n = nota(self, n, "rastros reforçados atraem os próximos agentes")
        caminho = curva([[-4.4, -1.7, 0], [-2.2, -0.9, 0], [0, 0.1, 0], [2.4, 0.95, 0], [4.8, 1.7, 0]], YELLOW, 5, 0.35)
        self.play(Create(caminho), run_time=1.6)
        caminho_forte = curva([[-4.4, -1.7, 0], [-2.2, -0.9, 0], [0, 0.1, 0], [2.4, 0.95, 0], [4.8, 1.7, 0]], YELLOW, 11, 1.0)
        anot_rastro = tx("o rastro é a memória do enxame", [0, -2.85, 0], GREY_B, 25)
        self.play(Transform(caminho, caminho_forte), trilhas.animate.set_stroke(opacity=0.1),
                  FadeIn(anot_rastro), run_time=2.2)
        seguidores = VGroup(*[ponto(p, YELLOW, 0.1) for p in
                              ([-3.4,-1.35,0], [-1.2,-0.4,0], [1.2,0.55,0], [3.6,1.35,0])])
        self.play(LaggedStart(*[FadeIn(s, scale=1.5) for s in seguidores], lag_ratio=0.3), run_time=1.6)
        self.wait(1.2)
        n = nota(self, n, "o caminho emerge do ambiente, sem orquestrador", GREEN)
        self.wait(3.0)
