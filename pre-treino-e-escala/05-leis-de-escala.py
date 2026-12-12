"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md).
Cabeçalho copiado de scenes/_template.py: o render recebe só o sceneCode."""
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


def _ajusta(texto, largura_max):
    if texto.width > largura_max:
        texto.scale(largura_max / texto.width)
    return texto


def caixa(texto, cor=BLUE, largura=3.2, altura=1.0, fs=32, preenchimento=0.12):
    """Caixa arredondada com texto centrado (nunca sobre setas: rótulo interno).

    Margem interna mínima de 0,35 por lado: se o texto pedir, a caixa cresce
    (largura >= texto.width + 0,7; altura >= texto.height + 0,36) em vez de
    o texto encolher e encostar na borda. Blocos pares de um diagrama devem
    receber a mesma largura/altura (a do maior texto + margem)."""
    if "\n" in texto:
        # Linhas centradas uma a uma (Text multilinha alinha à esquerda).
        t = VGroup(*[Text(linha, font_size=fs, color=WHITE)
                     for linha in texto.split("\n")])
        t.arrange(DOWN, buff=0.14)
    else:
        t = Text(texto, font_size=fs, color=WHITE)
    largura = max(largura, t.width + 0.7)
    altura = max(altura, t.height + 0.36)
    rect = RoundedRectangle(corner_radius=0.15, width=largura, height=altura,
                            color=cor, fill_color=cor, fill_opacity=preenchimento,
                            stroke_width=4)
    return VGroup(rect, t.move_to(rect.get_center()))


def legenda(texto, cor=GREY_B, fs=32):
    """Faixa própria no rodapé, longe do desenho principal."""
    return _ajusta(Text(texto, font_size=fs, color=cor), 12.4).to_edge(DOWN, buff=0.35)


def rotulo(texto, cor=WHITE, fs=32):
    return Text(texto, font_size=fs, color=cor)



class LeisDeEscala(Scene):
    def construct(self):
        abertura(self, "Leis de escala",
                 Text("Kaplan, Chinchilla e a reta em log-log", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 6, 2], x_length=9.5, y_length=5.2,
                    axis_config={"color": GREY_B}).move_to(UP * 0.45)
        rot_x = rotulo("parâmetros N (escala log)", cor=GREY_B, fs=30)
        rot_x.next_to(axes.x_axis, DOWN, buff=0.25).shift(RIGHT * 1.6)
        rot_y = rotulo("perda L (log)", cor=GREY_B, fs=30)
        rot_y.next_to(axes.y_axis, UP, buff=0.2).shift(RIGHT * 0.9)
        nota = legenda("em log-log, a perda desce em linha reta por ordens de magnitude")
        self.play(Create(axes), FadeIn(rot_x), FadeIn(rot_y), FadeIn(nota), run_time=2.2)
        self.wait(0.8)
        reta = axes.plot(lambda x: 5.4 - 0.48 * x, x_range=[0.3, 9.7], color=YELLOW,
                         stroke_width=6)
        pontos = VGroup(*[Dot(axes.c2p(x, 5.4 - 0.48 * x), color=BLUE, radius=0.1)
                          for x in [1, 2.5, 4, 5.5, 7, 8.5]])
        kaplan = rotulo("Kaplan (2020)", cor=BLUE, fs=32)
        kaplan.next_to(pontos[0], UP, buff=0.4).shift(RIGHT * 0.9)
        self.play(Create(reta), run_time=2.6)
        anota_pontos = rotulo("cada ponto: um modelo treinado",
                              cor=GREY_B, fs=25).move_to(LEFT * 2.7 + DOWN * 1.35)
        self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in pontos], lag_ratio=0.25),
                  FadeIn(kaplan), FadeIn(anota_pontos), run_time=2.2)
        self.wait(2.4)
        # Correção Chinchilla: modelo menor, mais dados, perda menor.
        gopher = Dot(axes.c2p(8.6, 2.15), color=RED, radius=0.13)
        t_gopher = rotulo("Gopher: 280B, poucos dados", cor=RED, fs=30)
        t_gopher.move_to(RIGHT * 3.4 + UP * 2.45)
        chinchilla = Dot(axes.c2p(7.4, 1.15), color=GREEN, radius=0.13)
        t_chin = rotulo("Chinchilla: 70B, 1,4T tokens", cor=GREEN, fs=30)
        t_chin.next_to(chinchilla, LEFT, buff=0.35)
        nota2 = legenda("Chinchilla: parâmetros e tokens crescem juntos", fs=34)
        self.play(FadeIn(gopher, scale=0.5), FadeIn(t_gopher),
                  FadeOut(nota), FadeIn(nota2), run_time=1.8)
        self.wait(1.2)
        self.play(FadeIn(chinchilla, scale=0.5), FadeIn(t_chin),
                  FadeOut(anota_pontos), run_time=1.6)
        self.wait(1.6)
        fecho = legenda("regra prática: ≈ 20 tokens por parâmetro  (7B → 140B tokens)",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), run_time=1.2)
        self.wait(4.2)
