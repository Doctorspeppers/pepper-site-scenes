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



class PonteDoAnterior(Scene):
    def construct(self):
        abertura(self, "De onde viemos", Text("a ponte para este post", font_size=32, color=GREY_B))
        w = max(Text("GNNs: grafos", font_size=28).width, Text("Multimodalidade e CLIP", font_size=28).width) + 0.7
        caixa_ant = caixa([-3.55, 1.35, 0], w, 1.1, "GNNs: grafos", BLUE, 28)
        caixa_atual = caixa([3.55, 1.35, 0], w, 1.1, "Multimodalidade e CLIP", GREEN, 28)
        nota_ant = rotulo("estrutura vira arquitetura:\nmensagens entre nós", [-3.55, 0.0, 0], GREY_B, 24)
        nota_atual = rotulo("e dois mundos, pixels e palavras,\nno mesmo mapa?", [3.55, 0.0, 0], YELLOW, 24)
        leg = legenda(self, None, "no post anterior…")
        self.play(FadeIn(caixa_ant), FadeIn(nota_ant), run_time=1.8)
        self.wait(1.5)
        ponte = seta([-3.55 + w / 2 + 0.3, 1.35, 0], [3.55 - w / 2 - 0.3, 1.35, 0], YELLOW, largura=8, buff=0.05)
        leg = legenda(self, leg, "…e a pergunta que ficou", YELLOW)
        self.play(GrowArrow(ponte), FadeIn(caixa_atual), FadeIn(nota_atual), run_time=2.2)
        self.wait(1.8)
        leg = legenda(self, leg, "é isso que este post responde", GREEN)
        self.play(Indicate(caixa_atual, color=GREEN), run_time=1.8)
        self.wait(1.6)
