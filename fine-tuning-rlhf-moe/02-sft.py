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



class Sft(Scene):
    def construct(self):
        abertura(self, "SFT",
                 Text("ensinar o formato da conversa", font_size=32, color=GREY_B))
        larg_par = max(Text(t, font_size=32).width for t in
                       ["Instrução: resuma o texto em uma frase.",
                        "Resposta: o modelo aprende a ajudar."]) + 0.7
        instrucao = caixa("Instrução: resuma o texto em uma frase.",
                          cor=GREY_B, largura=larg_par, altura=1.05,
                          fs=32).move_to(LEFT * 1.0 + UP * 2.2)
        resposta = caixa("Resposta: o modelo aprende a ajudar.",
                         cor=GREEN, largura=larg_par, altura=1.05,
                         fs=32).move_to(LEFT * 1.0 + UP * 0.8)
        anota_instr = rotulo("entrada (prompt)", cor=GREY_B, fs=25)
        anota_instr.next_to(instrucao, RIGHT, buff=0.3)
        anota_resp = rotulo("alvo do treino", cor=GREY_B, fs=25)
        anota_resp.next_to(resposta, RIGHT, buff=0.3)
        nota = legenda("pares instrução/resposta escritos ou curados por humanos")
        self.play(FadeIn(instrucao, shift=RIGHT * 0.3), FadeIn(anota_instr),
                  FadeIn(nota), run_time=1.6)
        self.wait(0.9)
        self.play(FadeIn(resposta, shift=RIGHT * 0.3), FadeIn(anota_resp),
                  run_time=1.6)
        self.wait(1.5)
        self.play(FadeOut(VGroup(instrucao, resposta, anota_instr, anota_resp)),
                  run_time=0.9)
        # Tokens: prompt mascarado, perda só na resposta.
        rotulos_tok = ["Resuma", "o", "texto", "→", "O", "modelo", "ajuda", "."]
        # Fileira uniforme: largura do maior token + margem; fonte menor para
        # os 8 blocos caberem na área segura com a margem nova.
        larg_tok = max(Text(t, font_size=26).width for t in rotulos_tok) + 0.7
        tokens = VGroup()
        for i, txt in enumerate(rotulos_tok):
            cor = GREY_B if i < 4 else GREEN
            tokens.add(caixa(txt, cor=cor, largura=larg_tok, altura=0.85, fs=26))
        tokens.arrange(RIGHT, buff=0.28).move_to(UP * 1.35)
        if tokens.width > 13.2:
            tokens.scale(13.2 / tokens.width)
        mascara = Rectangle(width=VGroup(*tokens[:4]).width + 0.3,
                            height=tokens.height + 0.3, color=RED,
                            fill_color=RED, fill_opacity=0.16, stroke_width=3)
        mascara.move_to(VGroup(*tokens[:4]).get_center())
        t_mascara = rotulo("prompt mascarado: sem perda", cor=RED, fs=32)
        t_mascara.next_to(mascara, UP, buff=0.3)
        t_perda = rotulo("perda só nestes tokens", cor=GREEN, fs=32)
        t_perda.next_to(VGroup(*tokens[4:]), DOWN, buff=0.35)
        nota2 = legenda("não ensinamos o modelo a gerar perguntas de usuário", fs=34)
        self.play(LaggedStart(*[FadeIn(t) for t in tokens], lag_ratio=0.15),
                  FadeOut(nota), FadeIn(nota2), run_time=2.4)
        self.wait(0.9)
        self.play(FadeIn(mascara), FadeIn(t_mascara), run_time=1.4)
        self.wait(1.2)
        self.play(FadeIn(t_perda),
                  LaggedStart(*[Indicate(t, color=GREEN, scale_factor=1.1)
                                for t in tokens[4:]], lag_ratio=0.2), run_time=2.0)
        self.wait(1.4)
        eq = MathTex(r"\mathcal{L}_{\mathrm{SFT}} = -\sum_{t \in \mathrm{resposta}}"
                     r" \log p_\theta(x_t \mid x_{<t})", color=YELLOW)
        eq.scale(0.95).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(nota2), FadeIn(eq), run_time=1.4)
        self.wait(2.4)
        fecho = legenda("SFT ensina formato e estilo — o conhecimento já estava lá",
                        cor=GREEN, fs=34)
        self.play(FadeOut(eq), FadeIn(fecho), run_time=1.2)
        self.wait(3.0)
