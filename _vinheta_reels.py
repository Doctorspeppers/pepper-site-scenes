"""Vinheta da série — versão Reels 9:16 (1080x1920), ~2,6s.

Identidade: rede de nós convergindo para um ponto central, fundo escuro
estilo 3Blue1Brown, assinatura pepper.dev.br + "arquiteturas de aprendizado".
Render via MCP render_manim_animation, name="_vinheta/reels",
sceneClassName="VinhetaReels". Versão site 16:9 em _vinheta_site.py.
"""
from manim import *
import numpy as np

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 60
config.background_color = "#05070d"

AZUL = "#58c4dd"
VERDE = "#83c167"
AMARELO = "#ffff00"
CINZA = "#a8b3c7"


def _vinheta(scene, escala_x=1.0):
    rng = np.random.default_rng(7)
    # Três camadas de nós (entrada -> oculta -> saída), convergindo.
    camadas = [
        [(-2.6 * escala_x, y) for y in (1.9, 0.95, 0.0, -0.95, -1.9)],
        [(-0.9 * escala_x, y) for y in (1.35, 0.45, -0.45, -1.35)],
        [(0.9 * escala_x, y) for y in (0.7, -0.7)],
    ]
    centro = np.array([2.45 * escala_x, 0.0, 0.0])
    nos = []
    for i, camada in enumerate(camadas):
        cor = [AZUL, VERDE, AMARELO][i]
        nos.append(VGroup(*[Dot([x, y, 0], radius=0.075, color=cor)
                            for x, y in camada]))
    ponto = Dot(centro, radius=0.11, color=WHITE)
    arestas = VGroup()
    for a, b in zip(camadas, camadas[1:]):
        for xa, ya in a:
            for xb, yb in b:
                arestas.add(Line([xa, ya, 0], [xb, yb, 0],
                                 color=GREY_B, stroke_width=1.6,
                                 stroke_opacity=0.35))
    for x, y in camadas[-1]:
        arestas.add(Line([x, y, 0], centro, color=GREY_B,
                         stroke_width=2.2, stroke_opacity=0.55))
    rede = VGroup(arestas, *nos, ponto).shift(UP * 1.55)

    titulo = Text("pepper.dev.br", font_size=64, weight=BOLD, color=WHITE)
    subtitulo = Text("arquiteturas de aprendizado", font_size=34, color=CINZA)
    assinatura = VGroup(titulo, subtitulo).arrange(DOWN, buff=0.32)
    assinatura.next_to(rede, DOWN, buff=0.85)
    # Texto nunca vaza: teto de largura da área segura vertical.
    assinatura.scale_to_fit_width(7.6 * escala_x)
    linha = Line(LEFT, RIGHT, color=AZUL, stroke_width=4)
    linha.set_width(titulo.width * 0.42)
    linha.next_to(titulo, DOWN, buff=0.18)

    scene.play(Create(arestas, lag_ratio=0.012), run_time=0.9)
    scene.play(FadeIn(nos[0], scale=0.6), FadeIn(nos[1], scale=0.6),
               FadeIn(nos[2], scale=0.6), FadeIn(ponto, scale=0.4),
               run_time=0.55)
    scene.play(Indicate(ponto, color=AMARELO, scale_factor=1.7),
               FadeIn(titulo, shift=UP * 0.25), Create(linha),
               run_time=0.6)
    scene.play(FadeIn(subtitulo, shift=UP * 0.15), run_time=0.4)
    scene.wait(0.35)
    scene.play(FadeOut(VGroup(rede, assinatura, linha)), run_time=0.35)


class VinhetaReels(Scene):
    def construct(self):
        _vinheta(self, escala_x=1.0)
