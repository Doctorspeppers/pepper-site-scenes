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


class DiscretizarComZOH(Scene):
    def construct(self):
        abertura(self, "Discretizar com ZOH", Text("do contínuo ao passo a passo: o papel de Δ", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 1.15, 0.5], x_length=8.6, y_length=4.6,
                    axis_config={"color": GREY_B}).move_to([-1.2, 0.75, 0])
        curva = axes.plot(lambda t: np.exp(-0.35 * t), x_range=[0, 10], color=BLUE, stroke_width=6)
        rot_t = rotulo("tempo", [3.6, -1.95, 0], GREY_B)
        self.play(Create(axes), FadeIn(rot_t), run_time=1.8)
        nota = rotulo("curva: peso de um token antigo", [0.4, 2.85, 0], GREY_B, 25)
        self.play(Create(curva), FadeIn(nota), run_time=2.2)
        leg = legenda(self, None, "a memória decai suavemente no tempo contínuo")
        self.wait(2.2)
        passos = VGroup(*[Dot(axes.c2p(t, np.exp(-0.35*t)), color=YELLOW, radius=0.1) for t in np.arange(0, 10.1, 1.0)])
        leg = legenda(self, leg, "amostramos a cada Δ: nasce a recorrência", YELLOW)
        self.play(LaggedStart(*[FadeIn(p) for p in passos], lag_ratio=0.15), run_time=2.6)
        self.wait(2.2)
        eq = MathTex(r"\bar{A} = e^{\Delta A}", color=YELLOW).scale(1.15).move_to([4.9, 2.2, 0])
        nota2 = rotulo("ZOH: entrada constante\nentre amostras", [4.9, 3.05, 0], GREY_B, 25)
        self.play(Write(eq), FadeIn(nota2), run_time=1.8)
        leg = legenda(self, leg, "Δ grande: esquece rápido · Δ pequeno: lembra muito")
        rapida = axes.plot(lambda t: np.exp(-1.1 * t), x_range=[0, 10], color=RED, stroke_width=6)
        rot_r = rotulo("meia-vida curta", [2.6, 0.15, 0], RED)
        self.play(Transform(curva, rapida), FadeIn(rot_r), FadeOut(nota), run_time=2.6)
        self.wait(2.0)
        lenta = axes.plot(lambda t: np.exp(-0.1 * t), x_range=[0, 10], color=GREEN, stroke_width=6)
        rot_l = rotulo("meia-vida longa", [1.5, 2.5, 0], GREEN)
        leg = legenda(self, leg, "7 passos ou 69 passos de memória: quem manda é Δ", GREEN)
        self.play(Transform(curva, lenta), FadeOut(rot_r), FadeIn(rot_l), FadeOut(passos), run_time=2.8)
        self.wait(3.4)
