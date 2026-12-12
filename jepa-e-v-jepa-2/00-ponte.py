"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md).
Ponte entre posts com helpers nativos do Manim CE: SurroundingRectangle
(caixa com margem), arrange com buff>=0.25, match_width/match_height
(blocos do mesmo tamanho) e scale_to_fit_width (teto de largura).
always_redraw/TransformMatchingTex não se aplicam: sem rótulo móvel nem
equação nesta cena."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    if t.width > 12.4:
        t.scale_to_fit_width(12.4)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def bloco(texto, cor):
    """Caixa nativa: SurroundingRectangle com margem de 0,35 ao redor do
    texto (linhas centradas com arrange, respiro 0,25)."""
    t = VGroup(*[Text(linha, font_size=32, color=WHITE)
                 for linha in texto.split("\n")]).arrange(DOWN, buff=0.25)
    rect = SurroundingRectangle(t, color=cor, buff=0.35, corner_radius=0.15,
                                fill_color=cor, fill_opacity=0.12,
                                stroke_width=4)
    return VGroup(rect, t)


def legenda(texto, cor=GREY_B, fs=32):
    """Faixa própria no rodapé, com teto de largura nativo."""
    t = Text(texto, font_size=fs, color=cor)
    if t.width > 12.4:
        t.scale_to_fit_width(12.4)
    return t.to_edge(DOWN, buff=0.35)


def rotulo(texto, cor=GREY_B, fs=25):
    return Text(texto, font_size=fs, color=cor)



class Ponte(Scene):
    def construct(self):
        abertura(self, "Ponte: do Dreamer ao JEPA",
                 Text("o que, afinal, vale prever?", font_size=32, color=GREY_B))
        anterior = bloco("world models e Dreamer\ntreinar na imaginação", GREY_B)
        pergunta = bloco("e se prever pixels\nfor o alvo errado?", YELLOW)
        # Blocos do mesmo tamanho (o do maior texto + margem), sem
        # distorcer o texto: só os retângulos igualam largura/altura.
        ref = Rectangle(width=max(anterior[0].width, pergunta[0].width),
                        height=max(anterior[0].height, pergunta[0].height))
        for b in (anterior, pergunta):
            b[0].match_width(ref)
            b[0].match_height(ref)
            b[1].move_to(b[0].get_center())
        # Respiro de 1,0 entre as caixas: a seta tem comprimento visível.
        VGroup(anterior, pergunta).arrange(RIGHT, buff=1.0).move_to(UP * 0.7)
        anota_ant = rotulo("post anterior").next_to(anterior, DOWN, buff=0.3)
        nota = legenda("post anterior: dinâmica latente, mas ainda reconstruindo pixels")
        self.play(FadeIn(anterior, shift=RIGHT * 0.3), FadeIn(anota_ant),
                  FadeIn(nota), run_time=1.8)
        self.wait(2.0)
        anota_perg = rotulo("a pergunta deste post").next_to(pergunta, DOWN, buff=0.3)
        seta = Arrow(anterior.get_right(), pergunta.get_left(),
                     color=YELLOW, buff=0.1, stroke_width=7)
        self.play(GrowArrow(seta), FadeIn(pergunta, shift=LEFT * 0.3),
                  FadeIn(anota_perg), run_time=1.8)
        self.wait(2.0)
        fecho = legenda("agora: JEPA — prever representações, não pixels", cor=GREEN, fs=34)
        self.play(FadeOut(nota), FadeIn(fecho),
                  Indicate(pergunta, color=YELLOW, scale_factor=1.04),
                  run_time=1.4)
        self.wait(2.6)
