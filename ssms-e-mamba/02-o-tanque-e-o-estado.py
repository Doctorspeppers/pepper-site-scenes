"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def legenda(scene, antiga, texto, cor=WHITE):
    """Legenda na faixa inferior; substitui a anterior, nunca empilha."""
    nova = Text(texto, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if antiga is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(antiga, shift=DOWN * 0.2), FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova


def no(p, rotulo="", cor=BLUE, r=0.34):
    c = Circle(radius=r, color=cor, fill_color=cor, fill_opacity=0.28, stroke_width=5)
    c.move_to(p)
    g = VGroup(c)
    if rotulo:
        g.add(Text(rotulo, font_size=30, color=WHITE).move_to(p))
    return g


def aresta(a, b, cor=GREY_B, largura=4):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float), color=cor, stroke_width=largura)


def seta(a, b, cor=YELLOW, largura=6, buff=0.4):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float), color=cor,
                 stroke_width=largura, buff=buff, max_tip_length_to_length_ratio=0.18)


def caixa(p, w, h, rotulo, cor=BLUE, fonte=30):
    # margem interna mínima: 0.35 por lado na horizontal, 0.18 na vertical
    texto = Text(rotulo, font_size=fonte, color=WHITE)
    r = RoundedRectangle(width=max(w, texto.width + 0.7),
                         height=max(h, texto.height + 0.36), corner_radius=0.12, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=4).move_to(p)
    return VGroup(r, texto.move_to(p))


def rotulo(texto, p, cor=WHITE, fonte=32):
    return Text(texto, font_size=fonte, color=cor).move_to(p)


class TanqueEEstado(Scene):
    def construct(self):
        abertura(self, "O tanque e o estado", Text("um sistema que lembra: x' = Ax + Bu", font_size=32, color=GREY_B))
        tanque = Rectangle(width=3.6, height=4.2, color=GREY_B, stroke_width=5).move_to([-2.8, 0.35, 0])
        agua = Rectangle(width=3.4, height=1.6, color=BLUE, fill_color=BLUE, fill_opacity=0.65).move_to([-2.8, -0.85, 0])
        rot_x = rotulo("nível = x (estado)", [-2.8, -2.25, 0], BLUE)
        self.play(Create(tanque), FadeIn(agua), FadeIn(rot_x), run_time=2.0)
        leg = legenda(self, None, "o estado x é o nível da água: a memória do sistema")
        self.wait(2.2)
        w_bloco = max(3.2, Text("entrada u", font_size=32).width + 0.7,
                      Text("saída y = Cx", font_size=34).width + 0.7)
        torneira = caixa([-2.8, 3.0, 0], w_bloco, 1.0, "entrada u", GREEN, 32)
        fluxo = seta([-2.8, 2.45, 0], [-2.8, 2.0, 0], GREEN, buff=0.02)
        leg = legenda(self, leg, "a torneira u empurra o nível: termo Bu", GREEN)
        self.play(FadeIn(torneira), GrowArrow(fluxo), run_time=1.8)
        agua2 = Rectangle(width=3.4, height=3.1, color=BLUE, fill_color=BLUE, fill_opacity=0.65).move_to([-2.8, -0.1, 0])
        self.play(Transform(agua, agua2), run_time=2.6)
        self.wait(1.6)
        vazao = seta([-0.85, -1.35, 0], [0.6, -1.35, 0], RED, buff=0.02)
        rot_vazao = rotulo("vazamento A", [1.15, -0.75, 0], RED)
        leg = legenda(self, leg, "o vazamento A puxa o nível de volta", RED)
        self.play(GrowArrow(vazao), FadeIn(rot_vazao), run_time=1.8)
        agua3 = Rectangle(width=3.4, height=2.2, color=BLUE, fill_color=BLUE, fill_opacity=0.65).move_to([-2.8, -0.55, 0])
        self.play(Transform(agua, agua3), run_time=2.4)
        self.wait(1.4)
        medidor = caixa([3.6, 1.5, 0], w_bloco, 1.0, "saída y = Cx", YELLOW, 34)
        seta_m = seta([-0.85, 1.5, 0], [1.9, 1.5, 0], YELLOW, buff=0.02)
        eq = MathTex(r"x' = Ax + Bu, \qquad y = Cx", color=YELLOW).scale(1.0).move_to([3.6, 0.1, 0])
        leg = legenda(self, leg, "lemos o nível sem esvaziar o tanque: y = Cx", YELLOW)
        nota = rotulo("A memória · B entrada · C leitura", [3.6, 2.7, 0], GREY_B, 25)
        nota2 = rotulo("o estado resume todo o passado", [3.6, -1.2, 0], GREY_B, 25)
        self.play(GrowArrow(seta_m), FadeIn(medidor), Write(eq), FadeIn(nota), FadeIn(nota2), run_time=2.6)
        self.wait(3.4)
