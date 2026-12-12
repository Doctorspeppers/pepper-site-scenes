"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def legenda(scene, antiga, texto, cor=WHITE):
    """Legenda na faixa inferior; substitui a anterior, nunca empilha."""
    nova = Text(texto, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if antiga is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(antiga, shift=DOWN * 0.2), FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova


def no(p, rotulo="", cor=BLUE, r=0.34):
    c = Circle(radius=r, color=cor, fill_color=cor, fill_opacity=0.28, stroke_width=5)
    c.move_to(p)
    g = VGroup(c)
    if rotulo:
        g.add(Text(rotulo, font_size=30, color=WHITE).move_to(p))
    return g


def aresta(a, b, cor=GREY_B, largura=4):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float), color=cor, stroke_width=largura)


def seta(a, b, cor=YELLOW, largura=6, buff=0.4):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float), color=cor,
                 stroke_width=largura, buff=buff, max_tip_length_to_length_ratio=0.18)


def caixa(p, w, h, rotulo, cor=BLUE, fonte=30):
    # margem interna mínima: 0.35 por lado na horizontal, 0.18 na vertical
    texto = Text(rotulo, font_size=fonte, color=WHITE)
    r = RoundedRectangle(width=max(w, texto.width + 0.7),
                         height=max(h, texto.height + 0.36), corner_radius=0.12, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=4).move_to(p)
    return VGroup(r, texto.move_to(p))


def rotulo(texto, p, cor=WHITE, fonte=32):
    return Text(texto, font_size=fonte, color=cor).move_to(p)


class ResNetEEuler(Scene):
    def construct(self):
        abertura(self, "ResNet é Euler", Text("h(t+1) = h(t) + f(h(t)) discretiza dh/dt = f(h)", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 4, 1], y_range=[0, 2.3, 0.5], x_length=8.8, y_length=4.7,
                    axis_config={"color": GREY_B}).move_to([-1.3, 0.7, 0])
        rot_t = rotulo("t", [3.5, -1.95, 0], GREY_B)
        rot_h = rotulo("h", [-6.0, 3.15, 0], GREY_B, 25)
        self.play(Create(axes), FadeIn(rot_t), FadeIn(rot_h), run_time=1.8)
        exata = axes.plot(lambda t: 2 * np.exp(-0.5 * t), x_range=[0, 4], color=GREEN, stroke_width=6)
        rot_e = rotulo("curva exata 2·exp(−0,5t)", [1.7, 2.75, 0], GREEN, 32)
        self.play(Create(exata), FadeIn(rot_e), run_time=2.4)
        leg = legenda(self, None, "a solução verdadeira da ODE", GREEN)
        self.wait(2.2)
        def euler(passo):
            ts = np.arange(0, 4 + 1e-9, passo)
            hs = [2.0]
            for _ in ts[1:]:
                hs.append(hs[-1] + passo * (-0.5 * hs[-1]))
            pts = [axes.c2p(t, h) for t, h in zip(ts, hs)]
            linha = VMobject(color=RED, stroke_width=5).set_points_as_corners(pts)
            pontos = VGroup(*[Dot(p, color=RED, radius=0.1) for p in pts])
            return VGroup(linha, pontos)
        e1 = euler(1.0)
        leg = legenda(self, leg, "Euler com passo 1: poucos empurrões, erro visível", RED)
        nota = rotulo("passo maior = menos\ncamadas, mais erro", [4.8, 1.7, 0], GREY_B, 25)
        self.play(Create(e1[0]), FadeIn(e1[1]), FadeIn(nota), run_time=2.6)
        self.wait(2.4)
        e05 = euler(0.5)
        for p in e05[1]:
            p.set_color(YELLOW)
        e05[0].set_color(YELLOW)
        leg = legenda(self, leg, "passo 0,5: o dobro de camadas, bem mais perto", YELLOW)
        self.play(Transform(e1, e05), run_time=2.8)
        self.wait(2.4)
        eq = MathTex(r"h_{t+1} = h_t + f(h_t) \;\approx\; \frac{dh}{dt} = f(h)", color=TEAL).scale(0.95).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(leg), Write(eq), run_time=2.0)
        self.wait(3.4)
