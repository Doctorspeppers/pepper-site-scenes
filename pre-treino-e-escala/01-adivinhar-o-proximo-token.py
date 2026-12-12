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



class AdivinharProximoToken(Scene):
    def construct(self):
        abertura(self, "Adivinhar o próximo token",
                 Text("a tarefa que treinou os LLMs", font_size=32, color=GREY_B))
        palavras = ["O", "gato", "subiu", "no", "___"]
        # Fileira uniforme: largura do maior texto ("telhado") + margem.
        larg_tok = max(Text(t, font_size=34).width
                       for t in palavras + ["telhado"]) + 0.7
        tokens = VGroup()
        for i, p in enumerate(palavras):
            cor = YELLOW if p == "___" else BLUE
            tokens.add(caixa(p, cor=cor, largura=larg_tok, altura=0.85, fs=34))
        tokens.arrange(RIGHT, buff=0.28).move_to(UP * 2.35)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.25) for t in tokens],
                              lag_ratio=0.35), run_time=2.6)
        self.wait(1.0)
        # Distribuição sobre o vocabulário: barras horizontais.
        candidatos = [("telhado", 0.45, GREEN), ("muro", 0.30, BLUE),
                      ("colo", 0.18, TEAL), ("fotossíntese", 0.02, RED)]
        linhas = VGroup()
        for nome, prob, cor in candidatos:
            nome_t = rotulo(nome, cor=cor).move_to(LEFT * 4.6)
            barra = Rectangle(width=max(prob * 7.0, 0.12), height=0.42, color=cor,
                              fill_color=cor, fill_opacity=0.75, stroke_width=2)
            barra.next_to(nome_t, RIGHT, buff=0.35)
            valor = rotulo(f"{prob:.2f}".replace(".", ","), cor=cor, fs=30)
            valor.next_to(barra, RIGHT, buff=0.22)
            linhas.add(VGroup(nome_t, barra, valor))
        linhas.arrange(DOWN, buff=0.42, aligned_edge=LEFT).move_to(DOWN * 0.15 + LEFT * 0.6)
        nota = legenda("o modelo aposta massa de probabilidade em cada candidato")
        anota_barras = rotulo("somando todos: probabilidade = 1",
                              cor=GREY_B, fs=25).move_to(RIGHT * 3.7 + DOWN * 1.95)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.3) for l in linhas],
                              lag_ratio=0.3), FadeIn(nota), FadeIn(anota_barras),
                  run_time=3.0)
        self.wait(1.6)
        # O token verdadeiro preenche a lacuna.
        preenchido = caixa("telhado", cor=GREEN, largura=larg_tok, altura=0.85,
                           fs=34)
        preenchido.move_to(tokens[-1].get_center())
        self.play(Indicate(linhas[0], color=GREEN, scale_factor=1.06),
                  FadeOut(tokens[-1]), FadeIn(preenchido), run_time=1.8)
        self.wait(1.2)
        eq = MathTex(r"\mathcal{L} = -\log p_\theta(x_t \mid x_{<t})",
                     color=YELLOW).scale(1.15).to_edge(DOWN, buff=0.35)
        anota_eq = rotulo("θ: parâmetros do modelo · passado: tokens antes de t",
                          cor=GREY_B, fs=25).move_to(DOWN * 1.95)
        self.play(FadeOut(linhas), FadeOut(anota_barras), FadeOut(nota), FadeIn(eq),
                  FadeIn(anota_eq), run_time=1.6)
        self.wait(2.2)
        exemplo = legenda("p = 0,5  →  perda 0,69        p = 0,01  →  perda 4,6",
                          cor=YELLOW, fs=34)
        self.play(FadeOut(eq), FadeIn(exemplo), FadeOut(anota_eq), run_time=1.4)
        self.wait(2.4)
        fecho = legenda("aprender é ficar menos surpreso com o texto real",
                        cor=GREEN, fs=34)
        self.play(FadeOut(exemplo), FadeIn(fecho), run_time=1.2)
        self.wait(3.6)
