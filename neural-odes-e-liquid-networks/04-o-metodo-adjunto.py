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


class MetodoAdjunto(Scene):
    def construct(self):
        abertura(self, "O método adjunto", Text("o gradiente é uma segunda ODE, para trás", font_size=32, color=GREY_B))
        # linha do tempo
        eixo = Line([-5.6, 1.85, 0], [5.6, 1.85, 0], color=GREY_B, stroke_width=4)
        rot0 = rotulo("t = 0", [-5.6, 2.45, 0], GREY_B)
        rotT = rotulo("t = T", [5.6, 2.45, 0], GREY_B)
        self.play(Create(eixo), FadeIn(rot0), FadeIn(rotT), run_time=1.8)
        traj = VMobject(color=TEAL, stroke_width=6)
        pts = [np.array([-5.6 + 11.2 * s, 1.05 + 0.45 * np.sin(s * 5.2), 0]) for s in np.linspace(0, 1, 70)]
        traj.set_points_smoothly(pts)
        ponto = Dot(pts[0], color=TEAL, radius=0.14)
        rot_h = rotulo("h(t) para frente", [-3.9, 0.05, 0], TEAL, 34)
        leg = legenda(self, None, "primeiro integramos o estado de 0 até T", TEAL)
        self.play(FadeIn(ponto), Create(traj), MoveAlongPath(ponto, traj), FadeIn(rot_h), run_time=3.8)
        self.wait(1.8)
        w_perda = max(2.2, Text("perda L", font_size=32).width + 0.7)
        perda = caixa([min(5.6, 6.75 - w_perda / 2), 0.0, 0], w_perda, 0.95, "perda L", RED, 32)
        leg = legenda(self, leg, "no fim, medimos a perda", RED)
        self.play(FadeIn(perda), run_time=1.4)
        self.wait(1.8)
        # adjunto voltando
        traj_a = VMobject(color=ORANGE, stroke_width=6)
        pts_a = [np.array([5.6 - 11.2 * s, -0.95 + 0.4 * np.sin(s * 4.4 + 1.0), 0]) for s in np.linspace(0, 1, 70)]
        traj_a.set_points_smoothly(pts_a)
        ponto_a = Dot(pts_a[0], color=ORANGE, radius=0.14)
        rot_a = rotulo("a(t) para trás", [3.9, -1.95, 0], ORANGE, 34)
        leg = legenda(self, leg, "o adjunto a(t) flui de T até 0", ORANGE)
        nota = rotulo("a(t): sensibilidade da perda ao estado", [-3.5, -2.05, 0], GREY_B, 25)
        self.play(FadeIn(ponto_a), Create(traj_a), MoveAlongPath(ponto_a, traj_a), FadeIn(rot_a), FadeIn(nota), run_time=3.8)
        self.wait(1.6)
        eq = MathTex(r"\frac{\partial \mathcal{L}}{\partial \theta} = -\int_T^0 a(t)^{\top} \frac{\partial f}{\partial \theta}\, dt",
                     color=YELLOW).scale(0.95).to_edge(DOWN, buff=0.35)
        nota2 = rotulo("θ = pesos da rede f", [4.3, -2.8, 0], GREY_B, 25)
        self.play(FadeOut(leg), Write(eq), FadeIn(nota2), run_time=2.2)
        self.wait(2.4)
        self.play(FadeOut(eq), FadeOut(nota2), run_time=0.5)
        leg = legenda(self, None, "gradiente sem guardar a trajetória inteira", GREEN)
        self.wait(3.2)
