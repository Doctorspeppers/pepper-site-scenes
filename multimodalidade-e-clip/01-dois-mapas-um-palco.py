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


class DoisMapasUmPalco(Scene):
    def construct(self):
        abertura(self, "Dois mapas, um palco", Text("alinhar fotos e frases no mesmo espaço", font_size=32, color=GREY_B))
        rng = np.random.default_rng(11)
        painel_i = RoundedRectangle(width=4.6, height=4.4, corner_radius=0.15, color=BLUE).move_to([-3.4, 0.6, 0])
        painel_t = RoundedRectangle(width=4.6, height=4.4, corner_radius=0.15, color=ORANGE).move_to([3.4, 0.6, 0])
        rot_i = rotulo("fotos", [-3.4, 3.15, 0], BLUE, 34)
        rot_t = rotulo("frases", [3.4, 3.15, 0], ORANGE, 34)
        base = rng.uniform(-1.5, 1.5, size=(7, 2))
        pontos_i = VGroup(*[Dot([-3.4+x, 0.6+y, 0], color=BLUE, radius=0.11) for x, y in base])
        pontos_t = VGroup(*[Dot([3.4+x, 0.6+y, 0], color=ORANGE, radius=0.11) for x, y in base])
        self.play(Create(painel_i), Create(painel_t), FadeIn(rot_i), FadeIn(rot_t), run_time=2.0)
        self.play(LaggedStart(*[FadeIn(p) for p in pontos_i], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(p) for p in pontos_t], lag_ratio=0.12), run_time=2.2)
        leg = legenda(self, None, "cada modalidade vive no seu próprio mapa")
        nota = rotulo("ponto = foto ou frase vetorizada", [0, -2.4, 0], GREY_B, 25)
        self.play(FadeIn(nota), run_time=0.9)
        self.wait(1.8)
        esfera = Circle(radius=2.35, color=TEAL, stroke_width=5).move_to([0, 0.6, 0])
        leg = legenda(self, leg, "o CLIP aprende um palco comum: a esfera unitária", TEAL)
        nota2 = rotulo("vetores normalizados: só a direção importa", [0, 3.3, 0], GREY_B, 25)
        self.play(FadeOut(painel_i), FadeOut(painel_t), FadeOut(rot_i), FadeOut(rot_t),
                  FadeOut(nota), Create(esfera), FadeIn(nota2), run_time=2.2)
        # pares foto-frase convergem para pontos vizinhos da esfera
        anims = []
        for k in range(7):
            ang = 0.5 + k * 0.85
            alvo = np.array([2.35*np.cos(ang), 0.6 + 2.35*np.sin(ang), 0])
            tang = np.array([-np.sin(ang), np.cos(ang), 0]) * 0.22
            anims.append(pontos_i[k].animate.move_to(alvo - tang))
            anims.append(pontos_t[k].animate.move_to(alvo + tang))
        self.play(*anims, run_time=3.2, rate_func=smooth)
        lig = VGroup(*[Line(pontos_i[k].get_center(), pontos_t[k].get_center(), color=TEAL, stroke_width=3) for k in range(7)])
        self.play(FadeIn(lig), run_time=1.2)
        leg = legenda(self, leg, "foto e legenda certas caem lado a lado", GREEN)
        self.wait(3.4)
