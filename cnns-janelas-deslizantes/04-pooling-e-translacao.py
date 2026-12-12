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



class PoolingETranslacao(Scene):
    def construct(self):
        abertura(self, "Pooling e translação", Text("resumir sem perder o padrão", font_size=32, color=GREY_B))
        valores = [[1, 3, 2, 0], [4, 2, 1, 1], [0, 1, 5, 2], [2, 0, 3, 4]]
        centro, centro_s, cel = [-3.4, 0.45, 0], [3.4, 0.45, 0], 0.82
        def mapa_num(mat, c, cor):
            base = grade([[0.12 + 0.16 * v for v in linha] for linha in mat], c, cel=cel, cor=cor)
            nums = VGroup()
            for i, linha in enumerate(mat):
                for j, v in enumerate(linha):
                    nums.add(Text(str(v), font_size=30).move_to(celula_pos(c, len(mat), len(mat[0]), i, j, cel)))
            return VGroup(base, nums)
        entrada = mapa_num(valores, centro, TEAL)
        rot_e = Text("mapa 4×4", font_size=32, color=TEAL).next_to(entrada, UP, buff=0.25)
        saida_fundo = grade([[0.03, 0.03], [0.03, 0.03]], centro_s, cel=cel, cor=YELLOW)
        rot_s = Text("max pooling 2×2", font_size=32, color=YELLOW).next_to(saida_fundo, UP, buff=0.55)
        anot_e = anotacao("resposta do filtro", [-3.4, -1.75, 0])
        anot_s = anotacao("metade do tamanho", [3.4, -0.9, 0])
        self.play(FadeIn(entrada), FadeIn(rot_e), FadeIn(saida_fundo), FadeIn(rot_s),
                  FadeIn(anot_e), FadeIn(anot_s), run_time=1.8)
        self.wait(0.8)
        maximos = [[4, 2], [2, 5]]
        janela = None
        saidas = VGroup()
        for bi in range(2):
            for bj in range(2):
                alvo = SurroundingRectangle(
                    VGroup(*[Square(side_length=cel).move_to(
                        celula_pos(centro, 4, 4, 2 * bi + a, 2 * bj + b, cel))
                        for a in (0, 1) for b in (0, 1)]), color=RED, buff=0.08, stroke_width=5)
                pos = celula_pos(centro_s, 2, 2, bi, bj, cel)
                celula = VGroup(
                    Square(side_length=cel * 0.94, color=GREY_B, stroke_width=2,
                           fill_color=YELLOW, fill_opacity=0.15 + 0.15 * maximos[bi][bj]).move_to(pos),
                    Text(str(maximos[bi][bj]), font_size=32).move_to(pos))
                saidas.add(celula)
                anims = [FadeIn(celula)]
                anims.append(Create(alvo) if janela is None else Transform(janela, alvo))
                if janela is None:
                    janela = alvo
                self.play(*anims, run_time=1.5)
                self.wait(0.6)
        msg = topo("cada janela 2×2 vira o seu máximo", WHITE)
        anot_pool = anotacao("sem pesos: só o máximo", [0, -2.55, 0])
        self.play(FadeOut(janela), Write(msg), FadeIn(anot_pool), run_time=1.2); self.wait(1.6)
        deslocado = [[0, 1, 3, 2], [1, 4, 2, 1], [2, 0, 1, 5], [0, 2, 0, 3]]
        entrada2 = mapa_num(deslocado, centro, TEAL)
        msg2 = topo("o padrão deslocou 1 pixel…", TEAL)
        self.play(FadeOut(entrada), FadeOut(msg), run_time=0.8); self.play(FadeIn(entrada2), FadeIn(msg2), run_time=0.8); entrada = entrada2
        msg = msg2
        self.wait(1.2)
        msg3 = topo("…e a saída do pooling ficou igual", YELLOW)
        self.play(Indicate(saidas, color=YELLOW, scale_factor=1.12),
                  FadeOut(msg), run_time=1.0)
        self.play(FadeIn(msg3), run_time=0.6)
        msg = msg3
        self.wait(1.4)
        fecho = nota("pooling compra tolerância a deslocamentos", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
