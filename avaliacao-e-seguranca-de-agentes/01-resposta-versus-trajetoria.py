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



class RespostaVersusTrajetoria(Scene):
    def construct(self):
        abertura(self, "Resposta versus trajetória", Text("avaliar agentes é avaliar sequências", font_size=32, color=GREY_B))
        n = nota(self, None, "num modelo, avalia-se uma resposta")
        w_par = max(3.0, max(Text(t, font_size=30).width for t in ["pergunta", "resposta"]) + 0.7)
        pergunta = cx("pergunta", [-4.6, 1.6, 0], BLUE, w_par, 0.95, 30)
        resposta = cx("resposta", [-4.6, -0.7, 0], BLUE, w_par, 0.95, 30)
        seta_qa = seta([-4.6, 1.05, 0], [-4.6, -0.15, 0], BLUE)
        self.play(FadeIn(pergunta), run_time=0.8)
        anot_qa = tx("só o destino importa", [-4.6, -1.78, 0], GREY_B, 25)
        self.play(Create(seta_qa), FadeIn(resposta), FadeIn(anot_qa), run_time=1.1)
        self.wait(1.6)
        divisor = DashedLine([-2.2, 2.7, 0], [-2.2, -2.3, 0], color=GREY_B, stroke_width=3)
        self.play(Create(divisor), run_time=0.8)
        n = nota(self, n, "num agente, avalia-se um caminho inteiro no ambiente", YELLOW)
        rng = np.random.default_rng(5)
        caminho_pts = [[-1.2, -1.8, 0], [0.4, -0.9, 0], [1.3, -1.5, 0], [2.6, -0.4, 0],
                       [3.4, 0.7, 0], [4.6, 0.5, 0], [5.6, 1.6, 0]]
        estados = []
        while len(estados) < 14:
            cand = [float(rng.uniform(-1.4, 5.7)), float(rng.uniform(-2.0, 2.25)), 0]
            # ponto de fundo nao colide com o caminho nem com o rotulo do topo
            if min(abs(cand[0] - p[0]) + abs(cand[1] - p[1]) for p in caminho_pts) < 0.85:
                continue
            estados.append(cand)
        nos = VGroup(*[ponto(p, GREY_B, 0.09) for p in estados])
        self.play(LaggedStart(*[FadeIn(x, scale=0.6) for x in nos], lag_ratio=0.1), run_time=1.5)
        rot_estados = tx("estados do ambiente", [2.2, 3.0, 0], GREY_B, 30)
        self.play(FadeIn(rot_estados), run_time=0.7)
        caminho = VGroup(*[linha(caminho_pts[i], caminho_pts[i+1], GREEN, 6) for i in range(6)])
        marcos = VGroup(*[ponto(p, GREEN, 0.1) for p in caminho_pts])
        for seg, m in zip(caminho, marcos):
            self.play(Create(seg), FadeIn(m), run_time=0.8)
            self.wait(0.3)
        desvio = VGroup(linha([2.6, -0.4, 0], [3.9, -1.7, 0], RED, 5),
                        linha([3.9, -1.7, 0], [5.5, -1.9, 0], RED, 5),
                        ponto([5.5, -1.9, 0], RED, 0.11))
        rot_desvio = tx("desvio que se compõe", [4.65, -2.5, 0], RED, 28)
        anot_passo = tx("cada marco: um passo do agente", [-0.95, -2.52, 0], GREY_B, 25)
        self.play(Create(desvio), FadeIn(rot_desvio), FadeIn(anot_passo), run_time=1.3)
        self.wait(1.4)
        n = nota(self, n, "a nota mora na trajetória, não só no destino", GREEN)
        self.wait(3.0)
