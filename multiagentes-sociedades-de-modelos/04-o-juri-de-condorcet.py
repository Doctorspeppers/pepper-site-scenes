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



class OJuriDeCondorcet(Scene):
    def construct(self):
        abertura(self, "O júri de Condorcet", Text("a maioria ajuda, se houver independência", font_size=32, color=GREY_B))
        n = nota(self, None, "cada votante acerta com probabilidade p")
        eixo_x = seta([-4.6, -2.2, 0], [4.8, -2.2, 0], GREY_B)
        eixo_y = seta([-4.6, -2.2, 0], [-4.6, 2.7, 0], GREY_B)
        rot_x = tx("p de cada um", [3.6, -2.75, 0], GREY_B, 30)
        rot_y = tx("maioria acerta", [-4.6, 3.05, 0], GREY_B, 30)
        self.play(Create(eixo_x), Create(eixo_y), FadeIn(rot_x), FadeIn(rot_y), run_time=1.5)
        self.wait(1.0)
        def px(p): return -4.6 + 9.0 * p
        def py(q): return -2.2 + 4.5 * q
        diagonal = DashedLine([px(0), py(0), 0], [px(1), py(1), 0], color=GREY_B, stroke_width=3)
        rot_diag = tx("um votante só", [3.9, -0.35, 0], GREY_B, 28)
        self.play(Create(diagonal), FadeIn(rot_diag), run_time=1.3)
        self.wait(1.2)
        ps = np.linspace(0.02, 0.98, 25)
        qs = 1 / (1 + np.exp(-9 * (ps - 0.5)))
        curva_maioria = curva([[px(p), py(q), 0] for p, q in zip(ps, qs)], GREEN, 6)
        meio = DashedLine([px(0.5), py(0), 0], [px(0.5), py(0.5), 0], color=YELLOW, stroke_width=3)
        rot_meio = tx("0,5", [px(0.5), -2.75, 0], YELLOW, 30)
        anot_curva = tx("curva verde: o voto da maioria", [-1.9, 2.35, 0], GREY_B, 25)
        self.play(Create(curva_maioria), FadeIn(anot_curva), run_time=2.0)
        anot_meio = tx("abaixo de 0,5: amplifica o erro", [-3.2, -2.78, 0], GREY_B, 25)
        self.play(Create(meio), FadeIn(rot_meio), FadeIn(anot_meio),
                  FadeIn(ponto([px(0.5), py(0.5), 0], YELLOW, 0.11)), run_time=1.0)
        n = nota(self, n, "acima de 0,5, a maioria amplifica o acerto", GREEN)
        self.wait(2.2)
        qs2 = 0.5 + 0.35 * (ps - 0.5)
        curva_corr = curva([[px(p), py(q), 0] for p, q in zip(ps, qs2)], RED, 6)
        n = nota(self, n, "erros correlacionados: a curva desaba", RED)
        anot_corr = tx("curva vermelha: erros correlacionados", [-1.1, 2.35, 0], RED, 25)
        self.play(Transform(curva_maioria, curva_corr),
                  FadeOut(anot_curva), FadeIn(anot_corr), run_time=2.4)
        self.wait(1.6)
        n = nota(self, n, "votar não basta: os erros precisam ser independentes", YELLOW)
        self.wait(3.0)
