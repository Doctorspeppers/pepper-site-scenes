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



class Reparametrizacao(Scene):
    def construct(self):
        abertura(self, "Reparametrização",
                 Text("tirar o acaso do caminho do gradiente", font_size=32, color=GREY_B))
        # Fileira uniforme: os 4 blocos com a largura do maior texto + margem
        # e a mesma altura; o papel de cada um vai na anotação abaixo.
        textos = ["x", "encoder", "μ(x),  σ(x)", "ε ~ N(0, I)"]
        larg_bloco = max(Text(t, font_size=32).width for t in textos) + 0.7
        centros = [LEFT * 4.95, LEFT * 1.65, RIGHT * 1.65, RIGHT * 4.95]
        x = caixa(textos[0], cor=GREY_B, largura=larg_bloco, altura=1.15, fs=32)
        x.move_to(centros[0] + UP * 1.5)
        enc = caixa(textos[1], cor=BLUE, largura=larg_bloco, altura=1.15, fs=32)
        enc.move_to(centros[1] + UP * 1.5)
        musig = caixa(textos[2], cor=TEAL, largura=larg_bloco, altura=1.15, fs=32)
        musig.move_to(centros[2] + UP * 1.5)
        eps = caixa(textos[3], cor=YELLOW, largura=larg_bloco, altura=1.15, fs=32)
        eps.move_to(centros[3] + UP * 1.5)
        anotacoes = VGroup(*[
            rotulo(t, cor=GREY_B, fs=25).next_to(b, DOWN, buff=0.28)
            for t, b in zip(["imagem de entrada", "rede que codifica",
                             "média e desvio",
                             "acaso isolado"],
                            [x, enc, musig, eps])])
        setas = VGroup(Arrow(x.get_right(), enc.get_left(), color=GREY_B, buff=0.12,
                             stroke_width=6),
                       Arrow(enc.get_right(), musig.get_left(), color=GREY_B, buff=0.12,
                             stroke_width=6))
        nota = legenda("o encoder produz média e desvio, não um ponto")
        self.play(FadeIn(x), FadeIn(anotacoes[0]), GrowArrow(setas[0]),
                  FadeIn(enc), FadeIn(anotacoes[1]), FadeIn(nota), run_time=2.0)
        self.play(GrowArrow(setas[1]), FadeIn(musig), FadeIn(anotacoes[2]),
                  run_time=1.6)
        self.wait(1.2)
        self.play(FadeIn(eps, shift=DOWN * 0.3), FadeIn(anotacoes[3]),
                  run_time=1.6)
        self.wait(1.2)
        eq = MathTex(r"z = \mu_\phi(x) + \sigma_\phi(x) \odot \epsilon",
                     color=YELLOW).scale(1.25).move_to(DOWN * 0.55)
        nota2 = legenda("amostrar vira uma operação diferenciável em μ e σ", fs=34)
        self.play(Write(eq), FadeOut(nota), FadeIn(nota2), run_time=2.2)
        self.wait(1.6)
        exemplo = MathTex(r"\mu = 2,\quad \sigma = 0{,}5,\quad \epsilon = 1{,}2"
                          r"\;\Rightarrow\; z = 2 + 0{,}5 \times 1{,}2 = 2{,}6",
                          color=GREEN).scale(1.05).move_to(DOWN * 1.95)
        self.play(Write(exemplo), run_time=2.2)
        self.wait(1.8)
        volta = Arrow(RIGHT * 2.6 + DOWN * 0.55, LEFT * 2.7 + DOWN * 0.55,
                      color=GREEN, buff=0.2, stroke_width=6)
        volta.shift(DOWN * 0.75)
        t_volta = rotulo("o gradiente flui de volta", cor=GREEN, fs=30)
        t_volta.next_to(volta, DOWN, buff=0.25)
        self.play(FadeOut(exemplo), GrowArrow(volta), FadeIn(t_volta), run_time=1.8)
        self.wait(1.6)
        fecho = legenda("mudar μ muda z proporcionalmente: é tudo que o backprop pede",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), run_time=1.2)
        self.wait(3.0)
