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



class OBilheteParaSiMesmo(Scene):
    def construct(self):
        abertura(self, "O bilhete para si mesmo", Text("aprender sem mudar os pesos", font_size=32, color=GREY_B))
        n = nota(self, None, "a rede continua exatamente a mesma")
        rng = np.random.default_rng(4)
        camadas = [[-5.6, y, 0] for y in (1.6, 0.4, -0.8)] + \
                  [[-4.1, y, 0] for y in (2.0, 0.9, -0.2, -1.3)] + \
                  [[-2.6, y, 0] for y in (1.2, 0.0, -1.2)]
        fios = VGroup()
        for a in camadas[:3]:
            for b in camadas[3:7]:
                fios.add(linha(a, b, GREY_B, 2, 0.45))
        for a in camadas[3:7]:
            for b in camadas[7:]:
                fios.add(linha(a, b, GREY_B, 2, 0.45))
        nos = VGroup(*[ponto(p, BLUE, 0.13) for p in camadas])
        self.play(Create(fios), FadeIn(nos), run_time=1.8)
        cadeado = VGroup(RoundedRectangle(corner_radius=0.08, width=0.85, height=0.7,
                                          color=YELLOW, fill_color=YELLOW, fill_opacity=0.25, stroke_width=4),
                         Arc(radius=0.28, start_angle=0, angle=PI, color=YELLOW, stroke_width=5).shift(UP*0.35))
        cadeado.move_to([-4.1, 2.85, 0])
        rot_pesos = tx("pesos congelados", [-4.1, -2.25, 0], YELLOW)
        self.play(FadeIn(cadeado), FadeIn(rot_pesos), run_time=1.0)
        self.wait(1.6)
        n = nota(self, n, "o que muda é o texto que acompanha a tentativa")
        cartao = VGroup(RoundedRectangle(corner_radius=0.12, width=5.0, height=2.5, color=GREEN,
                                         fill_color=GREEN, fill_opacity=0.10, stroke_width=3),
                        tx("reflexão:", [0, 0.85, 0], GREEN, 30),
                        tx("da próxima vez,", [0, 0.3, 0], WHITE, 30),
                        tx("teste antes de responder", [0, -0.25, 0], WHITE, 30),
                        tx("e confira o caso limite", [0, -0.8, 0], WHITE, 30)).move_to([3.3, 1.35, 0])
        self.play(FadeIn(cartao, shift=UP*0.4), run_time=1.2)
        self.wait(2.0)
        contexto = cx("contexto da próxima tentativa", [2.95, -1.7, 0], BLUE, 5.6, 1.0, 27)
        nota_bilhete = tx("o bilhete entra\nno contexto", [-1.65, -1.7, 0], GREY_B, 23)
        self.play(FadeIn(contexto), FadeIn(nota_bilhete), run_time=0.8)
        self.play(cartao.animate.scale(0.75).move_to([3.3, 0.15, 0]), run_time=1.6)
        seta_ctx = seta([3.3, -0.85, 0], [3.3, -1.15, 0], GREEN)
        self.play(Create(seta_ctx), Indicate(contexto, color=GREEN), run_time=1.2)
        self.wait(1.2)
        n = nota(self, n, "aprendizado verbal: memória em linguagem, não em pesos", GREEN)
        self.wait(3.0)
