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



class Dpo(Scene):
    def construct(self):
        abertura(self, "DPO",
                 Text("o atalho que dispensa o modelo de recompensa",
                      font_size=32, color=GREY_B))
        larg_par = max(Text(t, font_size=32).width for t in
                       ["resposta preferida",
                        "resposta preterida"]) + 0.7
        boa = caixa("resposta preferida", cor=GREEN, largura=larg_par,
                    altura=1.5, fs=32)
        boa.move_to(LEFT * 3.3 + UP * 1.15)
        ruim = caixa("resposta preterida", cor=RED, largura=larg_par,
                     altura=1.5, fs=32)
        ruim.move_to(RIGHT * 3.3 + UP * 1.15)
        anota_boa = rotulo("par escolhido por humanos", cor=GREY_B, fs=25)
        anota_boa.next_to(boa, UP, buff=0.3)
        anota_ruim = rotulo("par rejeitado por humanos", cor=GREY_B, fs=25)
        anota_ruim.next_to(ruim, UP, buff=0.3)
        nota = legenda("pares de preferência, direto na perda")
        self.play(FadeIn(boa, shift=UP * 0.3), FadeIn(anota_boa), FadeIn(nota),
                  run_time=1.6)
        self.wait(0.8)
        self.play(FadeIn(ruim, shift=UP * 0.3), FadeIn(anota_ruim), run_time=1.6)
        self.wait(1.2)
        seta_sobe = Arrow(boa.get_bottom() + DOWN * 0.15 + LEFT * 1.6,
                          boa.get_bottom() + UP * 0.9 + LEFT * 1.6,
                          color=GREEN, buff=0.1, stroke_width=8)
        seta_sobe.shift(DOWN * 1.35)
        t_sobe = rotulo("prob. relativa\nà referência sobe", cor=GREEN, fs=30)
        t_sobe.next_to(seta_sobe, RIGHT, buff=0.3)
        seta_desce = Arrow(ruim.get_bottom() + UP * 0.9 + LEFT * 1.6,
                           ruim.get_bottom() + DOWN * 0.15 + LEFT * 1.6,
                           color=RED, buff=0.1, stroke_width=8)
        seta_desce.shift(DOWN * 1.35)
        t_desce = rotulo("prob. relativa\nà referência desce", cor=RED, fs=30)
        t_desce.next_to(seta_desce, RIGHT, buff=0.3)
        self.play(GrowArrow(seta_sobe), FadeIn(t_sobe), run_time=1.8)
        self.wait(1.0)
        self.play(GrowArrow(seta_desce), FadeIn(t_desce), run_time=1.8)
        self.wait(1.4)
        sem = caixa("sem modelo de recompensa, sem PPO", cor=YELLOW,
                    largura=7.4, altura=0.95, fs=32).move_to(DOWN * 1.85)
        nota2 = legenda("classificação binária sobre pares: simples e estável", fs=34)
        self.play(FadeIn(sem, shift=UP * 0.25), FadeOut(nota), FadeIn(nota2), run_time=1.6)
        self.wait(1.8)
        eq = MathTex(r"\mathcal{L}_{\mathrm{DPO}} = -\log \sigma\left("
                     r"\beta \log \frac{\pi_\theta(y_w)}{\pi_{\mathrm{ref}}(y_w)}"
                     r" - \beta \log \frac{\pi_\theta(y_l)}{\pi_{\mathrm{ref}}(y_l)}"
                     r"\right)", color=YELLOW)
        eq.scale(0.85).to_edge(DOWN, buff=0.3)
        anota_ref = rotulo("referência = modelo SFT congelado",
                           cor=GREY_B, fs=25).move_to(DOWN * 2.6)
        self.play(FadeOut(sem), FadeOut(nota2), FadeIn(eq), FadeIn(anota_ref),
                  run_time=1.6)
        self.wait(2.8)
        fecho = legenda("a referência embutida faz o papel do freio KL",
                        cor=GREEN, fs=34)
        self.play(FadeOut(eq), FadeIn(fecho), FadeOut(anota_ref), run_time=1.2)
        self.wait(2.8)
