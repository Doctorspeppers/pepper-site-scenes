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



class TraduzirDeMemoria(Scene):
    def construct(self):
        abertura(self, "Traduzir de memória", Text("o gargalo do vetor único", font_size=32, color=GREY_B))
        entrada = ["o", "gato", "preto", "dormiu", "no", "sofá"]
        # chips de cada coluna: todos do mesmo tamanho (maior texto + margem)
        larg_in = max(Text(p, font_size=30).width for p in entrada) + 0.7
        # fs=26: altura do chip 0.72, respiro vertical 0.25 entre chips
        chips_in = [chip(p, TEAL, fs=26, w=larg_in, h=0.72).move_to([-5.1, 2.45 - 0.97 * k, 0]) for k, p in enumerate(entrada)]
        codificador = caixa("LSTM", TEAL, w=1.9, h=1.1, fs=32).move_to([-2.5, 0.1, 0])
        rot_cod = Text("codificador", font_size=30, color=TEAL).next_to(codificador, DOWN, buff=0.25)
        self.play(LaggedStart(*[FadeIn(c) for c in chips_in], lag_ratio=0.18), run_time=2.0)
        anot_cod = anotacao("lê a frase inteira", [-2.5, -1.35, 0])
        self.play(FadeIn(codificador), FadeIn(rot_cod), FadeIn(anot_cod), run_time=1.1)
        seta1 = Arrow([-3.9, 0.1, 0], [-3.55, 0.1, 0], color=TEAL, buff=0.05, stroke_width=6)
        vetor_c = grade([[v] for v in [0.9, 0.4, 0.7, 0.3, 0.8, 0.5]], [-0.6, 0.1, 0], cel=0.42, cor=YELLOW)
        rot_c = Text("vetor c", font_size=32, color=YELLOW).next_to(vetor_c, UP, buff=0.3)
        seta2 = Arrow([-1.5, 0.1, 0], [-0.95, 0.1, 0], color=YELLOW, buff=0.05, stroke_width=6)
        anot_c = anotacao("tudo comprimido aqui", [-0.6, 2.2, 0])
        self.play(GrowArrow(seta1), GrowArrow(seta2), FadeIn(vetor_c), FadeIn(rot_c),
                  FadeIn(anot_c), run_time=1.8)
        self.wait(0.8)
        decodificador = caixa("LSTM", BLUE, w=1.9, h=1.1, fs=32).move_to([1.7, 0.1, 0])
        rot_dec = Text("decodificador", font_size=30, color=BLUE).next_to(decodificador, DOWN, buff=0.25)
        seta3 = Arrow([-0.25, 0.1, 0], [0.65, 0.1, 0], color=YELLOW, buff=0.05, stroke_width=6)
        anot_dec = anotacao("gera palavra a palavra", [1.7, -1.35, 0])
        self.play(GrowArrow(seta3), FadeIn(decodificador), FadeIn(rot_dec),
                  FadeIn(anot_dec), run_time=1.4)
        saida = ["the", "black", "cat", "slept"]
        larg_out = max(Text(p, font_size=30).width for p in saida) + 0.7
        chips_out = [chip(p, BLUE, w=larg_out, h=0.82).move_to([4.6, 1.7 - 1.07 * k, 0]) for k, p in enumerate(saida)]
        seta4 = Arrow([2.75, 0.1, 0], [3.55, 0.1, 0], color=BLUE, buff=0.05, stroke_width=6)
        anot_out = anotacao("tradução", [4.6, 2.4, 0])
        self.play(GrowArrow(seta4), FadeIn(anot_out), run_time=0.8)
        for c in chips_out:
            self.play(FadeIn(c), run_time=0.9)
            self.wait(0.35)
        msg = topo("frase curta: funciona", GREEN)
        self.play(Write(msg), run_time=1.1); self.wait(1.6)
        # fonte menor + recentrado: com a margem nova o chip não vaza da tela
        longa = chip("…e mais 30 palavras", RED, fs=26, h=0.78).move_to([-4.6, -3.18, 0])
        msg2 = topo("frase longa: tudo no mesmo vetor c", RED)
        self.play(FadeIn(longa), FadeOut(msg), run_time=0.9); self.play(FadeIn(msg2), run_time=0.6)
        msg = msg2
        self.wait(1.2)
        degradado = [chip(p, RED, w=larg_out, h=0.82).move_to([4.6, 1.7 - 1.07 * k, 0])
                     for k, p in enumerate(["the", "cat", "???", "…"])]
        self.play(FadeOut(VGroup(*chips_out)),
                  Indicate(vetor_c, color=RED, scale_factor=1.15), run_time=0.9)
        self.play(FadeIn(VGroup(*degradado)), run_time=0.9)
        self.wait(1.4)
        fecho = nota("um único vetor não guarda uma frase inteira", RED)
        self.play(FadeOut(longa), Write(fecho), run_time=1.2); self.wait(3.0)
