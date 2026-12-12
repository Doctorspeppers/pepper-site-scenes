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



class OJogoDaGan(Scene):
    def construct(self):
        abertura(self, "O jogo da GAN",
                 Text("falsificador contra perito", font_size=32, color=GREY_B))
        rng = np.random.default_rng(5)
        z = caixa("ruído z", cor=GREY_B, largura=2.2, altura=1.0, fs=32)
        z.move_to(LEFT * 5.5 + DOWN * 0.9)
        # Gerador e discriminador: mesmo tamanho (maior texto + margem).
        larg_par = max(Text(t, font_size=30).width for t in
                       ["gerador G\n(o falsificador)",
                        "discriminador D\n(o perito)"]) + 0.7
        gerador = caixa("gerador G\n(o falsificador)", cor=RED,
                        largura=larg_par, altura=1.6, fs=30)
        gerador.move_to(LEFT * 2.2 + DOWN * 0.9)
        falso = caixa("amostra\nfalsa G(z)", cor=RED, largura=2.6, altura=1.5, fs=30)
        falso.move_to(RIGHT * 1.5 + DOWN * 0.9)
        real = caixa("amostra\nreal x", cor=GREEN, largura=2.6, altura=1.5, fs=30)
        real.move_to(RIGHT * 1.5 + UP * 1.85)
        discrim = caixa("discriminador D\n(o perito)", cor=BLUE,
                        largura=larg_par, altura=1.6, fs=30)
        discrim.move_to(RIGHT * 4.85 + UP * 0.5)
        setas = VGroup(
            Arrow(z.get_right(), gerador.get_left(), color=GREY_B, buff=0.08, stroke_width=6),
            Arrow(gerador.get_right(), falso.get_left(), color=RED, buff=0.08, stroke_width=6),
            Arrow(falso.get_right(), discrim.get_left() + DOWN * 0.45, color=RED,
                  buff=0.08, stroke_width=6),
            Arrow(real.get_right(), discrim.get_left() + UP * 0.45, color=GREEN,
                  buff=0.08, stroke_width=6),
        )
        anota_z = rotulo("ruído gaussiano", cor=GREY_B, fs=25)
        anota_z.next_to(z, UP, buff=0.28)
        anota_ger = rotulo("aprende a enganar D", cor=GREY_B, fs=25)
        anota_ger.next_to(gerador, DOWN, buff=0.28)
        anota_disc = rotulo("nota: real ou falso?", cor=GREY_B, fs=25)
        anota_disc.next_to(discrim, UP, buff=0.28)
        nota = legenda("D estima a probabilidade de a amostra ser real")
        self.play(FadeIn(z), FadeIn(anota_z), GrowArrow(setas[0]),
                  FadeIn(gerador), FadeIn(anota_ger), FadeIn(nota), run_time=2.2)
        self.play(GrowArrow(setas[1]), FadeIn(falso), run_time=1.6)
        self.wait(0.8)
        self.play(FadeIn(real), GrowArrow(setas[3]), GrowArrow(setas[2]),
                  FadeIn(discrim), FadeIn(anota_disc), run_time=2.2)
        self.wait(1.2)
        # Medidor D(x) subindo a cada rodada.
        trilho = Rectangle(width=5.2, height=0.42, color=GREY_B, stroke_width=3)
        trilho.move_to(LEFT * 2.6 + DOWN * 2.45)
        t_trilho = rotulo("D(G(z))", cor=GREY_B, fs=30).next_to(trilho, LEFT, buff=0.3)
        t_zero = rotulo("0", cor=GREY_B, fs=28).next_to(trilho, DOWN, buff=0.18).shift(LEFT * 2.45)
        t_um = rotulo("1", cor=GREY_B, fs=28).next_to(trilho, DOWN, buff=0.18).shift(RIGHT * 2.45)
        anota_trilho = rotulo("0 = falso · 1 = real", cor=GREY_B, fs=25)
        anota_trilho.next_to(trilho, RIGHT, buff=0.35)
        nota2 = legenda("rodada a rodada, o falso fica mais convincente", fs=34)
        # anota_ger sai: o medidor (e o rótulo do equilíbrio) usa esse espaço.
        self.play(FadeIn(trilho), FadeIn(t_trilho), FadeIn(t_zero), FadeIn(t_um),
                  FadeIn(anota_trilho), FadeOut(anota_ger),
                  FadeOut(nota), FadeIn(nota2), run_time=1.6)

        def marcador(frac, cor):
            m = Dot(trilho.get_left() + RIGHT * (0.15 + frac * 4.9), color=cor, radius=0.16)
            return m

        marca = marcador(0.08, RED)
        self.play(FadeIn(marca, scale=0.5), run_time=1.0)
        self.wait(0.9)
        self.play(Transform(marca, marcador(0.32, YELLOW)),
                  Indicate(gerador, color=RED, scale_factor=1.05), run_time=1.8)
        self.wait(0.9)
        self.play(Transform(marca, marcador(0.5, GREEN)),
                  Indicate(discrim, color=BLUE, scale_factor=1.05), run_time=1.8)
        t_meio = rotulo("equilíbrio: D = 1/2", cor=GREEN, fs=32)
        t_meio.next_to(trilho, UP, buff=0.1).shift(RIGHT * 1.2)
        self.play(FadeIn(t_meio), run_time=1.2)
        self.wait(1.4)
        eq = MathTex(r"\min_G \max_D\; \mathbb{E}_x[\log D(x)]"
                     r" + \mathbb{E}_z[\log(1 - D(G(z)))]",
                     color=YELLOW).scale(0.85).to_edge(DOWN, buff=0.18)
        self.play(FadeOut(nota2), FadeIn(eq), FadeOut(t_zero),
                  FadeOut(t_um), FadeOut(anota_trilho), run_time=1.4)
        self.wait(3.8)
