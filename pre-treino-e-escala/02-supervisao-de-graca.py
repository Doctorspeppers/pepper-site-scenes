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



class SupervisaoDeGraca(Scene):
    def construct(self):
        abertura(self, "Supervisão de graça",
                 Text("o texto já contém pergunta e resposta", font_size=32, color=GREY_B))
        corpus = caixa("corpus: trilhões\nde tokens da web", cor=BLUE,
                       largura=3.6, altura=2.2, fs=32).move_to(LEFT * 4.1 + UP * 0.9)
        anota_corpus = rotulo("texto bruto, sem rótulos", cor=GREY_B, fs=25)
        anota_corpus.next_to(corpus, UP, buff=0.3)
        self.play(FadeIn(corpus, shift=RIGHT * 0.3), FadeIn(anota_corpus),
                  run_time=1.4)
        self.wait(0.8)
        pares_txt = [("“O gato subiu no”", "→ telhado"),
                     ("“A capital da França é”", "→ Paris"),
                     ("“def soma(a, b): return”", "→ a + b")]
        pares = VGroup()
        setas = VGroup()
        # Colunas uniformes: largura do maior texto de cada coluna + margem.
        larg_p = max(Text(q, font_size=30).width for q, _ in pares_txt) + 0.7
        larg_r = max(Text(r, font_size=32).width for _, r in pares_txt) + 0.7
        for i, (pergunta, resposta) in enumerate(pares_txt):
            y = 2.15 - i * 1.35
            p = caixa(pergunta, cor=GREY_B, largura=larg_p, altura=0.95, fs=30)
            p.move_to(RIGHT * 0.95 + UP * y)
            r = caixa(resposta, cor=GREEN, largura=larg_r, altura=0.95, fs=32)
            r.move_to(RIGHT * (0.95 + larg_p / 2 + 0.45 + larg_r / 2) + UP * y)
            pares.add(VGroup(p, r))
            setas.add(Arrow(corpus.get_right() + UP * (y - 0.9) * 0.35,
                            p.get_left(), color=YELLOW, buff=0.08, stroke_width=5))
        nota = legenda("cada posição do texto vira um exemplo de treino")
        self.play(LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in pares],
                              lag_ratio=0.3), FadeIn(nota), run_time=3.4)
        self.wait(1.6)
        contador = rotulo("bilhões de pares, sem nenhum anotador", cor=YELLOW, fs=36)
        contador.move_to(DOWN * 1.8)
        self.play(FadeIn(contador, shift=UP * 0.25), run_time=1.2)
        self.play(Indicate(contador, color=YELLOW, scale_factor=1.08), run_time=1.2)
        self.wait(1.2)
        self.play(FadeOut(VGroup(corpus, anota_corpus, pares, setas, contador)),
                  run_time=1.0)
        # Par uniforme: mesma largura/altura nos dois blocos.
        larg_par = max(Text(t, font_size=32).width for t in
                       ["dados rotulados à mão\ncaros, lentos, poucos",
                        "autossupervisionado\na resposta já está no texto"]) + 0.7
        mao = caixa("dados rotulados à mão\ncaros, lentos, poucos", cor=RED,
                    largura=larg_par, altura=1.9, fs=32)
        mao.move_to(LEFT * 3.6 + UP * 0.7)
        auto = caixa("autossupervisionado\na resposta já está no texto", cor=GREEN,
                     largura=larg_par, altura=1.9, fs=32)
        auto.move_to(RIGHT * 3.6 + UP * 0.7)
        vs = rotulo("vs.", cor=GREY_B, fs=34).move_to(UP * 0.7)
        self.play(FadeIn(mao, shift=UP * 0.3), FadeIn(vs), run_time=1.4)
        self.wait(1.0)
        self.play(FadeIn(auto, shift=UP * 0.3), run_time=1.4)
        self.wait(1.4)
        fecho = legenda("escala de dados sem escala de anotação humana",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota), FadeIn(fecho), run_time=1.2)
        self.wait(3.6)
