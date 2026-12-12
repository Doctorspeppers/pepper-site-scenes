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



class Emergencia(Scene):
    def construct(self):
        abertura(self, "Emergência",
                 Text("saltos de capacidade ou ilusão de métrica?", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 5, 1], x_length=9.5, y_length=5.0,
                    axis_config={"color": GREY_B}).move_to(UP * 0.55)
        rot_x = rotulo("escala do modelo →", cor=GREY_B, fs=30)
        rot_x.next_to(axes.x_axis, DOWN, buff=0.25).shift(RIGHT * 2.2)
        rot_y = rotulo("valor da métrica", cor=GREY_B, fs=25)
        rot_y.next_to(axes.y_axis, UP, buff=0.2).shift(RIGHT * 1.15)
        nota = legenda("a perda melhora de forma suave e previsível")
        self.play(Create(axes), FadeIn(rot_x), FadeIn(rot_y), FadeIn(nota),
                  run_time=2.0)
        self.wait(0.8)
        suave = axes.plot(lambda x: 0.7 + 3.6 * np.exp(-0.32 * x), x_range=[0.2, 9.8],
                          color=BLUE, stroke_width=6)
        t_suave = rotulo("perda (suave)", cor=BLUE, fs=32)
        t_suave.next_to(axes.c2p(3.4, 0.7 + 3.6 * np.exp(-0.32 * 3.4)), UP + RIGHT, buff=0.35)
        self.play(Create(suave), run_time=2.6)
        self.play(FadeIn(t_suave), run_time=1.0)
        self.wait(1.4)
        # Degrau da métrica de acerto exato.
        degrau = axes.plot(lambda x: 0.45 + 3.4 / (1 + np.exp(-2.6 * (x - 6.2))),
                           x_range=[0.2, 9.8], color=YELLOW, stroke_width=6)
        t_degrau = rotulo("acerto exato (degrau)", cor=YELLOW, fs=32)
        t_degrau.next_to(axes.c2p(8.6, 3.85), UP, buff=0.3)
        nota2 = legenda("mas o acerto da resposta inteira salta de repente", fs=34)
        self.play(Create(degrau), FadeOut(nota), FadeIn(nota2), run_time=2.8)
        self.play(FadeIn(t_degrau), run_time=1.0)
        self.wait(1.6)
        larg_leitura = max(Text(t, font_size=30).width for t in
                           ["leitura 1: algo novo\nnasce da quantidade",
                            "leitura 2: artefato de\nmétrica não linear"]) + 0.7
        romantica = caixa("leitura 1: algo novo\nnasce da quantidade", cor=GREEN,
                          largura=larg_leitura, altura=1.5, fs=30)
        romantica.move_to(LEFT * 3.2 + DOWN * 1.55)
        cetica = caixa("leitura 2: artefato de\nmétrica não linear", cor=RED,
                       largura=larg_leitura, altura=1.5, fs=30)
        cetica.move_to(RIGHT * 3.2 + DOWN * 1.55)
        anota_rom = rotulo("ex.: aritmética, código", cor=GREY_B, fs=25)
        anota_rom.next_to(romantica, DOWN, buff=0.3)
        anota_cet = rotulo("métrica suave mostra progresso", cor=GREY_B, fs=25)
        anota_cet.next_to(cetica, DOWN, buff=0.3)
        self.play(FadeOut(VGroup(axes, suave, degrau, t_suave, t_degrau, rot_x,
                                 rot_y)), run_time=1.0)
        self.play(FadeIn(romantica, shift=UP * 0.3), FadeIn(anota_rom),
                  run_time=1.3)
        self.wait(1.0)
        self.play(FadeIn(cetica, shift=UP * 0.3), FadeIn(anota_cet), run_time=1.3)
        self.wait(1.6)
        fecho = legenda("a curva é lisa; o comportamento útil cruza limiares",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), run_time=1.2)
        self.wait(3.6)
