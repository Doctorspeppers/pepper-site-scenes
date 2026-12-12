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



class Ponte(Scene):
    def construct(self):
        abertura(self, "Ponte: das ferramentas à memória externa",
                 Text("o agente já age no mundo", font_size=32, color=GREY_B))
        larg = max(Text(l, font_size=28).width for t in ["tool use\nagente chama ferramentas", "e o conhecimento fora\ndos pesos do modelo?"] for l in t.split(chr(10))) + 0.7  # largura da maior linha
        anterior = caixa("tool use\nagente chama ferramentas", cor=GREY_B, largura=larg, altura=1.7, fs=28)
        anterior.move_to(LEFT * 3.55 + UP * 0.7)
        anota_ant = rotulo("post anterior", cor=GREY_B, fs=25)
        anota_ant.next_to(anterior, DOWN, buff=0.3)
        nota = legenda("post anterior: ferramentas dão mãos ao agente")
        self.play(FadeIn(anterior, shift=RIGHT * 0.3), FadeIn(anota_ant),
                  FadeIn(nota), run_time=1.8)
        self.wait(2.0)
        pergunta = caixa("e o conhecimento fora\ndos pesos do modelo?", cor=YELLOW, largura=larg, altura=1.7, fs=28)
        pergunta.move_to(RIGHT * 3.55 + UP * 0.7)
        anota_perg = rotulo("a pergunta deste post", cor=GREY_B, fs=25)
        anota_perg.next_to(pergunta, DOWN, buff=0.3)
        seta = Arrow(anterior.get_right(), pergunta.get_left(),
                     color=YELLOW, buff=0.1, stroke_width=7)
        self.play(GrowArrow(seta), FadeIn(pergunta, shift=LEFT * 0.3),
                  FadeIn(anota_perg), run_time=1.8)
        self.wait(2.0)
        fecho = legenda("agora: RAG — buscar antes de responder", cor=GREEN, fs=34)
        self.play(FadeOut(nota), FadeIn(fecho),
                  Indicate(pergunta, color=YELLOW, scale_factor=1.04), run_time=1.4)
        self.wait(2.6)
