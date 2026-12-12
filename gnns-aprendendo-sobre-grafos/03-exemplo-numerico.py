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


class ExemploNumerico(Scene):
    def construct(self):
        abertura(self, "Exemplo numérico", Text("a linha A-B-C, um salto por vez", font_size=32, color=GREY_B))
        pos = [np.array([-3.6, 0.8, 0]), np.array([0, 0.8, 0]), np.array([3.6, 0.8, 0])]
        letras = ["A", "B", "C"]
        linhas = VGroup(aresta(pos[0], pos[1]), aresta(pos[1], pos[2]))
        nos = VGroup(*[no(p, "", BLUE, r=0.62) for p in pos])
        vals = VGroup(*[rotulo(v, p, WHITE, 40) for v, p in zip(["1", "2", "9"], pos)])
        nomes = VGroup(*[rotulo(l, p + UP*1.05, BLUE, 36) for l, p in zip(letras, pos)])
        self.play(FadeIn(linhas), LaggedStart(*[FadeIn(n) for n in nos], lag_ratio=0.2),
                  LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.2), FadeIn(nomes), run_time=2.6)
        leg = legenda(self, None, "cada nó guarda um número; regra: média com os vizinhos")
        self.wait(2.4)
        setas = VGroup(seta(pos[0], pos[1], GREEN, buff=0.75), seta(pos[1], pos[0], GREEN, buff=0.75),
                       seta(pos[1], pos[2], GREEN, buff=0.75), seta(pos[2], pos[1], GREEN, buff=0.75))
        # desloca setas opostas para não se sobreporem
        setas[0].shift(UP*0.28); setas[1].shift(DOWN*0.28); setas[2].shift(UP*0.28); setas[3].shift(DOWN*0.28)
        nota = rotulo("a média inclui o próprio nó", [0, -0.4, 0], GREY_B, 25)
        self.play(LaggedStart(*[GrowArrow(s) for s in setas], lag_ratio=0.25), FadeIn(nota), run_time=2.4)
        self.wait(1.2)
        novos = VGroup(*[rotulo(v, p, YELLOW, 40) for v, p in zip(["1,5", "4", "5,5"], pos)])
        leg = legenda(self, leg, "rodada 1: A=(1+2)/2   B=(1+2+9)/3   C=(2+9)/2", YELLOW)
        self.play(FadeOut(vals), FadeIn(novos), run_time=2.2)
        self.wait(2.6)
        novos2 = VGroup(*[rotulo(v, p, GREEN, 40) for v, p in zip(["2,75", "3,67", "4,75"], pos)])
        leg = legenda(self, leg, "rodada 2: o 9 já chegou em A, dois saltos depois", GREEN)
        self.play(FadeOut(novos), FadeIn(novos2), run_time=2.2)
        self.wait(2.8)
        leg = legenda(self, leg, "informação viaja um salto por camada")
        self.play(FadeOut(setas), *[Indicate(n, color=GREEN) for n in nos], run_time=2.4)
        self.wait(3.0)
