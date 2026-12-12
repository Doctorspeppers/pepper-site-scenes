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



class ColapsoVsBorrao(Scene):
    def construct(self):
        abertura(self, "Colapso de modo vs. borrão",
                 Text("cobertura contra nitidez", font_size=32, color=GREY_B))
        t_gan = rotulo("GAN: colapso de modo", cor=RED, fs=36)
        t_gan.move_to(LEFT * 3.35 + UP * 2.75)
        t_vae = rotulo("VAE: borrão", cor=TEAL, fs=36)
        t_vae.move_to(RIGHT * 3.35 + UP * 2.75)
        nota = legenda("duas falhas opostas, duas filosofias")
        self.play(FadeIn(t_gan), FadeIn(t_vae), FadeIn(nota), run_time=1.6)
        self.wait(0.8)

        def grade_digitos(digitos, centro, borrado):
            grupo = VGroup()
            for i, d in enumerate(digitos):
                linha, coluna = divmod(i, 3)
                pos = centro + RIGHT * (coluna - 1) * 1.55 + DOWN * (linha - 1) * 1.55
                moldura = RoundedRectangle(corner_radius=0.12, width=1.3, height=1.3,
                                           color=GREY_D, stroke_width=2)
                moldura.move_to(pos)
                if borrado:
                    copias = VGroup(*[
                        rotulo(d, cor=WHITE, fs=58).set_opacity(0.32)
                        .move_to(pos + desloc)
                        for desloc in [ORIGIN, RIGHT * 0.07, LEFT * 0.07,
                                       UP * 0.06, DOWN * 0.06]])
                    grupo.add(VGroup(moldura, copias))
                else:
                    grupo.add(VGroup(moldura,
                                     rotulo(d, cor=YELLOW, fs=58).move_to(pos)))
            return grupo

        gan = grade_digitos(["7"] * 9, LEFT * 3.35 + UP * 0.35, borrado=False)
        nota2 = legenda("a GAN gera só “7”s nítidos — e abandona os outros dígitos",
                        fs=34)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in gan], lag_ratio=0.15),
                  FadeOut(nota), FadeIn(nota2), run_time=2.8)
        self.wait(2.6)
        vae = grade_digitos(list("012345678"), RIGHT * 3.35 + UP * 0.35, borrado=True)
        nota3 = legenda("o VAE cobre todos os dígitos — mas borrados", fs=34)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in vae], lag_ratio=0.15),
                  FadeOut(nota2), FadeIn(nota3), run_time=2.8)
        self.wait(1.6)
        rot_gan = rotulo("nítido, sem diversidade", cor=RED, fs=32)
        rot_gan.next_to(gan, DOWN, buff=0.35)
        rot_vae = rotulo("cobre tudo, sem nitidez", cor=TEAL, fs=32)
        rot_vae.next_to(vae, DOWN, buff=0.35)
        self.play(FadeIn(rot_gan), FadeIn(rot_vae), run_time=1.4)
        self.wait(1.6)
        fecho = legenda("a tensão cobertura × nitidez atravessa os modelos generativos",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), run_time=1.2)
        self.wait(5.0)
