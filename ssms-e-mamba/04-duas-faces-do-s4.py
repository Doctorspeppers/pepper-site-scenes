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


class DuasFacesDoS4(Scene):
    def construct(self):
        abertura(self, "Duas faces do S4", Text("recorrência na inferência, convolução no treino", font_size=32, color=GREY_B))
        divisoria = Line([0, 2.9, 0], [0, -2.2, 0], color=GREY_B, stroke_width=3)
        rot_e = rotulo("inferência", [-3.4, 3.15, 0], BLUE, 34)
        rot_d = rotulo("treino", [3.4, 3.15, 0], ORANGE, 34)
        self.play(Create(divisoria), FadeIn(rot_e), FadeIn(rot_d), run_time=1.6)
        # esquerda: token a token atualizando o estado
        estado = caixa([-3.4, 0.35, 0], 2.5, 1.15, "estado x", BLUE, 34)
        nota = rotulo("estado fixo: não guarda\no histórico inteiro", [-3.4, -1.6, 0], GREY_B, 25)
        self.play(FadeIn(estado), FadeIn(nota), run_time=1.2)
        leg = legenda(self, None, "um token por vez: custo constante por passo")
        w_tok = max(1.25, max(Text(t, font_size=32).width
                              for t in ["t1", "t2", "t3", "y1", "y2", "y3"]) + 0.7)
        for k, tok in enumerate(["t1", "t2", "t3"]):
            tk = caixa([-5.6, 1.95, 0], w_tok, 0.85, tok, GREEN, 32)
            saida = caixa([-1.35, 1.95, 0], w_tok, 0.85, f"y{k+1}", YELLOW, 32)
            self.play(FadeIn(tk), run_time=0.7)
            self.play(tk.animate.move_to([-3.4, 1.95, 0]), run_time=0.9)
            self.play(Indicate(estado, color=BLUE), FadeOut(tk), FadeIn(saida), run_time=1.1)
            self.play(FadeOut(saida), run_time=0.5)
        self.wait(1.2)
        # direita: núcleo deslizando
        w_seq = max(Text(f"u{k+1}", font_size=30).width for k in range(5)) + 0.7
        seq = VGroup(*[caixa([0.45 + k * 1.42, 1.35, 0], w_seq, 0.85, f"u{k+1}", GREY_B, 30) for k in range(5)])
        nucleo = VGroup(*[Rectangle(width=w_seq, height=0.55 + 0.35 * (2 - abs(k - 1)), color=ORANGE,
                                    fill_color=ORANGE, fill_opacity=0.6).move_to([0.45 + k * 1.42, -0.75, 0]) for k in range(3)])
        rot_k = rotulo("núcleo K", [3.55, -1.95, 0], ORANGE)
        leg = legenda(self, leg, "no treino, o mesmo sistema vira convolução paralela", ORANGE)
        nota2 = rotulo("janela desliza: todos\nos u de uma vez", [4.9, 0.32, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(s) for s in seq], lag_ratio=0.15), FadeIn(nucleo), FadeIn(rot_k), FadeIn(nota2), run_time=2.6)
        janela = Rectangle(width=2 * 1.42 + w_seq + 0.24, height=1.1, color=ORANGE, stroke_width=5).move_to([1.87, 1.35, 0])
        self.play(Create(janela), run_time=1.0)
        self.play(janela.animate.shift(RIGHT * 1.42), nucleo.animate.shift(RIGHT * 1.42), run_time=1.6)
        self.play(janela.animate.shift(RIGHT * 1.42), nucleo.animate.shift(RIGHT * 1.42), run_time=1.6)
        eq = MathTex(r"K = (C\bar{B},\ C\bar{A}\bar{B},\ C\bar{A}^2\bar{B},\ \dots)", color=YELLOW).scale(0.9).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(leg), Write(eq), run_time=2.0)
        self.wait(3.2)
