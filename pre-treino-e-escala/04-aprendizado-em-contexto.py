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



class AprendizadoEmContexto(Scene):
    def construct(self):
        abertura(self, "Aprendizado em contexto",
                 Text("aprender sem tocar nos pesos", font_size=32, color=GREY_B))
        linhas_txt = ["casa  →  house", "gato  →  cat", "livro  →  ?"]
        prompt = VGroup()
        for i, txt in enumerate(linhas_txt):
            cor = YELLOW if "?" in txt else GREY_B
            prompt.add(caixa(txt, cor=cor, largura=3.9, altura=0.95, fs=34)
                       .move_to(LEFT * 3.9 + UP * (1.9 - i * 1.3)))
        t_prompt = rotulo("prompt", cor=GREY_B, fs=32).next_to(prompt, UP, buff=0.35)
        nota = legenda("alguns exemplos no prompt bastam para definir a tarefa")
        self.play(FadeIn(t_prompt),
                  LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in prompt],
                              lag_ratio=0.4), FadeIn(nota), run_time=3.2)
        self.wait(1.4)
        modelo = caixa("modelo\n175 bilhões de parâmetros", cor=BLUE,
                       largura=4.4, altura=2.0, fs=32).move_to(RIGHT * 3.4 + UP * 1.15)
        seta = Arrow(prompt.get_right() + RIGHT * 0.15, modelo.get_left(),
                     color=YELLOW, buff=0.25, stroke_width=6)
        anota_prompt = rotulo("exemplos só no contexto", cor=GREY_B, fs=25)
        anota_prompt.next_to(prompt, DOWN, buff=0.3)
        anota_modelo = rotulo("mesmo modelo p/ toda tarefa", cor=GREY_B, fs=25)
        anota_modelo.next_to(modelo, UP, buff=0.3)
        self.play(GrowArrow(seta), FadeIn(modelo, shift=LEFT * 0.3),
                  FadeIn(anota_prompt), FadeIn(anota_modelo), run_time=1.8)
        self.wait(1.0)
        # Cadeado desenhado: corpo + arco, abaixo do modelo, longe da seta.
        corpo = RoundedRectangle(corner_radius=0.1, width=0.85, height=0.65,
                                 color=YELLOW, fill_color=YELLOW, fill_opacity=0.85)
        arco = Arc(radius=0.3, start_angle=0, angle=PI, color=YELLOW, stroke_width=7)
        arco.next_to(corpo, UP, buff=-0.05)
        cadeado = VGroup(corpo, arco).move_to(RIGHT * 1.9 + DOWN * 0.75)
        t_cadeado = rotulo("pesos congelados", cor=YELLOW, fs=32)
        t_cadeado.next_to(cadeado, RIGHT, buff=0.3)
        self.play(FadeIn(cadeado), FadeIn(t_cadeado), run_time=1.4)
        self.wait(1.2)
        resposta = caixa("livro  →  book", cor=GREEN, largura=3.9, altura=0.95, fs=34)
        resposta.move_to(prompt[-1].get_center())
        self.play(FadeOut(prompt[-1]), FadeIn(resposta),
                  Indicate(modelo, color=GREEN, scale_factor=1.04), run_time=1.8)
        self.wait(1.4)
        nota2 = legenda("o “aprendizado” acontece nas ativações, não no gradiente", fs=34)
        self.play(FadeOut(nota), FadeIn(nota2), run_time=1.2)
        self.wait(2.4)
        fecho = legenda("zero exemplos já funciona; poucos exemplos, melhor ainda",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), run_time=1.2)
        self.wait(3.8)
