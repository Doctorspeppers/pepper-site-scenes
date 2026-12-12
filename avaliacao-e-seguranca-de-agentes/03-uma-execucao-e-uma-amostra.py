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



class UmaExecucaoEUmaAmostra(Scene):
    def construct(self):
        abertura(self, "Uma execução é uma amostra", Text("variância de agentes estocásticos", font_size=32, color=GREY_B))
        n = nota(self, None, "a mesma tarefa, executada várias vezes")
        alvo = VGroup(Circle(radius=0.45, color=GREEN, stroke_width=4), ponto([0,0,0], GREEN, 0.1)).move_to([5.05, 1.4, 0])
        rot_alvo = tx("alvo", [0, 0, 0], GREEN).next_to(alvo, RIGHT, buff=0.25)
        partida = ponto([-5.35, -1.2, 0], BLUE, 0.12)
        rot_partida = tx("partida", [-5.35, -1.95, 0], BLUE, 30)
        anot = tx("cada curva: uma execução", [-3.6, 2.85, 0], GREY_B, 25)
        self.play(FadeIn(alvo), FadeIn(rot_alvo), FadeIn(partida), FadeIn(rot_partida),
                  FadeIn(anot), run_time=1.1)
        self.wait(1.0)
        rng = np.random.default_rng(31)
        curvas = VGroup()
        for k in range(9):
            desvio = float(rng.normal(0, 0.85))
            pts = [[-5.35 + 1.73*i, -1.2 + 0.43*i + desvio*np.sin(i*0.9 + k), 0] for i in range(7)]
            pts[-1] = [5.05, 1.4 + desvio*1.5, 0]
            cor = GREEN if abs(desvio) < 0.45 else RED
            curvas.add(curva(pts, cor, 4, 0.75))
        for c in curvas:
            self.play(Create(c), run_time=0.85)
            self.wait(0.2)
        n = nota(self, n, "umas chegam, outras não: isso é a variância", YELLOW)
        anot_cores = tx("verde chega, vermelho erra", [3.1, -2.62, 0], GREY_B, 25)
        self.play(FadeIn(anot_cores), run_time=0.6)
        self.wait(1.4)
        media = curva([[-5.35 + 1.73*i, -1.2 + 0.43*i, 0] for i in range(7)], YELLOW, 9)
        rot_media = tx("média", [0.35, 1.72, 0], YELLOW, 32)
        fundo_media = SurroundingRectangle(rot_media, buff=0.14, color=BLACK,
                                           fill_color=BLACK, fill_opacity=0.82, stroke_width=0)
        self.play(Create(media), FadeIn(fundo_media), FadeIn(rot_media), run_time=1.5)
        self.wait(1.2)
        faixa = Polygon([-5.35, -1.7, 0], [5.05, 0.2, 0], [5.05, 2.6, 0], [-5.35, -0.7, 0],
                        color=YELLOW, fill_color=YELLOW, fill_opacity=0.10, stroke_width=2, stroke_opacity=0.5)
        rot_faixa = tx("dispersão", [-3.3, 1.78, 0], YELLOW, 30)
        fundo_faixa = SurroundingRectangle(rot_faixa, buff=0.14, color=BLACK,
                                           fill_color=BLACK, fill_opacity=0.82, stroke_width=0)
        self.play(FadeIn(faixa), FadeIn(fundo_faixa), FadeIn(rot_faixa), run_time=1.2)
        self.wait(1.4)
        n = nota(self, n, "reporte média e dispersão, nunca uma corrida só", GREEN)
        self.wait(3.0)
