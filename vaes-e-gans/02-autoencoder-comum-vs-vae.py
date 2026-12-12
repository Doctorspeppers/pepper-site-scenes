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



class AutoencoderComumVsVae(Scene):
    def construct(self):
        abertura(self, "Autoencoder comum vs. VAE",
                 Text("pontos isolados contra distribuições que se sobrepõem",
                      font_size=32, color=GREY_B))
        rng = np.random.default_rng(11)
        moldura_e = Rectangle(width=5.4, height=4.6, color=GREY_D, stroke_width=3)
        moldura_e.move_to(LEFT * 3.35 + UP * 0.55)
        moldura_d = Rectangle(width=5.4, height=4.6, color=GREY_D, stroke_width=3)
        moldura_d.move_to(RIGHT * 3.35 + UP * 0.55)
        t_e = rotulo("autoencoder comum", cor=RED, fs=34).next_to(moldura_e, UP, buff=0.3)
        t_d = rotulo("VAE", cor=GREEN, fs=34).next_to(moldura_d, UP, buff=0.3)
        centros = [(-4.9, 1.9), (-2.1, 1.7), (-3.6, 0.1), (-5.0, -1.2), (-2.0, -1.3)]
        pontos = VGroup()
        for cx, cy in centros:
            for _ in range(7):
                pontos.add(Dot(RIGHT * (cx + rng.normal(0, 0.16))
                               + UP * (cy + rng.normal(0, 0.16)),
                               color=BLUE, radius=0.08))
        nota = legenda("códigos como pontos: entre eles, buracos")
        self.play(Create(moldura_e), Create(moldura_d), FadeIn(t_e), FadeIn(t_d),
                  FadeIn(nota), run_time=2.0)
        anota_ponto = rotulo("código = 1 ponto", cor=GREY_B, fs=25)
        anota_ponto.next_to(moldura_e, DOWN, buff=0.3)
        anota_dist = rotulo("código = distribuição", cor=GREY_B, fs=25)
        anota_dist.next_to(moldura_d, DOWN, buff=0.3)
        self.play(LaggedStart(*[FadeIn(p) for p in pontos], lag_ratio=0.03),
                  FadeIn(anota_ponto), run_time=2.2)
        self.wait(1.0)
        buraco = VGroup(Circle(radius=0.34, color=RED, stroke_width=5),
                        Line(LEFT * 0.24 + DOWN * 0.24, RIGHT * 0.24 + UP * 0.24,
                             color=RED, stroke_width=5))
        buraco.move_to(LEFT * 3.45 + UP * 1.05)
        t_buraco = rotulo("amostrar aqui:\nlixo", cor=RED, fs=30)
        t_buraco.next_to(buraco, RIGHT, buff=0.3)
        self.play(FadeIn(buraco, scale=0.6), FadeIn(t_buraco), run_time=1.6)
        self.wait(2.4)
        elipses = VGroup()
        for cx, cy in centros:
            elipses.add(Ellipse(width=2.3, height=1.35, color=GREEN, fill_color=GREEN,
                                fill_opacity=0.22, stroke_width=3)
                        .move_to(RIGHT * (cx + 6.7) + UP * cy))
        centros_d = VGroup(*[Dot(RIGHT * (cx + 6.7) + UP * cy, color=GREEN, radius=0.08)
                             for cx, cy in centros])
        nota2 = legenda("no VAE, cada código é uma gaussiana: o espaço se preenche",
                        fs=34)
        self.play(LaggedStart(*[FadeIn(e) for e in elipses], lag_ratio=0.25),
                  FadeIn(centros_d), FadeIn(anota_dist), FadeOut(nota), FadeIn(nota2),
                  run_time=3.0)
        self.wait(1.4)
        amostra = Dot(RIGHT * 3.25 + UP * 1.05, color=YELLOW, radius=0.14)
        t_amostra = rotulo("amostra válida", cor=YELLOW, fs=30)
        t_amostra.next_to(amostra, RIGHT, buff=0.3)
        self.play(FadeIn(amostra, scale=0.5), FadeIn(t_amostra), run_time=1.4)
        self.wait(1.6)
        fecho = legenda("sobreposição = espaço latente navegável, sem buracos",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), run_time=1.2)
        self.wait(4.4)
