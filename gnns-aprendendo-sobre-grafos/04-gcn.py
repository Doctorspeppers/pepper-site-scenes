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


class GCN(Scene):
    def construct(self):
        abertura(self, "GCN", Text("convolução como média normalizada no grafo", font_size=32, color=GREY_B))
        centro = np.array([-2.6, 0.6, 0])
        viz = [centro + np.array([1.9*np.cos(a), 1.9*np.sin(a), 0]) for a in [0.4, 1.7, 3.0, 4.3, 5.6]]
        linhas = VGroup(*[aresta(v, centro) for v in viz])
        nos_viz = VGroup(*[no(v, "", BLUE, r=0.3) for v in viz])
        no_c = no(centro, "v", YELLOW, r=0.4)
        self.play(FadeIn(linhas), FadeIn(nos_viz), FadeIn(no_c), run_time=2.0)
        leg = legenda(self, None, "vizinhos com grau alto pesam menos na média")
        pesos = ["0,41", "0,29", "0,35", "0,24", "0,38"]
        chips = VGroup()
        for v, p in zip(viz, pesos):
            meio = (v + centro) / 2
            dir_fora = (meio - centro); dir_fora = dir_fora / np.linalg.norm(dir_fora)
            perp = np.array([-dir_fora[1], dir_fora[0], 0])
            chips.add(rotulo(p, meio + perp*0.48, GREEN, 30))
        setas = VGroup(*[seta(v, centro, GREEN, largura=5) for v in viz])
        nota_peso = rotulo("número = peso da mensagem", [-2.6, -2.6, 0], GREY_B, 25)
        self.play(LaggedStart(*[GrowArrow(s) for s in setas], lag_ratio=0.2),
                  LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.2), FadeIn(nota_peso), run_time=2.8)
        self.wait(2.2)
        eq = MathTex(r"H' = \sigma\!\left(\tilde{D}^{-1/2}\tilde{A}\tilde{D}^{-1/2} H W\right)", color=YELLOW).scale(0.95)
        eq.move_to([3.4, 1.5, 0])
        nota = rotulo("Ã: arestas + auto-laço\nD̃: grau de cada nó\nW: pesos · σ: ativação", [3.4, -0.25, 0], GREY_B, 25)
        self.play(Write(eq), FadeIn(nota), run_time=2.4)
        self.wait(2.6)
        leg = legenda(self, leg, "rede de citações: artigos viram nós, citações arestas")
        self.play(FadeOut(setas), FadeOut(chips), FadeOut(nota_peso), run_time=0.8)
        # classificação: cores por tema se espalham
        alvos = [BLUE, BLUE, ORANGE, ORANGE, BLUE]
        anims = [n[0].animate.set_fill(c, opacity=0.6).set_stroke(c) for n, c in zip(nos_viz, alvos)]
        anims.append(no_c[0].animate.set_fill(BLUE, opacity=0.65).set_stroke(BLUE))
        self.play(*anims, run_time=2.4)
        leg = legenda(self, leg, "poucos rótulos bastam: o tema se propaga pelo grafo", GREEN)
        self.wait(3.4)
