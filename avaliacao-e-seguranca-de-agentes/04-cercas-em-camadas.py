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



class CercasEmCamadas(Scene):
    def construct(self):
        abertura(self, "Cercas em camadas", Text("guardrails da entrada ao registro", font_size=32, color=GREY_B))
        n = nota(self, None, "uma ação atravessa cinco portões")
        portoes = [("entrada", BLUE, 0.85, "filtra o pedido"),
                   ("prompt", GREY_B, 0.15, "só um pedido"),
                   ("validação", GREEN, 0.9, "confere a ação"),
                   ("permissão", ORANGE, 0.9, "autoriza ou nega"),
                   ("registro", YELLOW, 0.9, "deixa o rastro")]
        grupos = []
        for i, (nome, cor, opacidade, papel) in enumerate(portoes):
            x = -5.35 + 2.12*i
            barra = Rectangle(width=0.42, height=3.4, color=cor, fill_color=cor,
                              fill_opacity=opacidade, stroke_width=3).move_to([x, 0.55, 0])
            rot = tx(nome, [x, -1.65, 0], cor, 28)
            if rot.width > 1.9:
                rot.scale_to_fit_width(1.9)
            anot = tx(papel, [x, 2.58 + 0.55 * (i % 2), 0], GREY_B, 25)
            if anot.width > 2.0:
                anot.scale_to_fit_width(2.0)
            grupos.append(VGroup(barra, rot, anot))
        for g in grupos:
            self.play(FadeIn(g, shift=UP*0.3), run_time=0.75)
            self.wait(0.35)
        n = nota(self, n, "o portão de prompt é translúcido: é só um pedido", GREY_B)
        self.play(Indicate(grupos[1][0], color=WHITE, scale_factor=1.1), run_time=1.2)
        self.wait(1.4)
        n = nota(self, n, "os sólidos são código: validam, negam, registram", GREEN)
        acao = ponto([-6.3, 0.55, 0], WHITE, 0.14)
        rot_acao = tx("ação", [-6.3, 1.15, 0], WHITE, 30)
        self.play(FadeIn(acao), FadeIn(rot_acao), run_time=0.7)
        for i in range(5):
            x = -5.35 + 2.12*i
            extras = [FadeOut(rot_acao)] if i == 0 else []
            self.play(acao.animate.move_to([x, 0.55, 0]), *extras, run_time=0.95)
            self.play(Indicate(grupos[i][0], scale_factor=1.06), run_time=0.65)
            self.wait(0.3)
        self.play(acao.animate.move_to([5.45, 0.55, 0]), run_time=1.0)
        destino = cx("mundo", [5.45, 1.8, 0], GREEN, 2.0, 0.85, 30)
        self.play(FadeIn(destino), run_time=0.8)
        self.wait(1.2)
        n = nota(self, n, "defesa em profundidade: nenhuma cerca sozinha basta", YELLOW)
        self.wait(3.0)
