"""Cena da serie Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def cx(txt, pos, cor=BLUE, w=2.6, h=0.95, fs=30):
    rotulo = Text(txt, font_size=fs, color=WHITE)
    # margem interna minima: 0.35 por lado (largura) e 0.18 por lado (altura)
    largura = max(w, rotulo.width + 0.7)
    altura = max(h, rotulo.height + 0.36)
    caixa = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    return VGroup(caixa, rotulo).move_to(pos)


def tx(txt, pos, cor=WHITE, fs=32):
    return Text(txt, font_size=fs, color=cor).move_to(pos)


def linha(a, b, cor=GREY_B, w=4, op=1.0):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float),
                color=cor, stroke_width=w, stroke_opacity=op)


def seta(a, b, cor=GREY_B, w=5):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float),
                 color=cor, buff=0.05, stroke_width=w,
                 max_tip_length_to_length_ratio=0.18)


def ponto(pos, cor=YELLOW, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)


def curva(pts, cor=BLUE, w=5, op=1.0):
    c = VMobject(color=cor, stroke_width=w, stroke_opacity=op)
    c.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    return c


def nota(scene, atual, txt, cor=GREY_B):
    nova = Text(txt, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if atual is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(atual, shift=DOWN * 0.15),
                   FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova



class ODialDaAutonomia(Scene):
    def construct(self):
        abertura(self, "O dial da autonomia", Text("autonomia graduada, não liga-desliga", font_size=32, color=GREY_B))
        n = nota(self, None, "autonomia não é um interruptor: é um dial")
        centro = np.array([-2.2, -0.9, 0], dtype=float)
        arco = Arc(radius=2.5, start_angle=0.15, angle=PI - 0.3, color=GREY_B, stroke_width=6).move_to(centro + [0, 1.25, 0])
        self.play(Create(arco), run_time=1.5)
        niveis = [("sugere", 2.85), ("revisa", 2.05), ("executa", 1.15), ("executa e audita", 0.3)]
        desloc = {"sugere": [-0.62, 0.12], "revisa": [-0.1, 0.38],
                  "executa": [0.18, 0.38], "executa e audita": [0.12, -1.08]}
        for nome, ang in niveis:
            pos = centro + np.array([3.05*np.cos(ang), 3.05*np.sin(ang), 0])
            pos = pos + np.array([*desloc[nome], 0])  # rotulo fora do arco e da marca
            marca = ponto(centro + np.array([2.5*np.cos(ang), 2.5*np.sin(ang), 0]), YELLOW, 0.09)
            rot = tx(nome, pos, WHITE, 28)
            self.play(FadeIn(marca), FadeIn(rot), run_time=0.75)
            self.wait(0.35)
        ponteiro = seta(centro, centro + np.array([2.2*np.cos(2.85), 2.2*np.sin(2.85), 0]), RED, 7)
        eixo = ponto(centro, WHITE, 0.13)
        self.play(Create(ponteiro), FadeIn(eixo), run_time=1.0)
        self.wait(1.4)
        n = nota(self, n, "três pesos empurram o ponteiro")
        pesos = [("custo do erro", RED, 2.05, "erro caro pede freio"),
                 ("reversibilidade", GREEN, 0.55, "dá para desfazer?"),
                 ("evidência", BLUE, -0.95, "histórico de acertos")]
        w_pesos = max(3.9, max(Text(p[0], font_size=29).width for p in pesos) + 0.7)
        caixas_peso = []
        for nome, cor, y, papel in pesos:
            caixa_peso = cx(nome, [4.65, y, 0], cor, w_pesos, 0.9, 29)
            caixas_peso.append(caixa_peso)
            anot = tx(papel, [4.65, y - 0.7, 0], GREY_B, 25)
            self.play(FadeIn(caixa_peso, shift=RIGHT*0.3), FadeIn(anot), run_time=0.9)
            self.wait(0.5)
        for ang, texto_nota in [(2.05, "erro barato e reversível: pode avançar"),
                                (1.15, "evidência forte sustenta mais autonomia"),
                                (0.3, "no máximo, executa: mas tudo auditado")]:
            novo = seta(centro, centro + np.array([2.2*np.cos(ang), 2.2*np.sin(ang), 0]), RED, 7)
            self.play(Transform(ponteiro, novo), run_time=1.7)
            n = nota(self, n, texto_nota)
            self.wait(1.5)
        n = nota(self, n, "autonomia se ganha com evidência, tarefa a tarefa", GREEN)
        self.wait(3.0)
