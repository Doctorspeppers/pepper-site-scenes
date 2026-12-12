"""Ponte entre posts da serie Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md).
Helpers nativos Manim CE: arrange(buff>=0.25), SurroundingRectangle(buff=0.35),
scale_to_fit_width, stretch_to_fit_width/height (so a moldura, texto nao distorce),
next_to e always_redraw para a seta entre os blocos."""
from manim import *
import numpy as np

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def bloco(titulo, detalhe, cor):
    """Titulo+detalhe com arrange; moldura SurroundingRectangle com margem 0.35."""
    t = Text(titulo, font_size=32, color=WHITE)
    d = Text(detalhe, font_size=25, color=GREY_B, line_spacing=1.3)
    for texto in (t, d):
        if texto.width > 4.6:
            texto.scale_to_fit_width(4.6)
    grupo = VGroup(t, d).arrange(DOWN, buff=0.28)
    moldura = SurroundingRectangle(grupo, buff=0.35, corner_radius=0.14,
                                   color=cor, fill_color=cor, fill_opacity=0.16,
                                   stroke_width=3)
    return VGroup(moldura, grupo)


def uniformizar(blocos):
    """Mesma largura/altura para todos: estica so as molduras (match de tamanho
    sem distorcer o texto) e recentra cada grupo na sua moldura."""
    largura = max(b[0].width for b in blocos)
    altura = max(b[0].height for b in blocos)
    for b in blocos:
        b[0].stretch_to_fit_width(largura)
        b[0].stretch_to_fit_height(altura)
        b[1].move_to(b[0].get_center())
    return blocos


def anotacao(txt, cor=GREY_B):
    return Text(txt, font_size=25, color=cor)


def nota(scene, atual, txt, cor=YELLOW):
    nova = Text(txt, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if atual is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(atual, shift=DOWN * 0.15),
                   FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova


class PonteMcpAvaliacao(Scene):
    def construct(self):
        abertura(self, "Do ambiente à confiança", Text("recapitulando o post anterior", font_size=32, color=GREY_B))
        esquerda = bloco("MCP e ambientes", "protocolo de contexto de modelo\no agente ganha ferramentas\ne permissões para agir", BLUE)
        direita = bloco("avaliação e segurança", "medir trajetórias\ne limitar o dano", GREEN)
        uniformizar([esquerda, direita])
        VGroup(esquerda, direita).arrange(RIGHT, buff=1.6).move_to([0, 0.85, 0])
        rotulo_ant = anotacao("onde paramos").next_to(esquerda, UP, buff=0.3)
        rotulo_novo = anotacao("neste post").next_to(direita, UP, buff=0.3)
        anot_esq = anotacao("o ambiente torna o agente capaz").next_to(esquerda, DOWN, buff=0.3)
        anot_dir = anotacao("capaz de quê — e com que risco?").next_to(direita, DOWN, buff=0.3)
        flecha = always_redraw(lambda: Arrow(
            esquerda.get_right(), direita.get_left(), color=YELLOW, buff=0.08,
            stroke_width=6, max_tip_length_to_length_ratio=0.22))
        self.play(FadeIn(esquerda, shift=RIGHT * 0.3), FadeIn(rotulo_ant), run_time=1.0)
        self.play(FadeIn(anot_esq), run_time=0.7)
        self.wait(1.1)
        self.play(FadeIn(flecha), run_time=0.8)
        self.play(FadeIn(direita, shift=RIGHT * 0.3), FadeIn(rotulo_novo), run_time=1.0)
        self.play(FadeIn(anot_dir), run_time=0.7)
        self.wait(1.1)
        n = nota(self, None, "como confiar, verificando?")
        self.wait(1.9)
        cena = VGroup(esquerda, direita, rotulo_ant, rotulo_novo,
                      anot_esq, anot_dir, flecha, n)
        self.play(FadeOut(cena), run_time=0.8)
        fim = Text("último post da frente de IA", font_size=44, color=YELLOW)
        sub = Text("do neurônio ao agente avaliado e cercado", font_size=32, color=GREY_B).next_to(fim, DOWN, buff=0.35)
        self.play(FadeIn(fim, shift=UP * 0.3), FadeIn(sub, shift=UP * 0.3), run_time=1.0)
        self.wait(2.1)
