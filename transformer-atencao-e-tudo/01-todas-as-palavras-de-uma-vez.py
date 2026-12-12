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



class TodasAsPalavras(Scene):
    def construct(self):
        abertura(self, "Todas as palavras, de uma vez", Text("sem fila, sem espera", font_size=32, color=GREY_B))
        palavras = ["o", "gato", "preto", "dormiu", "cedo"]
        xs = [-4.8 + 2.4 * k for k in range(5)]
        celulas = [caixa("LSTM", GREY_B, w=1.8, h=0.95, fs=30).move_to([x, 0.9, 0]) for x in xs]
        # chips das palavras: todos do mesmo tamanho (maior texto + margem)
        larg_pal = max(Text(p, font_size=30).width for p in palavras) + 0.7
        chips_pal = [chip(p, TEAL, w=larg_pal, h=0.82).move_to([x, -0.55, 0]) for p, x in zip(palavras, xs)]
        setas = VGroup(*[Arrow([xs[k] + 0.95, 0.9, 0], [xs[k + 1] - 0.95, 0.9, 0],
                               color=GREY_B, buff=0.05, stroke_width=5) for k in range(4)])
        self.play(LaggedStart(*[FadeIn(c) for c in chips_pal], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(c) for c in celulas], lag_ratio=0.12),
                  LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.12), run_time=2.0)
        msg = topo("RNN: um passo de cada vez…", GREY_B)
        self.play(Write(msg), run_time=1.1)
        for c in celulas:
            self.play(Indicate(c, color=RED, scale_factor=1.14), run_time=0.85)
        anot_fila = VGroup(anotacao("espera o passo anterior", [-2.4, -1.65, 0]),
                           anotacao("sem paralelismo", [2.8, -1.65, 0]))
        self.play(FadeIn(anot_fila), run_time=0.9); self.wait(0.9)
        self.play(FadeOut(VGroup(*celulas, *chips_pal, setas, anot_fila)), run_time=1.0)
        rng = np.random.default_rng(4)
        mat = rng.uniform(0.15, 1.0, size=(5, 5))
        centro, cel = [0.5, 0.1, 0], 0.85
        fundo = grade([[0.03] * 5 for _ in range(5)], centro, cel=cel, cor=YELLOW)
        rot_cols = VGroup(*[Text(p, font_size=26, color=TEAL).move_to(
            celula_pos(centro, 5, 5, 0, j, cel) + UP * (0.62 if j % 2 == 0 else 0.98)) for j, p in enumerate(palavras)])
        rot_rows = VGroup(*[Text(p, font_size=30, color=BLUE).next_to(
            Dot(celula_pos(centro, 5, 5, i, 0, cel)), LEFT, buff=0.5) for i, p in enumerate(palavras)])
        anot_matriz = VGroup(anotacao("linha × coluna: um par", [4.7, 0.9, 0]),
                             anotacao("tudo de uma vez", [4.85, 0.2, 0]))
        msg2 = topo("Transformer: a matriz QKᵀ inteira", YELLOW)
        self.play(FadeIn(fundo), FadeIn(rot_cols), FadeIn(rot_rows), FadeIn(anot_matriz),
                  FadeOut(msg), run_time=1.0)
        self.play(FadeIn(msg2), run_time=0.6)
        msg = msg2
        self.wait(0.7)
        celulas_m = []
        for i in range(5):
            for j in range(5):
                sq = Square(side_length=cel * 0.94, color=GREY_B, stroke_width=2,
                            fill_color=YELLOW, fill_opacity=float(mat[i][j]))
                sq.move_to(celula_pos(centro, 5, 5, i, j, cel))
                celulas_m.append(sq)
        self.play(FadeIn(VGroup(*celulas_m)), run_time=1.6)
        self.wait(1.4)
        self.play(Indicate(fundo, color=YELLOW, scale_factor=1.03), run_time=1.2); self.wait(0.8)
        fecho = nota("todos os pares, em paralelo: é isso que escala", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.2)
