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



class ModeloBaseVsAssistente(Scene):
    def construct(self):
        abertura(self, "Modelo base vs. assistente",
                 Text("o mesmo modelo, dois comportamentos", font_size=32, color=GREY_B))
        prompt = caixa("Qual é a capital da França?", cor=YELLOW,
                       largura=6.4, altura=1.0, fs=34).move_to(UP * 2.55)
        nota = legenda("o mesmo prompt, enviado a dois modelos")
        self.play(FadeIn(prompt, shift=DOWN * 0.25), FadeIn(nota), run_time=1.6)
        self.wait(1.2)
        t_base = rotulo("modelo base", cor=RED, fs=36).move_to(LEFT * 3.45 + UP * 1.35)
        # Par uniforme: largura do maior texto (o do modelo base) + margem.
        larg_par = Text("Qual é a capital da Alemanha?\n"
                        "Qual é a capital da Itália?\n"
                        "Qual é a capital de Portugal?",
                        font_size=28).width + 0.7
        base = caixa("Qual é a capital da Alemanha?\nQual é a capital da Itália?\nQual é a capital de Portugal?",
                     cor=RED, largura=larg_par, altura=2.3, fs=28)
        base.move_to(LEFT * 3.45 + DOWN * 0.35)
        anota_base = rotulo("sem noção de turno", cor=GREY_B, fs=25)
        anota_base.next_to(base, DOWN, buff=0.3)
        self.play(FadeIn(t_base), FadeIn(base, shift=UP * 0.3),
                  FadeIn(anota_base), run_time=1.8)
        self.wait(1.6)
        nota2 = legenda("o modelo base completa o padrão: uma lista de perguntas", fs=34)
        self.play(FadeOut(nota), FadeIn(nota2), run_time=1.2)
        self.wait(1.6)
        t_assist = rotulo("assistente (pós-treino)", cor=GREEN, fs=36)
        t_assist.move_to(RIGHT * 3.45 + UP * 1.35)
        assist = caixa("Paris.", cor=GREEN, largura=larg_par, altura=2.3, fs=40)
        assist.move_to(RIGHT * 3.45 + DOWN * 0.35)
        anota_assist = rotulo("sabe quando parar", cor=GREY_B, fs=25)
        anota_assist.next_to(assist, DOWN, buff=0.3)
        self.play(FadeIn(t_assist), FadeIn(assist, shift=UP * 0.3),
                  FadeIn(anota_assist), run_time=1.8)
        self.wait(1.6)
        nota3 = legenda("o assistente responde — e para na hora certa", fs=34)
        self.play(FadeOut(nota2), FadeIn(nota3), Indicate(assist, color=GREEN, scale_factor=1.04),
                  run_time=1.6)
        self.wait(1.8)
        fecho = legenda("pós-treino: transformar completador de texto em assistente",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), run_time=1.2)
        self.wait(4.4)
