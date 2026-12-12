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
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura).
    # Blocos irmãos do mesmo diagrama recebem o mesmo w/h nas chamadas.
    # texto centrado linha a linha dentro da caixa (feedback Pepper)
    rotulo = VGroup(*[Text(l, font_size=fs, color=WHITE) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
    largura = max(w, rotulo.width + 0.7)
    altura = max(h, rotulo.height + 0.36)
    caixa = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    return VGroup(caixa, rotulo).move_to(pos)


def tx(txt, pos, cor=WHITE, fs=32):
    return VGroup(*[Text(l, font_size=fs, color=cor) for l in txt.split("\n")]).arrange(DOWN, buff=0.09).move_to(pos)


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



class ARetaEAEstrada(Scene):
    def construct(self):
        abertura(self, "A reta e a estrada", Text("erro sem observação acumula", font_size=32, color=GREY_B))
        n = nota(self, None, "um pequeno desvio de direção, sem correção")
        inicio = ponto([-5.6, -0.6, 0], BLUE, 0.11)
        alvo = VGroup(Circle(radius=0.42, color=GREEN, stroke_width=4),
                      ponto([0, 0, 0], GREEN, 0.1)).move_to([5.4, 1.5, 0])
        rot_alvo = tx("alvo", [5.4, 2.35, 0], GREEN)
        ideal = DashedLine([-5.6, -0.6, 0], [5.4, 1.5, 0], color=GREY_B, stroke_width=3)
        nota_ideal = tx("tracejado: caminho ideal", [-2.2, 0.8, 0], GREY_B, 25)  # perto da linha
        nota_inicio = tx("ponto de partida", [-5.0, -1.45, 0], GREY_B, 25)
        self.play(FadeIn(inicio), FadeIn(alvo), FadeIn(rot_alvo), Create(ideal),
                  FadeIn(nota_ideal), FadeIn(nota_inicio), run_time=1.6)
        self.wait(1.4)
        pts = [[-5.6,-0.6,0],[-3.4,-0.55,0],[-1.2,-0.35,0],[1.0,-0.05,0],[3.2,0.35,0],[5.4,0.75,0]]
        desvios = VGroup(*[linha(pts[i], pts[i+1], RED, 6) for i in range(5)])
        marcos = VGroup(*[ponto(p, RED, 0.07) for p in pts[1:]])
        for seg, m in zip(desvios, marcos):
            self.play(Create(seg), FadeIn(m), run_time=0.9)
            self.wait(0.35)
        erro = linha([5.4, 0.75, 0], [5.4, 1.5, 0], RED, 5)
        rot_erro = tx("erro final", [3.85, 0.3, 0], RED, 28)  # longe do alvo
        self.play(Create(erro), FadeIn(rot_erro), run_time=1.0)
        n = nota(self, n, "cada passo herda o desvio do passo anterior", RED)
        self.wait(2.2)
        self.play(FadeOut(desvios), FadeOut(marcos), FadeOut(erro), FadeOut(rot_erro), run_time=0.8)
        nota_olhos = tx("pontos amarelos:\nobservação e correção", [-3.9, -2.45, 0], GREY_B, 25)
        self.play(FadeIn(nota_olhos), run_time=0.7)
        n = nota(self, n, "agora: observar e corrigir a cada passo", GREEN)
        pts2 = [[-5.6,-0.6,0],[-3.8,-0.35,0],[-3.2,-0.05,0],[-1.4,0.35,0],[-0.8,0.55,0],[1.0,0.95,0],[1.7,1.05,0],[3.5,1.35,0],[5.4,1.5,0]]
        corr = VGroup(*[linha(pts2[i], pts2[i+1], GREEN, 6) for i in range(8)])
        olhos = VGroup(*[ponto(pts2[i], YELLOW, 0.08) for i in (2, 4, 6)])
        for i, seg in enumerate(corr):
            extra = [FadeIn(olhos[i // 2], scale=1.6)] if i % 2 == 1 and i < 7 else []
            self.play(Create(seg), *extra, run_time=0.75)
            self.wait(0.25)
        self.play(Indicate(alvo, color=GREEN, scale_factor=1.25), run_time=1.0)
        n = nota(self, n, "reflexão é realimentação: medir, corrigir, seguir", YELLOW)
        self.wait(3.0)
