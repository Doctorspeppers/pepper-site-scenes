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



class OPontoCego(Scene):
    def construct(self):
        abertura(self, "O ponto cego", Text("o erro que a autocrítica não ve", font_size=32, color=GREY_B))
        n = nota(self, None, "dentro do círculo, tudo e consistente")
        circulo = Circle(radius=2.15, color=BLUE, stroke_width=5, fill_color=BLUE, fill_opacity=0.08).move_to([-1.6, 0.35, 0])
        rot_circ = tx("crenças do modelo", [-1.6, 2.95, 0], BLUE)
        rng = np.random.default_rng(11)
        crencas = VGroup()
        for _ in range(14):
            ang = rng.uniform(0, TAU); raio = rng.uniform(0.3, 1.75)
            crencas.add(ponto([-1.6 + raio*np.cos(ang), 0.35 + raio*np.sin(ang), 0], BLUE_B, 0.08))
        self.play(Create(circulo), FadeIn(rot_circ), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in crencas], lag_ratio=0.1), run_time=1.6)
        self.wait(1.2)
        critica = ponto([-1.6, 1.6, 0], YELLOW, 0.13)
        rot_crit = tx("crítica", [-1.6, 2.05, 0], YELLOW, 30)
        self.play(FadeIn(critica), FadeIn(rot_crit), run_time=0.8)
        orbita = Circle(radius=1.25, color=YELLOW, stroke_width=2, stroke_opacity=0.4).move_to([-1.6, 0.35, 0])
        nota_critica = tx("a crítica só vê\no que já acredita", [-1.6, -2.6, 0], GREY_B, 25)
        self.play(Create(orbita), FadeIn(nota_critica), run_time=0.8)
        for ang in (2.4, 4.2, 6.0, 7.85):
            destino = [-1.6 + 1.25*np.cos(ang), 0.35 + 1.25*np.sin(ang), 0]
            self.play(critica.animate.move_to(destino), run_time=1.15)
            self.wait(0.3)
        self.play(FadeOut(rot_crit), run_time=0.5)
        n = nota(self, n, "mas o fato decisivo esta fora do círculo", RED)
        fato = VGroup(Circle(radius=0.4, color=GREEN, stroke_width=4), ponto([0,0,0], GREEN, 0.1)).move_to([4.6, 0.9, 0])
        rot_fato = tx("fato externo", [4.6, 1.75, 0], GREEN)
        nota_fato = tx("só um sinal de fora\nrompe o círculo", [4.6, -0.7, 0], GREY_B, 25)
        self.play(FadeIn(fato), FadeIn(rot_fato), FadeIn(nota_fato), run_time=1.0)
        self.wait(1.2)
        tentativa = DashedLine([0.55, 0.35, 0], [4.15, 0.85, 0], color=RED, stroke_width=4)
        cruz = VGroup(linha([0.35, 0.1, 0], [0.8, 0.6, 0], RED, 6), linha([0.35, 0.6, 0], [0.8, 0.1, 0], RED, 6))
        self.play(Create(tentativa), run_time=1.2)
        self.play(FadeIn(cruz, scale=1.4), run_time=0.7)
        self.wait(1.4)
        n = nota(self, n, "sem sinal externo, a crítica so gira em torno de si", YELLOW)
        self.wait(3.0)
