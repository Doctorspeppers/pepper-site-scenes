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



class OCerebroNoPote(Scene):
    def construct(self):
        abertura(self, "O cérebro no pote", Text("pensar não é agir", font_size=32, color=GREY_B))
        n = nota(self, None, "um modelo brilhante, mas desconectado do mundo")
        cerebro = VGroup(Circle(radius=1.0, color=BLUE, stroke_width=5, fill_color=BLUE, fill_opacity=0.15),
                         ponto([0, 0.2, 0], BLUE_B, 0.16), ponto([-0.4, -0.3, 0], BLUE_B, 0.12),
                         ponto([0.45, -0.35, 0], BLUE_B, 0.12)).move_to([0, 0.35, 0])
        rot = tx("modelo", [0, 1.85, 0], BLUE, 34)
        self.play(FadeIn(cerebro, scale=0.8), FadeIn(rot), run_time=1.3)
        self.wait(1.6)
        destinos = [("arquivos", [-4.9, 1.9, 0], GREEN, "ler e gravar"),
                    ("rede", [4.9, 1.9, 0], ORANGE, "buscar fora"),
                    ("ferramentas", [-4.9, -1.7, 0], YELLOW, "executar ações"),
                    ("terminal", [4.9, -1.7, 0], RED, "rodar comandos")]
        w_destinos = max(3.0, max(Text(d[0], font_size=30).width for d in destinos) + 0.7)
        n = nota(self, n, "cabos se ligam, um a um, ao ambiente")
        for nome, pos, cor, papel in destinos:
            caixa_dest = cx(nome, pos, cor, w_destinos, 0.95, 30)
            direcao = np.array(pos, dtype=float) - np.array([0, 0.35, 0])
            direcao = direcao / np.linalg.norm(direcao)
            inicio = np.array([0, 0.35, 0]) + direcao * 1.1
            fim = np.array(pos, dtype=float) - direcao * 1.65
            cabo = linha(inicio, fim, cor, 5)
            anot = tx(papel, [pos[0], pos[1] - 0.78, 0], GREY_B, 25)
            self.play(Create(cabo), FadeIn(caixa_dest, shift=UP*0.25), FadeIn(anot), run_time=1.25)
            self.play(Indicate(cerebro, color=cor, scale_factor=1.07), run_time=0.8)
            self.wait(0.55)
        n = nota(self, n, "conectado, o sistema acorda: percebe e age", GREEN)
        self.play(cerebro.animate.scale(1.18), run_time=1.2)
        self.play(cerebro.animate.scale(1 / 1.18), run_time=1.0)
        self.wait(2.6)
