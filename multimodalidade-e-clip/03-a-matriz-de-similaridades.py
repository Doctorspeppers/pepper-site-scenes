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


class MatrizDeSimilaridades(Scene):
    def construct(self):
        abertura(self, "A matriz de similaridades", Text("aprendizado contrastivo num lote", font_size=32, color=GREY_B))
        N = 5
        cel = 0.92
        origem = np.array([-1.85, 2.45, 0])
        celulas = VGroup()
        for i in range(N):
            for j in range(N):
                diag = (i == j)
                q = Square(side_length=cel, color=GREY_B, stroke_width=2,
                           fill_color=GREEN if diag else RED, fill_opacity=0.25 if diag else 0.35)
                q.move_to(origem + np.array([j * cel, -i * cel, 0]))
                celulas.add(q)
        rot_linhas = VGroup(*[rotulo(f"foto {i+1}", origem + np.array([-1.55, -i * cel, 0]), BLUE) for i in range(N)])
        rot_cols = VGroup(*[rotulo(f"t{j+1}", origem + np.array([j * cel, 0.85, 0]), ORANGE, 30) for j in range(N)])
        nota = rotulo("linha = foto\ncoluna = texto\ncélula = cosseno", [3.85, 0.85, 0], GREY_B, 25)
        self.play(FadeIn(rot_linhas), FadeIn(rot_cols), FadeIn(nota), run_time=1.6)
        self.play(LaggedStart(*[FadeIn(c) for c in celulas], lag_ratio=0.04), run_time=2.8)
        leg = legenda(self, None, "cada célula: produto interno foto × texto")
        self.wait(2.4)
        leg = legenda(self, leg, "os pares certos moram na diagonal", GREEN)
        diag_cells = [celulas[i * N + i] for i in range(N)]
        self.play(*[c.animate.set_fill(GREEN, opacity=0.95) for c in diag_cells], run_time=2.2)
        self.wait(2.2)
        leg = legenda(self, leg, "treinar = acender a diagonal e apagar o resto")
        fora = [celulas[i * N + j] for i in range(N) for j in range(N) if i != j]
        self.play(*[c.animate.set_fill(RED, opacity=0.06) for c in fora], run_time=2.6)
        self.wait(2.2)
        nota2 = rotulo("negativos vêm\ndo próprio lote", [3.85, -1.55, 0], GREY_B, 25)
        leg = legenda(self, leg, "N fotos geram N positivos e N²−N negativos de graça", YELLOW)
        self.play(FadeIn(nota2), run_time=0.9)
        self.play(*[Indicate(c, color=GREEN, scale_factor=1.12) for c in diag_cells], run_time=2.4)
        self.wait(3.2)
