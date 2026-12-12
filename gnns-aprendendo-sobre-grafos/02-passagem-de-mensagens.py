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


class PassagemDeMensagens(Scene):
    def construct(self):
        abertura(self, "Passagem de mensagens", Text("cada nó escuta os vizinhos, em rodadas", font_size=32, color=GREY_B))
        centro = np.array([0, 0.55, 0])
        viz = [np.array([2.3*np.cos(a), 0.55+2.3*np.sin(a), 0]) for a in [np.pi/2, np.pi/2+2*np.pi/5, np.pi/2+4*np.pi/5, np.pi/2+6*np.pi/5, np.pi/2+8*np.pi/5]]
        linhas = VGroup(*[aresta(v, centro) for v in viz])
        nos_viz = VGroup(*[no(v, "", BLUE) for v in viz])
        no_c = no(centro, "v", YELLOW, r=0.42)
        self.play(FadeIn(linhas), LaggedStart(*[FadeIn(n) for n in nos_viz], lag_ratio=0.15), FadeIn(no_c), run_time=2.4)
        leg = legenda(self, None, "rodada 1: mensagens dos vizinhos chegam a v")
        setas = VGroup(*[seta(v, centro, GREEN) for v in viz])
        self.play(LaggedStart(*[GrowArrow(s) for s in setas], lag_ratio=0.2), run_time=2.4)
        pontos = VGroup(*[Dot(v, color=GREEN, radius=0.1) for v in viz])
        self.play(*[p.animate.move_to(centro + (v - centro) / np.linalg.norm(v - centro) * 0.62) for p, v in zip(pontos, viz)], run_time=1.8)
        self.play(FadeOut(pontos), no_c[0].animate.set_fill(GREEN, opacity=0.55), run_time=1.0)
        self.wait(1.4)
        eq = MathTex(r"h_v' = U\Big(h_v,\ \mathrm{AGG}\big(\{h_u : u \in \mathcal{N}(v)\}\big)\Big)", color=YELLOW).scale(0.95).to_edge(DOWN, buff=0.35)
        nota_eq = rotulo("h: vetor de cada nó\nAGG junta · U atualiza", [4.6, -2.3, 0], GREY_B, 25)
        self.play(FadeOut(leg), Write(eq), FadeIn(nota_eq), run_time=2.0)
        self.wait(2.6)
        # campo receptivo cresce: segunda camada alcança vizinhos dos vizinhos
        self.play(FadeOut(setas), FadeOut(nota_eq), run_time=0.7)
        anel1 = Circle(radius=2.3, color=BLUE).move_to(centro)
        anel2 = Circle(radius=2.85, color=TEAL).move_to(centro)
        externos = VGroup(*[no([2.85*np.cos(a), 0.55+2.85*np.sin(a), 0], "", TEAL, r=0.26)
                            for a in np.linspace(0.35, 2*np.pi+0.35, 9)[:-1]])
        rot1 = rotulo("1 salto", [2.75, 2.55, 0], BLUE)
        rot2 = rotulo("2 saltos", [3.35, -1.7, 0], TEAL)
        self.play(Create(anel1), FadeIn(rot1), run_time=1.8)
        self.wait(1.2)
        self.play(Transform(anel1, anel2), FadeIn(externos), FadeOut(rot1), FadeIn(rot2), run_time=2.6)
        self.play(FadeOut(eq), run_time=0.5)
        leg = legenda(self, None, "cada camada enxerga um salto mais longe", TEAL)
        self.wait(3.2)
