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


class ProblemaDaInvariancia(Scene):
    def construct(self):
        abertura(self, "O problema da invariância", Text("o SSM fixo não sabe selecionar", font_size=32, color=GREY_B))
        tokens = [("nome:", GREY_B), ("Ana", YELLOW), ("é", GREY_B), ("é", GREY_B), ("é", GREY_B), ("é", GREY_B)]
        w_tok = max(Text(t, font_size=30).width for t, _ in tokens) + 0.7
        passo_tok = w_tok + 0.3
        xs_tok = [(k - 2.5) * passo_tok for k in range(6)]
        caixas = VGroup(*[caixa([xs_tok[k], 2.05, 0], w_tok, 0.95, t, c, 30) for k, (t, c) in enumerate(tokens)])
        self.play(LaggedStart(*[FadeIn(c) for c in caixas], lag_ratio=0.18), run_time=2.6)
        leg = legenda(self, None, "um nome importante no meio do enchimento")
        self.wait(2.2)
        estado = caixa([0, -0.55, 0], 4.2, 1.5, "estado x", BLUE, 36)
        self.play(FadeIn(estado), run_time=1.4)
        setas = VGroup(*[seta([xs_tok[k], 1.5, 0], [-1.6 + k * 0.64, 0.35, 0], GREEN, largura=7, buff=0.05) for k in range(6)])
        leg = legenda(self, leg, "A, B, C fixos: todo token empurra com a mesma força", RED)
        nota = rotulo("invariante no tempo: mesma regra sempre", [0, -2.8, 0], GREY_B, 25)
        self.play(LaggedStart(*[GrowArrow(s) for s in setas], lag_ratio=0.2), FadeIn(nota), run_time=2.8)
        self.wait(1.8)
        estado2 = caixa([0, -0.55, 0], 4.2, 1.5, "estado x", GREY_B, 36)
        rot_ana = rotulo("“Ana” diluída", [0, -1.85, 0], GREY_B, 34)
        leg = legenda(self, leg, "o nome se dissolve no meio do ruído", RED)
        self.play(Transform(estado, estado2), FadeIn(rot_ana), run_time=2.4)
        self.wait(2.6)
        leg = legenda(self, leg, "falta seleção: ignorar o que não importa", YELLOW)
        self.play(Indicate(caixas[1], color=YELLOW), run_time=2.0)
        self.wait(3.2)
