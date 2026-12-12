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


class ContaQuadratica(Scene):
    def construct(self):
        abertura(self, "A conta quadrática", Text("atenção custa O(L²) — e a memória cresce", font_size=32, color=GREY_B))
        def grade(n, cel, centro, cor):
            g = VGroup()
            for i in range(n):
                for j in range(n):
                    q = Square(side_length=cel, color=cor, stroke_width=1.5, fill_color=cor, fill_opacity=0.35)
                    q.move_to([centro[0] + (j - (n-1)/2) * cel, centro[1] + ((n-1)/2 - i) * cel, 0])
                    g.add(q)
            return g
        g1 = grade(4, 0.62, (-3.6, 0.85), BLUE)
        rot1 = rotulo("L tokens → L×L pares", [-3.6, -1.15, 0], BLUE)
        nota = rotulo("célula = par (consulta, chave)", [-3.6, 2.8, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(c) for c in g1], lag_ratio=0.03), FadeIn(rot1), FadeIn(nota), run_time=2.6)
        leg = legenda(self, None, "cada token olha para todos os outros")
        self.wait(2.2)
        g2 = grade(8, 0.62, (-3.6, 0.85), RED)
        rot2 = rotulo("2L tokens → 4× mais pares", [-3.6, -2.35, 0], RED)
        leg = legenda(self, leg, "dobrar o contexto quadruplica a grade", RED)
        self.play(Transform(g1, g2), FadeOut(rot1), FadeIn(rot2), FadeOut(nota), run_time=3.0)
        self.wait(2.4)
        # barra de memória KV cache
        moldura = Rectangle(width=1.5, height=4.6, color=GREY_B).move_to([3.9, 0.7, 0])
        nivel = Rectangle(width=1.34, height=0.9, color=ORANGE, fill_color=ORANGE, fill_opacity=0.8).move_to([3.9, -1.15, 0])
        rot_mem = rotulo("KV cache", [3.9, 3.28, 0], ORANGE, 34)
        nota2 = rotulo("guarda K e V\nde cada token", [3.9, -2.1, 0], GREY_B, 23)
        self.play(Create(moldura), FadeIn(nivel), FadeIn(rot_mem), FadeIn(nota2), run_time=1.8)
        leg = legenda(self, leg, "e o KV cache cresce sem parar com L", ORANGE)
        nivel2 = Rectangle(width=1.34, height=4.3, color=RED, fill_color=RED, fill_opacity=0.8).move_to([3.9, 0.55, 0])
        self.play(Transform(nivel, nivel2), run_time=3.0)
        self.wait(2.6)
        leg = legenda(self, leg, "queremos memória constante e custo linear", GREEN)
        self.wait(3.2)
