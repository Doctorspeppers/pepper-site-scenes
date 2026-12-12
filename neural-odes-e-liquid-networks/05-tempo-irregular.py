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


class TempoIrregular(Scene):
    def construct(self):
        abertura(self, "Tempo irregular", Text("medições esparsas, sem grade fixa", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 10, 1], y_range=[0, 3, 1], x_length=10.6, y_length=4.6,
                    axis_config={"color": GREY_B}).move_to([0, 0.75, 0])
        self.play(Create(axes), run_time=1.6)
        grade = VGroup(*[DashedLine(axes.c2p(t, 0), axes.c2p(t, 3), color=GREY_B, stroke_width=2) for t in range(1, 10)])
        leg = legenda(self, None, "redes discretas querem uma grade regular de tempos")
        self.play(LaggedStart(*[Create(g) for g in grade], lag_ratio=0.1), run_time=2.4)
        self.wait(2.0)
        def fn(t):
            return 1.5 + 1.05 * np.sin(t * 0.85) * np.exp(-0.06 * t)
        curva = axes.plot(fn, x_range=[0, 10], color=TEAL, stroke_width=6)
        tempos = [0.4, 1.1, 3.2, 3.7, 6.5, 8.9]
        obs = VGroup(*[Dot(axes.c2p(t, fn(t)), color=YELLOW, radius=0.13) for t in tempos])
        desloc = [(0.15, 0.85), (0, 0.55), (-0.2, 0.55), (0.35, -0.55), (0, 0.55), (0, 0.55)]
        rot_obs = VGroup(*[rotulo(f"t={str(t).replace('.', ',')}", axes.c2p(t, fn(t)) + np.array([dx, dy, 0]), YELLOW, 30) for t, (dx, dy) in zip(tempos, desloc)])
        leg = legenda(self, leg, "na prática, as medições vêm quando vêm", YELLOW)
        nota = rotulo("pontos amarelos: medições reais", [-3.6, -2.4, 0], GREY_B, 25)
        self.play(FadeOut(grade), LaggedStart(*[FadeIn(o) for o in obs], lag_ratio=0.25),
                  LaggedStart(*[FadeIn(r) for r in rot_obs], lag_ratio=0.25), FadeIn(nota), run_time=3.0)
        self.wait(2.2)
        leg = legenda(self, leg, "o estado flui entre elas e toca cada observação", TEAL)
        ponto = Dot(axes.c2p(0, fn(0)), color=TEAL, radius=0.14)
        nota2 = rotulo("curva: estado entre medições", [3.7, -2.4, 0], GREY_B, 25)
        self.play(FadeIn(ponto), Create(curva), MoveAlongPath(ponto, curva), FadeIn(nota2), run_time=4.0)
        self.wait(2.2)
        leg = legenda(self, leg, "pergunte o estado em qualquer instante, não só na grade", GREEN)
        self.play(*[Indicate(o, color=YELLOW) for o in obs], run_time=2.2)
        self.wait(3.2)
