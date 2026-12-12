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



class Lora(Scene):
    def construct(self):
        abertura(self, "LoRA",
                 Text("ajustar sem reescrever o modelo", font_size=32, color=GREY_B))

        def grade_matriz(linhas, colunas, cor, lado=0.34):
            celulas = VGroup()
            for i in range(linhas):
                for j in range(colunas):
                    celulas.add(Square(side_length=lado, color=cor, fill_color=cor,
                                       fill_opacity=0.55, stroke_width=1.5).move_to(
                                           RIGHT * (j - (colunas - 1) / 2) * (lado + 0.04)
                                           + DOWN * (i - (linhas - 1) / 2) * (lado + 0.04)))
            return celulas

        W = grade_matriz(8, 8, BLUE).move_to(LEFT * 4.35 + UP * 0.85)
        t_W = rotulo("W congelada\n4096 × 4096", cor=BLUE, fs=32)
        t_W.next_to(W, DOWN, buff=0.35)
        mais = rotulo("+", cor=WHITE, fs=44).move_to(LEFT * 2.15 + UP * 0.85)
        B = grade_matriz(8, 2, YELLOW).move_to(LEFT * 1.15 + UP * 0.85)
        t_B = rotulo("B", cor=YELLOW, fs=36).next_to(B, DOWN, buff=0.35)
        vezes = rotulo("×", cor=WHITE, fs=40).move_to(LEFT * 0.25 + UP * 0.85)
        A = grade_matriz(2, 8, YELLOW).move_to(RIGHT * 1.55 + UP * 0.85)
        t_A = rotulo("A", cor=YELLOW, fs=36).next_to(A, DOWN, buff=0.35)
        igual = rotulo("=", cor=WHITE, fs=44).move_to(RIGHT * 3.35 + UP * 0.85)
        dW = DashedVMobject(Square(side_length=3.0, color=GREEN, stroke_width=4))
        dW.move_to(RIGHT * 5.05 + UP * 0.85)
        t_dW = rotulo("ΔW = BA", cor=GREEN, fs=34).next_to(dW, DOWN, buff=0.35)
        nota = legenda("a mudança de pesos vive num subespaço de posto baixo (r = 8)")
        self.play(LaggedStart(*[FadeIn(c) for c in W], lag_ratio=0.02),
                  FadeIn(t_W), FadeIn(nota), run_time=2.6)
        self.wait(1.2)
        anota_B = rotulo("4096 × 8", cor=GREY_B, fs=25)
        anota_B.next_to(t_B, DOWN, buff=0.22)
        anota_A = rotulo("8 × 4096", cor=GREY_B, fs=25)
        anota_A.next_to(t_A, DOWN, buff=0.22)
        anota_dW = rotulo("mesmo tamanho de W", cor=GREY_B, fs=25)
        anota_dW.next_to(t_dW, DOWN, buff=0.22)
        self.play(FadeIn(mais), LaggedStart(*[FadeIn(c) for c in B], lag_ratio=0.05),
                  FadeIn(t_B), FadeIn(anota_B), FadeIn(vezes),
                  LaggedStart(*[FadeIn(c) for c in A], lag_ratio=0.05),
                  FadeIn(t_A), FadeIn(anota_A), run_time=2.8)
        self.wait(1.2)
        self.play(FadeIn(igual), Create(dW), FadeIn(t_dW), FadeIn(anota_dW),
                  run_time=1.8)
        self.wait(1.4)
        contagem = legenda("16,8 milhões de parâmetros  →  ≈ 65 mil treináveis (0,4%)",
                           cor=YELLOW, fs=34)
        self.play(FadeOut(nota), FadeIn(contagem), run_time=1.4)
        self.wait(3.4)
        fecho = legenda("adaptadores de poucos MB, trocáveis sobre o mesmo modelo base",
                        cor=GREEN, fs=34)
        self.play(FadeOut(contagem), FadeIn(fecho), run_time=1.2)
        self.wait(4.4)
