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



class TresBenchmarksTresOraculos(Scene):
    def construct(self):
        abertura(self, "Três benchmarks, três oráculos", Text("quem julga é o mundo, não a opinião", font_size=32, color=GREY_B))
        n = nota(self, None, "cada benchmark tem um juiz diferente")
        # sigla por extenso logo abaixo do nome, dentro do painel
        paineis = [("SWE-bench", "engenharia de software", -4.3, BLUE, ["testes: OK", "testes: OK", "testes: OK"], "a suíte decide", "corrige código"),
                   ("GAIA", "assistentes gerais de IA", 0, ORANGE, ["resposta exata", "conferida", "letra a letra"], "o gabarito decide", "perguntas com gabarito"),
                   ("WebArena", "arena de sites simulados", 4.3, GREEN, ["estado final", "do site", "simulado"], "o ambiente decide", "navega num site")]
        w_linhas = max(3.2, max(Text(it, font_size=27).width for p in paineis for it in p[4]) + 0.7)
        for nome, expansao, x, cor, itens, juiz, dominio in paineis:
            moldura = RoundedRectangle(corner_radius=0.14, width=3.95, height=3.7, color=cor,
                                       fill_color=cor, fill_opacity=0.07, stroke_width=3).move_to([x, 0.8, 0])
            titulo = tx(nome, [x, 2.27, 0], cor, 33)
            exp = tx(expansao, [x, 1.81, 0], GREY_B, 25)
            if exp.width > 3.5:
                exp.scale_to_fit_width(3.5)
            linhas = VGroup(*[cx(it, [x, 1.2 - 0.85*i, 0], cor, w_linhas, 0.65, 27) for i, it in enumerate(itens)])
            rot_juiz = tx(juiz, [x, -1.38, 0], cor, 25)
            anot = tx(dominio, [x, -1.88, 0], GREY_B, 25)
            self.play(Create(moldura), FadeIn(titulo), FadeIn(exp), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(l, shift=UP*0.25) for l in linhas], lag_ratio=0.3), run_time=1.5)
            self.play(FadeIn(rot_juiz), FadeIn(anot), run_time=0.7)
            self.wait(0.9)
        n = nota(self, n, "nada de juiz opinando: o veredito é verificável", GREEN)
        self.wait(1.8)
        # carimbo em faixa propria abaixo dos paineis: nao cobre chip nem rotulo
        rot_carimbo = tx("número com data!", [0, 0, 0], RED, 32)
        carimbo = VGroup(RoundedRectangle(corner_radius=0.1, width=max(4.4, rot_carimbo.width + 0.7),
                                          height=max(0.8, rot_carimbo.height + 0.36),
                                          color=RED, fill_color=BLACK, fill_opacity=0.92, stroke_width=5),
                         rot_carimbo).move_to([0, -2.62, 0]).rotate(-0.05)
        self.play(FadeIn(carimbo, scale=1.35), run_time=0.9)
        n = nota(self, n, "benchmark envelhece: sempre pergunte a data", RED)
        self.wait(3.0)
