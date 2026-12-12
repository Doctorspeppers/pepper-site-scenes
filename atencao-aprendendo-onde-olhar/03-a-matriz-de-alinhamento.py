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



class MatrizDeAlinhamento(Scene):
    def construct(self):
        abertura(self, "A matriz de alinhamento", Text("para onde cada palavra olha", font_size=32, color=GREY_B))
        entrada = ["o", "gato", "preto", "dormiu", "no", "sofá"]
        saida = ["the", "black", "cat", "slept", "on", "sofa"]
        alpha = [[0.85, 0.05, 0.03, 0.03, 0.02, 0.02],
                 [0.05, 0.15, 0.72, 0.03, 0.03, 0.02],
                 [0.05, 0.78, 0.10, 0.03, 0.02, 0.02],
                 [0.02, 0.08, 0.03, 0.80, 0.04, 0.03],
                 [0.02, 0.03, 0.02, 0.08, 0.82, 0.03],
                 [0.02, 0.05, 0.02, 0.03, 0.10, 0.78]]
        centro, cel = [0.35, 0.55, 0], 0.78
        fundo = grade([[0.03] * 6 for _ in range(6)], centro, cel=cel, cor=YELLOW)
        rot_cols = VGroup(*[Text(p, font_size=26, color=TEAL).move_to(
            celula_pos(centro, 6, 6, 5, j, cel) + DOWN * (0.72 if j % 2 == 0 else 1.12))
            for j, p in enumerate(entrada)])
        rot_rows = VGroup(*[Text(p, font_size=30, color=BLUE).next_to(
            Dot(celula_pos(centro, 6, 6, i, 0, cel)), LEFT, buff=0.55) for i, p in enumerate(saida)])
        anot_matriz = VGroup(anotacao("linha: palavra gerada", [4.85, 1.6, 0]),
                             anotacao("coluna: entrada", [4.85, 0.9, 0]),
                             anotacao("claro = peso alto", [4.85, 0.2, 0]))
        self.play(FadeIn(fundo), FadeIn(rot_cols), FadeIn(rot_rows),
                  FadeIn(anot_matriz), run_time=1.8); self.wait(0.7)
        celulas = []
        for i in range(6):
            for j in range(6):
                sq = Square(side_length=cel * 0.94, color=GREY_B, stroke_width=2,
                            fill_color=YELLOW, fill_opacity=float(np.clip(alpha[i][j], 0.04, 1.0)))
                sq.move_to(celula_pos(centro, 6, 6, i, j, cel))
                celulas.append(sq)
        self.play(LaggedStart(*[FadeIn(s) for s in celulas], lag_ratio=0.035), run_time=3.4)
        self.wait(1.2)
        msg = topo("a diagonal suave: ordem quase preservada", YELLOW)
        self.play(Write(msg), run_time=1.2); self.wait(2.0)
        bloco = SurroundingRectangle(
            VGroup(*[Square(side_length=cel).move_to(celula_pos(centro, 6, 6, i, j, cel))
                     for i in (1, 2) for j in (1, 2)]), color=RED, buff=0.08, stroke_width=5)
        msg2 = topo("mas aqui a ordem inverte: gato preto → black cat", RED)
        self.play(Create(bloco), FadeOut(msg), run_time=1.0); self.play(FadeIn(msg2), run_time=0.6)
        msg = msg2
        self.wait(2.2)
        fecho = nota("alinhamento aprendido, sem supervisão direta", YELLOW)
        self.play(FadeOut(bloco), FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
