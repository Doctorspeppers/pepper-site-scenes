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



class BertVsGpt(Scene):
    def construct(self):
        abertura(self, "BERT vs. GPT",
                 Text("dois caminhos de pré-treino em 2018", font_size=32, color=GREY_B))

        def grade(causal, cor):
            celulas = VGroup()
            for i in range(5):
                for j in range(5):
                    ativa = (j <= i) if causal else True
                    celulas.add(Square(side_length=0.52,
                                       color=cor if ativa else GREY_D,
                                       fill_color=cor if ativa else GREY_D,
                                       fill_opacity=0.8 if ativa else 0.25,
                                       stroke_width=2).move_to(
                                           RIGHT * (j - 2) * 0.56 + DOWN * (i - 2) * 0.56))
            return celulas

        bert = grade(False, BLUE).move_to(LEFT * 3.3 + UP * 0.55)
        gpt = grade(True, YELLOW).move_to(RIGHT * 3.3 + UP * 0.55)
        t_bert = rotulo("BERT (encoder)", cor=BLUE, fs=36).next_to(bert, UP, buff=0.35)
        t_gpt = rotulo("GPT (decoder causal)", cor=YELLOW, fs=36).next_to(gpt, UP, buff=0.35)
        nota = legenda("linhas: quem olha · colunas: para quem olha")
        self.play(FadeIn(t_bert), FadeIn(t_gpt),
                  LaggedStart(*[FadeIn(c) for c in bert], lag_ratio=0.03),
                  LaggedStart(*[FadeIn(c) for c in gpt], lag_ratio=0.03),
                  FadeIn(nota), run_time=3.2)
        self.wait(2.4)
        larg_ex = max(Text(t, font_size=30).width for t in
                      ["o gato subiu no [MASK]", "o gato subiu no → ?"]) + 0.7
        ex_bert = caixa("o gato subiu no [MASK]", cor=BLUE, largura=larg_ex,
                        altura=0.9, fs=30).next_to(bert, DOWN, buff=0.45)
        ex_gpt = caixa("o gato subiu no → ?", cor=YELLOW, largura=larg_ex,
                       altura=0.9, fs=30).next_to(gpt, DOWN, buff=0.45)
        anota_bert = rotulo("bom p/ classificar e extrair", cor=GREY_B, fs=25)
        anota_bert.next_to(ex_bert, DOWN, buff=0.3)
        anota_gpt = rotulo("bom p/ gerar texto livre", cor=GREY_B, fs=25)
        anota_gpt.next_to(ex_gpt, DOWN, buff=0.3)
        self.play(FadeIn(ex_bert, shift=UP * 0.25), run_time=1.2)
        self.wait(1.0)
        self.play(FadeIn(ex_gpt, shift=UP * 0.25), run_time=1.2)
        self.wait(1.4)
        nota2 = legenda("BERT enxerga os dois lados; o GPT, só o passado", fs=34)
        self.play(FadeOut(nota), FadeIn(nota2), FadeIn(anota_bert), FadeIn(anota_gpt),
                  run_time=1.2)
        self.wait(3.2)
        fecho = legenda("gerar exige compreender: a aposta que venceu foi a do GPT",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), Indicate(gpt, color=YELLOW, scale_factor=1.04),
                  run_time=1.6)
        self.wait(4.2)
