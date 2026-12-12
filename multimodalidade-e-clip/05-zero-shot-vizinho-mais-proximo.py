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


class ZeroShotVizinho(Scene):
    def construct(self):
        abertura(self, "Zero-shot", Text("classificar é achar o texto mais próximo", font_size=32, color=GREY_B))
        centro = np.array([-0.6, 0.55, 0])
        esfera = Circle(radius=2.5, color=TEAL, stroke_width=5).move_to(centro)
        origem_dot = Dot(centro, color=WHITE, radius=0.08)
        self.play(Create(esfera), FadeIn(origem_dot), run_time=1.8)
        def ponto(ang):
            return centro + np.array([2.5*np.cos(ang), 2.5*np.sin(ang), 0])
        foto_ang = 0.65
        foto = ponto(foto_ang)
        candidatos = [(0.95, "uma foto de um gato", ORANGE), (0.72, "uma foto de um cachorro", GREEN), (2.6, "uma foto de um carro", RED)]
        vet_foto = seta(centro, foto, BLUE, buff=0.12)
        dot_foto = Dot(foto, color=BLUE, radius=0.13)
        rot_foto = rotulo("foto nova", foto + np.array([1.15, 0.55, 0]), BLUE, 34)
        nota = rotulo("zero-shot: sem exemplos da classe", [-3.7, 3.25, 0], GREY_B, 25)
        self.play(GrowArrow(vet_foto), FadeIn(dot_foto), FadeIn(rot_foto), FadeIn(nota), run_time=2.0)
        leg = legenda(self, None, "a foto nova vira um vetor na esfera")
        self.wait(2.0)
        vetores = VGroup()
        rotulos = VGroup()
        tracejadas = VGroup()
        pos_rot = [[2.7, 3.3, 0], [4.4, 1.7, 0], [-4.35, 2.75, 0]]
        for (ang, texto, cor), pr in zip(candidatos, pos_rot):
            p = ponto(ang)
            vetores.add(seta(centro, p, cor, largura=5, buff=0.12))
            rotulos.add(rotulo(texto, pr, cor, 28))
            tracejadas.add(DashedLine(foto, p, color=cor, stroke_width=3))
        leg = legenda(self, leg, "três textos candidatos viram vetores também")
        self.play(LaggedStart(*[GrowArrow(v) for v in vetores], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(r) for r in rotulos], lag_ratio=0.3), run_time=3.0)
        self.wait(2.0)
        leg = legenda(self, leg, "o menor ângulo vence — sem treinar classificador", GREEN)
        nota2 = rotulo("ângulo menor = cosseno maior", [-3.9, -2.55, 0], GREY_B, 25)
        self.play(FadeIn(tracejadas), FadeIn(nota2), run_time=1.6)
        self.play(Indicate(vetores[1], color=GREEN, scale_factor=1.05),
                  Indicate(rotulos[1], color=GREEN), run_time=2.2)
        self.wait(3.4)
