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



class ODiscoDoAgente(Scene):
    def construct(self):
        abertura(self, "O disco do agente", Text("arquivos sobrevivem à sessão", font_size=32, color=GREY_B))
        n = nota(self, None, "a janela de contexto é memória de curto prazo")
        contexto = RoundedRectangle(corner_radius=0.14, width=4.6, height=4.0, color=BLUE,
                                    fill_color=BLUE, fill_opacity=0.07, stroke_width=3).move_to([-3.5, 0.5, 0])
        rot_ctx = tx("contexto: sessão 1", [-3.5, 2.85, 0], BLUE, 32)
        anot_ctx = tx("some ao fim da sessão", [-3.5, -1.88, 0], GREY_B, 25)
        self.play(Create(contexto), FadeIn(rot_ctx), FadeIn(anot_ctx), run_time=1.2)
        # chips das duas sessoes com a mesma largura (maior texto + 0.7)
        w_chips = max(3.9, max(Text(t, font_size=27).width
                               for t in ["tarefa", "descobertas", "decisões", "pendências"]) + 0.7)
        linhas_ctx = VGroup(*[cx(t, [-3.5, 1.8 - 0.9*i, 0], BLUE, w_chips, 0.65, 27)
                              for i, t in enumerate(["tarefa", "descobertas", "decisões", "pendências"])])
        self.play(LaggedStart(*[FadeIn(l, shift=LEFT*0.3) for l in linhas_ctx], lag_ratio=0.3), run_time=2.0)
        self.wait(1.4)
        arquivo = VGroup(RoundedRectangle(corner_radius=0.1, width=4.6, height=4.0, color=GREEN,
                                          fill_color=GREEN, fill_opacity=0.10, stroke_width=3),
                         tx("notas.md", [0, 0.85, 0], GREEN, 32),
                         tx("descobertas", [0, 0.15, 0], WHITE, 28),
                         tx("decisões", [0, -0.4, 0], WHITE, 28),
                         tx("pendências", [0, -0.95, 0], WHITE, 28)).move_to([3.9, 0.5, 0])
        n = nota(self, n, "o agente escreve o essencial em arquivo", GREEN)
        seta_gravar = seta([-1.15, 0.5, 0], [1.55, 0.5, 0], GREEN)
        anot_gravar = tx("grava", [0.2, 1.02, 0], GREY_B, 25)
        anot_arquivo = tx("fica no disco, entre sessões", [3.9, -1.88, 0], GREY_B, 25)
        self.play(Create(seta_gravar), FadeIn(arquivo, shift=RIGHT*0.3),
                  FadeIn(anot_gravar), FadeIn(anot_arquivo), run_time=1.5)
        self.wait(1.6)
        n = nota(self, n, "a sessão acaba: o contexto se apaga", RED)
        rot_ctx2 = tx("contexto: sessão 2", [-3.5, 2.85, 0], BLUE, 32)
        self.play(FadeOut(linhas_ctx), FadeOut(seta_gravar), FadeOut(anot_gravar),
                  FadeOut(rot_ctx), FadeIn(rot_ctx2), run_time=1.6)
        rot_ctx = rot_ctx2
        self.wait(1.4)
        self.play(Indicate(arquivo, color=GREEN, scale_factor=1.06), run_time=1.1)
        n = nota(self, n, "mas o arquivo permanece, e é relido", GREEN)
        seta_ler = seta([1.55, 0.5, 0], [-1.15, 0.5, 0], YELLOW)
        anot_ler = tx("relê", [0.2, 1.02, 0], GREY_B, 25)
        linhas2 = VGroup(*[cx(t, [-3.5, 1.8 - 0.9*i, 0], GREEN, w_chips, 0.65, 27)
                           for i, t in enumerate(["descobertas", "decisões", "pendências"])])
        self.play(Create(seta_ler), FadeIn(anot_ler), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT*0.3) for l in linhas2], lag_ratio=0.3), run_time=1.8)
        self.wait(1.2)
        n = nota(self, n, "disco é a memória longa do agente", YELLOW)
        self.wait(3.0)
