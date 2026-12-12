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



class CamadasDePermissao(Scene):
    def construct(self):
        abertura(self, "Camadas de permissão", Text("menor privilégio, portão para o resto", font_size=32, color=GREY_B))
        n = nota(self, None, "o agente vive dentro de círculos de permissão")
        centro = [-1.4, 0.35, 0]
        circulos = VGroup(*[Circle(radius=r, color=c, stroke_width=4, stroke_opacity=0.8).move_to(centro)
                            for r, c in [(1.2, BLUE), (1.9, GREEN), (2.6, ORANGE)]])
        agente = cx("agente", centro, BLUE, 1.7, 0.8, 29)
        self.play(Create(circulos), FadeIn(agente), run_time=1.8)
        rotulos = [tx("sandbox", [-1.4, 2.0, 0], GREEN, 28),
                   tx("escrita pede aprovação", [-1.4, -2.62, 0], ORANGE, 28)]
        anot_sandbox = tx("ambiente isolado", [-4.75, 2.7, 0], GREY_B, 25)
        anot_dentro = tx("dentro: lê sem pedir", [4.6, 2.65, 0], GREY_B, 25)
        self.play(FadeIn(rotulos[0]), FadeIn(rotulos[1]),
                  FadeIn(anot_sandbox), FadeIn(anot_dentro), run_time=0.9)
        self.wait(1.4)
        n = nota(self, n, "leitura atravessa livremente", GREEN)
        leitura = ponto(centro, GREEN, 0.13)
        rot_leitura = tx("ler arquivo", [4.6, 1.9, 0], GREEN, 30)
        self.play(FadeIn(leitura), FadeIn(rot_leitura), run_time=0.7)
        self.play(leitura.animate.move_to([3.2, 1.9, 0]), run_time=1.8)
        self.play(Indicate(rot_leitura, color=GREEN), run_time=0.9)
        self.wait(1.0)
        n = nota(self, n, "ação destrutiva para no portão de aprovação", RED)
        destrutiva = ponto(centro, RED, 0.13)
        rot_dest = tx("apagar dados", [4.6, -0.6, 0], RED, 30)
        portao = VGroup(linha([1.2, -1.35, 0], [1.2, 0.15, 0], RED, 8),
                        tx("portão", [1.2, 0.55, 0], RED, 28))
        self.play(FadeIn(destrutiva), FadeIn(rot_dest), FadeIn(portao), run_time=0.9)
        self.play(destrutiva.animate.move_to([0.8, -0.6, 0]), run_time=1.5)
        self.play(Indicate(portao, color=RED, scale_factor=1.12), run_time=1.0)
        self.wait(1.2)
        registro = cx("tudo fica registrado", [4.3, -2.1, 0], YELLOW, 4.2, 0.85, 29)
        self.play(FadeIn(registro, shift=UP*0.3), run_time=0.9)
        n = nota(self, n, "menor privilégio: poder só onde é preciso", YELLOW)
        self.wait(3.0)
