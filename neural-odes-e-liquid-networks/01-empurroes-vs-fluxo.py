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


class EmpurroesVsFluxo(Scene):
    def construct(self):
        abertura(self, "Empurrões vs. fluxo", Text("camadas discretas ou campo de vetores?", font_size=32, color=GREY_B))
        divisoria = Line([0, 2.9, 0], [0, -2.2, 0], color=GREY_B, stroke_width=3)
        rot_e = rotulo("ResNet: empurrões", [-3.4, 3.15, 0], BLUE, 34)
        rot_d = rotulo("Neural ODE: fluxo", [3.4, 3.15, 0], TEAL, 34)
        self.play(Create(divisoria), FadeIn(rot_e), FadeIn(rot_d), run_time=1.6)
        w_cam = max(1.25, max(Text(f"f{k+1}", font_size=32).width for k in range(4)) + 0.7)
        camadas = VGroup(*[caixa([-5.65 + k * 1.55, -1.55, 0], w_cam, 0.9, f"f{k+1}", BLUE, 32) for k in range(4)])
        nota = rotulo("profundidade = nº de camadas", [-3.4, -2.6, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(c) for c in camadas], lag_ratio=0.18), FadeIn(nota), run_time=2.0)
        ponto = Dot([-5.65, 0.9, 0], color=YELLOW, radius=0.14)
        rastro = VGroup()
        self.add(ponto)
        leg = legenda(self, None, "cada camada empurra o ponto um passo")
        for k in range(4):
            destino = np.array([-5.65 + (k + 1) * 1.55, 0.9 + 0.55 * np.sin((k + 1) * 1.4), 0])
            seg = DashedLine(ponto.get_center(), destino, color=BLUE, stroke_width=3)
            self.play(Create(seg), ponto.animate.move_to(destino), run_time=1.3)
            rastro.add(seg)
        self.wait(1.6)
        # campo de vetores à direita
        campo = VGroup()
        for gx in np.linspace(1.1, 5.9, 5):
            for gy in np.linspace(-1.7, 2.3, 5):
                d = np.array([0.42, 0.30 * np.cos(gx * 0.9) - 0.12 * gy, 0])
                campo.add(Arrow([gx, gy, 0], [gx, gy, 0] + d, color=TEAL, stroke_width=4,
                                buff=0, max_tip_length_to_length_ratio=0.35))
        leg = legenda(self, leg, "no limite: um campo f(h) empurrando em todo ponto", TEAL)
        nota2 = rotulo("f(h): velocidade de h no ponto", [3.5, -2.6, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(a) for a in campo], lag_ratio=0.03), FadeIn(nota2), run_time=2.8)
        self.wait(1.8)
        traj = VMobject(color=YELLOW, stroke_width=6)
        pts = [np.array([1.1 + 0.12 * t, 1.5 * np.exp(-0.16 * t) * np.cos(0.55 * t) + 0.25, 0]) for t in np.linspace(0, 40, 80)]
        traj.set_points_smoothly(pts)
        ponto2 = Dot(pts[0], color=YELLOW, radius=0.14)
        leg = legenda(self, leg, "a trajetória h(t) flui, sem camadas discretas", YELLOW)
        self.play(FadeIn(ponto2), Create(traj), MoveAlongPath(ponto2, traj), run_time=3.6)
        self.wait(3.0)
