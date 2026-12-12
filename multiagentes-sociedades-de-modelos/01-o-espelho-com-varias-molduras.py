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



class OEspelhoComVariasMolduras(Scene):
    def construct(self):
        abertura(self, "O espelho com várias molduras", Text("cópias não geram independência", font_size=32, color=GREY_B))
        n = nota(self, None, "cinco agentes, um só modelo por trás")
        posicoes = [[0, 0.5, 0], [-4.3, 1.8, 0], [4.3, 1.8, 0], [-4.3, -1.5, 0], [4.3, -1.5, 0]]
        agentes = VGroup(); cegos = VGroup()
        for p in posicoes:
            agentes.add(VGroup(Circle(radius=0.85, color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.12),
                               ponto([0, 0.15, 0], BLUE_B, 0.13)).move_to(p))
            cegos.add(ponto([p[0] + 0.55, p[1] + 0.55, 0], RED, 0.16))
        anot = tx("cada círculo: uma cópia do mesmo modelo", [0, -2.88, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(a, scale=0.7) for a in agentes], lag_ratio=0.25),
                  FadeIn(anot), run_time=2.2)
        self.wait(1.2)
        n = nota(self, n, "todos têm o ponto cego exatamente no mesmo lugar", RED)
        self.play(LaggedStart(*[FadeIn(c, scale=1.8) for c in cegos], lag_ratio=0.2), run_time=1.6)
        rot = tx("mesmo ponto cego", [0, 2.85, 0], RED)
        self.play(FadeIn(rot), run_time=0.7)
        self.wait(2.0)
        n = nota(self, n, "diversidade de verdade: cegueiras em lugares diferentes", GREEN)
        angulos = [0.8, 2.2, 3.6, 5.0, 6.1]
        destinos = [[p[0] + 0.78*np.cos(a), p[1] + 0.78*np.sin(a), 0] for p, a in zip(posicoes, angulos)]
        self.play(FadeOut(rot),
                  *[c.animate.move_to(d) for c, d in zip(cegos, destinos)], run_time=2.0)
        coberturas = VGroup(*[Circle(radius=1.05, color=GREEN, stroke_width=3, stroke_opacity=0.6).move_to(p)
                              for p in posicoes])
        anot_cob = tx("anel verde: a cobertura de cada um", [0, 2.9, 0], GREY_B, 25)
        self.play(Create(coberturas), FadeIn(anot_cob), run_time=1.6)
        self.wait(1.4)
        n = nota(self, n, "um enxerga onde o outro não vê: aí a sociedade ajuda", YELLOW)
        self.wait(3.0)
