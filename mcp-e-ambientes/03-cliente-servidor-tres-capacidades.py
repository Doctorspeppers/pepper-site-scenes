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



class ClienteServidorTresCapacidades(Scene):
    def construct(self):
        abertura(self, "Cliente, servidor, três capacidades", Text("ferramentas, recursos e prompts", font_size=32, color=GREY_B))
        n = nota(self, None, "o cliente pede; o servidor expõe três portas")
        cliente = cx("cliente (agente)", [-4.6, 0.35, 0], BLUE, 3.6, 1.3, 30)
        servidor = RoundedRectangle(corner_radius=0.18, width=4.4, height=4.9, color=GREY_B,
                                    fill_color=GREY_B, fill_opacity=0.06, stroke_width=3).move_to([3.6, 0.25, 0])
        rot_serv = tx("servidor MCP", [3.6, 2.3, 0], WHITE, 32)
        anot_cliente = tx("pede e usa o resultado", [-4.6, -0.85, 0], GREY_B, 25)
        anot_serv = tx("roda junto da ferramenta", [3.6, 3.05, 0], GREY_B, 25)
        self.play(FadeIn(cliente), Create(servidor), FadeIn(rot_serv),
                  FadeIn(anot_cliente), FadeIn(anot_serv), run_time=1.5)
        self.wait(1.2)
        # espacamento maior: a descricao cabe entre uma porta e a seguinte
        portas = [("ferramentas", ORANGE, 1.55, "agir no mundo"),
                  ("recursos", GREEN, 0.2, "ler dados"),
                  ("prompts", YELLOW, -1.15, "modelos prontos")]
        w_portas = max(3.4, max(Text(p[0], font_size=30).width for p in portas) + 0.7)
        for nome, cor, y, descricao in portas:
            porta = cx(nome, [3.6, y, 0], cor, w_portas, 0.85, 30)
            rot_desc = tx(descricao, [3.6, y - 0.68, 0], cor, 25)
            self.play(FadeIn(porta, shift=LEFT*0.3), FadeIn(rot_desc), run_time=1.0)
            ida = seta([-2.7, y, 0], [1.75, y, 0], cor)
            self.play(Create(ida), run_time=0.9)
            volta = seta([1.75, y - 0.32, 0], [-2.7, y - 0.32, 0], cor, 4)
            self.play(Create(volta), run_time=0.9)
            self.play(FadeOut(ida), FadeOut(volta), run_time=0.5)
            self.wait(0.5)
        n = nota(self, n, "requisição e resposta atravessam a mesma porta", YELLOW)
        self.wait(2.0)
        n = nota(self, n, "três capacidades, um contrato só", GREEN)
        self.wait(3.0)
