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


class LiquidConstanteDeTempo(Scene):
    def construct(self):
        abertura(self, "Liquid: o relógio que muda", Text("a constante de tempo τ depende da entrada", font_size=32, color=GREY_B))
        neuronio = no([-3.6, 0.7, 0], "x", BLUE, r=0.62)
        equilibrio = DashedLine([-5.6, 2.15, 0], [-1.6, 2.15, 0], color=GREEN, stroke_width=4)
        rot_eq = rotulo("equilíbrio móvel", [-3.6, 3.05, 0], GREEN)
        nota = rotulo("x: estado do neurônio · I: entrada", [-3.6, -2.6, 0], GREY_B, 25)
        self.play(FadeIn(neuronio), Create(equilibrio), FadeIn(rot_eq), FadeIn(nota), run_time=2.0)
        leg = legenda(self, None, "o neurônio é puxado para um equilíbrio que se move")
        self.wait(2.0)
        # relógio
        relogio = Circle(radius=1.05, color=GREY_B, stroke_width=5).move_to([3.6, 1.15, 0])
        ponteiro = Line([3.6, 1.15, 0], [3.6, 2.05, 0], color=YELLOW, stroke_width=7)
        rot_tau = rotulo("τ grande: devagar", [3.6, -0.35, 0], GREY_B, 34)
        self.play(Create(relogio), Create(ponteiro), FadeIn(rot_tau), run_time=1.8)
        leg = legenda(self, leg, "sem estímulo, τ é grande e ele reage devagar")
        self.play(Rotate(ponteiro, angle=-np.pi/2, about_point=[3.6, 1.15, 0]),
                  neuronio.animate.shift(UP * 0.45), run_time=3.2)
        self.wait(1.6)
        estimulo = seta([-6.1, -0.9, 0], [-4.45, 0.35, 0], RED, largura=9, buff=0.05)
        rot_est = rotulo("estímulo forte!", [-5.1, -1.55, 0], RED, 34)
        leg = legenda(self, leg, "chega um estímulo forte…", RED)
        self.play(GrowArrow(estimulo), FadeIn(rot_est), run_time=1.6)
        self.wait(1.2)
        rot_tau2 = rotulo("τ pequeno: rápido!", [3.6, -0.35, 0], RED, 34)
        leg = legenda(self, leg, "…e o relógio interno acelera na hora", RED)
        nota2 = rotulo("τ_sys: relógio efetivo pós-estímulo", [3.6, -1.45, 0], GREY_B, 25)
        self.play(Rotate(ponteiro, angle=-3*np.pi, about_point=[3.6, 1.15, 0]),
                  neuronio.animate.move_to([-3.6, 2.15, 0]),
                  FadeOut(rot_tau), FadeIn(rot_tau2), FadeIn(nota2), run_time=2.8)
        self.wait(2.0)
        eq = MathTex(r"\tau_{\mathrm{sys}} = \frac{\tau}{1 + \tau f(x, I, t)}", color=YELLOW).scale(1.0).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(leg), Write(eq), run_time=2.0)
        self.wait(3.2)
