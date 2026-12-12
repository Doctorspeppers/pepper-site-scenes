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



class ADescricaoEAInterface(Scene):
    def construct(self):
        abertura(self, "A descrição é a interface", Text("o modelo lê a documentação ao vivo", font_size=32, color=GREY_B))
        n = nota(self, None, "ninguém treinou o modelo nesta ferramenta")
        linhas_cartao = [tx("buscar_arquivo", [0, 1.05, 0], ORANGE, 34),
                         tx("procura texto nos arquivos", [0, 0.4, 0], WHITE, 28),
                         tx("do projeto e devolve trechos", [0, -0.08, 0], WHITE, 28),
                         tx("entrada: consulta (texto)", [0, -0.75, 0], GREY_B, 27),
                         tx("saída: lista de trechos", [0, -1.18, 0], GREY_B, 27)]
        largura_cartao = max(l.width for l in linhas_cartao) + 0.7
        cartao = VGroup(RoundedRectangle(corner_radius=0.14, width=largura_cartao, height=3.6,
                                         color=ORANGE, fill_color=ORANGE, fill_opacity=0.09,
                                         stroke_width=3),
                        *linhas_cartao).move_to([-3.6, 0.55, 0])
        anot_cartao = tx("é o manual que o modelo lê", [-3.6, -1.62, 0], GREY_B, 25)
        self.play(FadeIn(cartao, shift=UP*0.4), FadeIn(anot_cartao), run_time=1.3)
        self.wait(2.0)
        n = nota(self, n, "nome, descrição e esquema: é isso que o modelo lê")
        for i in range(3):
            self.play(Indicate(cartao[1 + i], color=YELLOW, scale_factor=1.1), run_time=0.9)
            self.wait(0.45)
        # paineis lado a lado com o mesmo tamanho
        contexto = VGroup(RoundedRectangle(corner_radius=0.14, width=largura_cartao, height=3.6, color=BLUE,
                                           fill_color=BLUE, fill_opacity=0.07, stroke_width=3),
                          tx("janela de contexto", [0, 1.35, 0], BLUE, 30)).move_to([3.7, 0.75, 0])
        anot_ctx = tx("tudo que o modelo vê agora", [3.7, 2.92, 0], GREY_B, 25)
        self.play(FadeIn(contexto), FadeIn(anot_ctx), run_time=0.9)
        self.play(cartao.animate.scale(0.66).move_to([3.7, 0.25, 0]),
                  FadeOut(anot_cartao), run_time=1.7)
        self.wait(1.2)
        n = nota(self, n, "do cartão lido nasce a chamada, já no formato certo", GREEN)
        chamada = cx("buscar_arquivo(consulta)", [0.2, -2.15, 0], GREEN, 5.4, 0.8, 29)
        seta_chamada = seta([2.6, -1.05, 0], [1.4, -1.7, 0], GREEN)
        self.play(Create(seta_chamada), FadeIn(chamada, shift=DOWN*0.3), run_time=1.3)
        self.wait(1.4)
        n = nota(self, n, "documentação virou interface executável", YELLOW)
        self.wait(3.0)
