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



class Topologias(Scene):
    def construct(self):
        abertura(self, "Topologias", Text("quem fala com quem, e a que custo", font_size=32, color=GREY_B))
        n = nota(self, None, "a forma da conversa muda custo e qualidade")
        centros = [[-3.9, 1.55, 0], [3.9, 1.55, 0], [-3.9, -1.45, 0], [3.9, -1.45, 0]]
        nomes = ["pipeline", "orquestrador", "quadro-negro", "rede completa"]
        def nos_em(centro, offsets, cor):
            return VGroup(*[ponto([centro[0]+dx, centro[1]+dy, 0], cor, 0.13) for dx, dy in offsets])
        def arestas(centro, offsets, pares, cor):
            return VGroup(*[linha([centro[0]+offsets[i][0], centro[1]+offsets[i][1], 0],
                                  [centro[0]+offsets[j][0], centro[1]+offsets[j][1], 0], cor, 3, 0.75)
                            for i, j in pares])
        desenhos = []
        off = [(-1.7, 0), (-0.55, 0), (0.55, 0), (1.7, 0)]
        desenhos.append((arestas(centros[0], off, [(0,1),(1,2),(2,3)], BLUE), nos_em(centros[0], off, BLUE)))
        off = [(0, 0.75), (-1.5, -0.55), (0, -0.75), (1.5, -0.55)]
        desenhos.append((arestas(centros[1], off, [(0,1),(0,2),(0,3)], ORANGE), nos_em(centros[1], off, ORANGE)))
        off = [(-1.6, 0.65), (1.6, 0.65), (-1.6, -0.65), (1.6, -0.65)]
        quadro = cx("quadro", centros[2], GREEN, 1.7, 0.8, 28)
        quadro[0].set_fill(BLACK, opacity=1)  # linhas nao atravessam a caixa
        desenhos.append((VGroup(arestas(centros[2], off, [(0,1)], GREEN),
                                *[linha([centros[2][0]+dx, centros[2][1]+dy, 0], centros[2], GREEN, 3, 0.6) for dx, dy in off]),
                         VGroup(nos_em(centros[2], off, GREEN), quadro)))
        off = [(-1.3, 0.7), (1.3, 0.7), (-1.3, -0.7), (1.3, -0.7), (0, 0)]
        pares = [(i, j) for i in range(5) for j in range(i+1, 5)]
        desenhos.append((arestas(centros[3], off, pares, RED), nos_em(centros[3], off, RED)))
        notas = ["pipeline: simples, mas o erro desce a fila",
                 "orquestrador: coordena, mas vira gargalo",
                 "quadro-negro: memória comum, sem chefe",
                 "rede completa: todos falam, todos pagam"]
        anot = tx("cada ponto: um agente", [0, 3.2, 0], GREY_B, 25)
        self.play(FadeIn(anot), run_time=0.6)
        for (ar, nos), nome, centro, texto_nota in zip(desenhos, nomes, centros, notas):
            rot = tx(nome, [centro[0], centro[1] + 1.25, 0], WHITE, 30)
            self.play(FadeIn(rot), Create(ar), FadeIn(nos), run_time=1.7)
            n = nota(self, n, texto_nota)
            self.wait(1.7)
        pulso = ponto([centros[3][0]-1.3, centros[3][1]+0.7, 0], YELLOW, 0.12)
        self.play(FadeIn(pulso), run_time=0.4)
        for destino in ([centros[3][0], centros[3][1], 0], [centros[3][0]+1.3, centros[3][1]-0.7, 0]):
            self.play(pulso.animate.move_to(destino), run_time=1.0)
        n = nota(self, n, "cada mensagem custa tokens: topologia é orçamento", YELLOW)
        self.wait(3.0)
