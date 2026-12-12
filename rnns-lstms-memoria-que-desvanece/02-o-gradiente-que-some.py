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


def chip(texto, cor=BLUE, fs=30, w=None, h=None):
    t = Text(texto, font_size=fs)
    # Guardrail: margem interna mínima de 0.35 de cada lado; a caixa cresce
    # com o texto. w/h permitem tamanho uniforme num mesmo diagrama
    # (largura do maior texto + 0.7, mesma altura p/ todos).
    largura = max(1.0, t.width + 0.7, w or 0)
    altura = max(0.66, t.height + 0.36, h or 0)
    r = RoundedRectangle(corner_radius=0.12, width=largura,
                         height=altura, color=cor, fill_color=cor,
                         fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    t = Text(texto, font_size=fs)
    # Guardrail: margem interna mínima de 0.35 de cada lado; a caixa cresce
    # com o texto em vez de o texto vazar (feedback do Pepper, 2026-12-11).
    # Num diagrama, passe o mesmo w/h p/ todos (maior texto + 0.7).
    w = max(w, t.width + 0.7)
    h = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.14, width=w, height=h, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def grade(mat, centro, cel=0.7, cor=BLUE, numeros=False, fs=30):
    """Grade de quadrados; opacidade do preenchimento = valor (0..1)."""
    linhas, cols = len(mat), len(mat[0])
    g = VGroup()
    for i, linha in enumerate(mat):
        for j, v in enumerate(linha):
            pos = np.array(centro, dtype=float) + np.array(
                [(j - (cols - 1) / 2) * cel, ((linhas - 1) / 2 - i) * cel, 0])
            sq = Square(side_length=cel * 0.94, color=GREY_B, stroke_width=2,
                        fill_color=cor, fill_opacity=float(np.clip(v, 0.03, 1.0)))
            sq.move_to(pos)
            g.add(sq)
            if numeros:
                rot = v if isinstance(v, str) else str(v)
                g.add(Text(rot, font_size=fs).move_to(pos))
    return g


def celula_pos(centro, linhas, cols, i, j, cel):
    return np.array(centro, dtype=float) + np.array(
        [(j - (cols - 1) / 2) * cel, ((linhas - 1) / 2 - i) * cel, 0])


def nota(texto, cor=GREY_B):
    return Text(texto, font_size=32, color=cor).to_edge(DOWN, buff=0.35)


def topo(texto, cor=WHITE):
    return Text(texto, font_size=34, color=cor).to_edge(UP, buff=0.35)


def anotacao(texto, pos):
    """Explicação curta do papel do elemento: fonte 25, curta, fora de
    setas/linhas e dentro da área segura (x ±6.8, y ±3.6)."""
    return Text(texto, font_size=25, color=GREY_B).move_to(pos)



class GradienteQueSome(Scene):
    def construct(self):
        abertura(self, "O gradiente que some", Text("multiplicar por menos de 1, muitas vezes", font_size=32, color=GREY_B))
        xs = [-5.25 + 1.5 * k for k in range(8)]
        nos = VGroup(*[Circle(radius=0.32, color=WHITE, fill_color=BLUE_E, fill_opacity=0.9)
                       .move_to([x, 1.95, 0]) for x in xs])
        elos = VGroup(*[Line([xs[k] + 0.35, 1.95, 0], [xs[k + 1] - 0.35, 1.95, 0],
                             color=GREY_B, stroke_width=4) for k in range(7)])
        rot_erro = Text("erro", font_size=32, color=RED).next_to(nos[-1], UP, buff=0.3)
        anot_erro = anotacao("erro no fim da frase", [2.7, 2.75, 0])
        self.play(Create(elos), FadeIn(nos), FadeIn(rot_erro), FadeIn(anot_erro), run_time=1.8); self.wait(0.8)
        barras = VGroup()
        for k, x in enumerate(xs):
            h = 1.7 * (0.9 ** (7 - k))
            barras.add(Rectangle(width=0.55, height=h, color=RED, fill_color=RED, fill_opacity=0.75)
                        .move_to([x, 1.35 - h / 2, 0]))
        sinal = Dot([xs[-1], 1.95, 0], color=RED, radius=0.2)
        self.play(FadeIn(sinal), run_time=0.7)
        for k in range(7, -1, -1):
            self.play(sinal.animate.move_to([xs[k], 1.95, 0]).set(width=0.4 * (0.9 ** (7 - k))),
                      FadeIn(barras[k]), run_time=0.85)
        anot_fator = anotacao("×0,9 a cada passo", [-4.6, 0.15, 0])
        self.play(FadeIn(anot_fator), run_time=0.8); self.wait(0.6)
        axes = Axes(x_range=[0, 30, 10], y_range=[0, 1, 0.5], x_length=5.6, y_length=2.2,
                    axis_config={"color": GREY_B}).move_to([-2.6, -1.3, 0])
        curva = axes.plot(lambda x: 0.9 ** x, x_range=[0, 30], color=RED, stroke_width=6)
        rot_curva = Text("0,9ᵏ", font_size=34, color=RED).next_to(axes, RIGHT, buff=0.45)
        rot_eixo = Text("passos para trás (k)", font_size=30, color=GREY_B).next_to(axes, DOWN, buff=0.2)
        self.play(Create(axes), FadeIn(rot_eixo), run_time=1.4)
        anot_curva = anotacao("some com a distância", [2.6, -2.6, 0])
        self.play(Create(curva), Write(rot_curva), FadeIn(anot_curva), run_time=2.2); self.wait(1.2)
        msg = topo("0,9³⁰ ≈ 0,04: o passado quase some", RED)
        self.play(Write(msg), run_time=1.2); self.wait(2.0)
        fecho = nota("a rede esquece o começo da frase", RED)
        self.play(Write(fecho), run_time=1.2); self.wait(3.0)
