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


class SelecaoNoMamba(Scene):
    def construct(self):
        abertura(self, "Seleção no Mamba", Text("B, C e Δ viram funções da entrada", font_size=32, color=GREY_B))
        tokens = [("nome:", GREY_B), ("Ana", YELLOW), ("é", GREY_B), ("é", GREY_B), ("é", GREY_B), ("cidade?", GREEN)]
        w_tok = max(Text(t, font_size=27).width for t, _ in tokens) + 0.7
        passo_tok = w_tok + 0.28
        xs_tok = [(k - 2.5) * passo_tok for k in range(6)]
        caixas = VGroup(*[caixa([xs_tok[k], 2.35, 0], w_tok, 0.95, t, c, 27) for k, (t, c) in enumerate(tokens)])
        self.play(LaggedStart(*[FadeIn(c) for c in caixas], lag_ratio=0.18), run_time=2.6)
        leg = legenda(self, None, "a mesma sequência, agora com seleção")
        self.wait(2.0)
        # barras de Δ por token
        deltas = [0.35, 1.0, 0.06, 0.06, 0.06, 0.8]
        barras = VGroup()
        for k, d in enumerate(deltas):
            h = 0.15 + d * 1.7
            cor = GREEN if d > 0.3 else GREY_B
            barras.add(Rectangle(width=0.85, height=h, color=cor, fill_color=cor, fill_opacity=0.75)
                       .move_to([xs_tok[k], -0.15 + h/2, 0]))
        rot_delta = rotulo("Δ por token", [xs_tok[0], -0.75, 0], GREEN)
        leg = legenda(self, leg, "Δ grande grava; Δ≈0 congela o estado e ignora", GREEN)
        nota = rotulo("barra alta = grava no estado", [-4.5, -1.95, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(b) for b in barras], lag_ratio=0.18), FadeIn(rot_delta), FadeIn(nota), run_time=2.8)
        self.wait(2.6)
        estado = caixa([2.9, -1.55, 0], 4.6, 1.15, "estado: “Ana”", YELLOW, 34)
        seta_e = seta([xs_tok[1], -0.15, 0], [0.5, -1.45, 0], YELLOW, buff=0.05)
        leg = legenda(self, leg, "o enchimento passa sem apagar o nome", YELLOW)
        self.play(GrowArrow(seta_e), FadeIn(estado), run_time=2.2)
        self.wait(2.4)
        eq = MathTex(r"B,\ C,\ \Delta = f(\text{entrada})", color=TEAL).scale(1.05).move_to([2.85, 0.5, 0])
        leg = legenda(self, leg, "seleção: o próprio token decide se entra", TEAL)
        nota2 = rotulo("B e C dependem do token", [2.85, 1.25, 0], GREY_B, 25)
        self.play(Write(eq), FadeIn(nota2), run_time=2.0)
        self.wait(3.4)
