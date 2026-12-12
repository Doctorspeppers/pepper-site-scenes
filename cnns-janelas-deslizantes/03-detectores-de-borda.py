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



class DetectoresDeBorda(Scene):
    def construct(self):
        abertura(self, "Detectores de borda", Text("o filtro [-1  0  1]", font_size=32, color=GREY_B))
        img = [[0.08, 0.08, 0.08, 0.92, 0.92, 0.92] for _ in range(6)]
        img[0] = [0.08] * 6
        img[5] = [0.08] * 6
        centro_img, centro_mapa, cel = [-3.9, 0.35, 0], [3.9, 0.35, 0], 0.66
        imagem = grade(img, centro_img, cel=cel, cor=GREY_B)
        mapa = grade([[0.03] * 4 for _ in range(4)], centro_mapa, cel=cel, cor=YELLOW)
        rot_i = Text("imagem", font_size=32).next_to(imagem, UP, buff=0.25)
        rot_m = Text("mapa", font_size=32, color=YELLOW).next_to(mapa, UP, buff=0.25)
        kernel = grade([[0.9, 0.1, 0.9]] * 3, [0, 1.35, 0], cel=0.55, cor=PURPLE)
        nums = VGroup()
        for i in range(3):
            for j, v in enumerate(["-1", "0", "1"]):
                nums.add(Text(v, font_size=26).move_to(celula_pos([0, 1.35, 0], 3, 3, i, j, 0.55)))
        rot_k = Text("filtro", font_size=32, color=PURPLE).next_to(kernel, DOWN, buff=0.25)
        anot_i = anotacao("a fronteira é a borda", [-3.9, -2.15, 0])
        anot_m = anotacao("só a borda acende", [3.9, -1.65, 0])
        self.play(FadeIn(imagem), FadeIn(rot_i), FadeIn(mapa), FadeIn(rot_m),
                  FadeIn(anot_i), FadeIn(anot_m), run_time=1.8)
        anot_k = anotacao("subtrai os lados", [0, -0.5, 0])
        self.play(FadeIn(kernel), FadeIn(nums), FadeIn(rot_k), FadeIn(anot_k), run_time=1.4); self.wait(0.8)
        msg = topo("região uniforme: -1 e +1 se cancelam", WHITE)
        janela_u = SurroundingRectangle(
            VGroup(*[Square(side_length=cel).move_to(celula_pos(centro_img, 6, 6, i, j, cel))
                     for i in (1, 3) for j in (0, 2)]), color=BLUE, buff=0.08, stroke_width=5)
        self.play(Write(msg), Create(janela_u), run_time=1.4); self.wait(1.6)
        msg2 = topo("saída ≈ 0: o mapa apaga", BLUE)
        self.play(FadeOut(msg), run_time=0.5); self.play(FadeIn(msg2), run_time=0.5); msg = msg2; self.wait(1.6)
        janela_b = SurroundingRectangle(
            VGroup(*[Square(side_length=cel).move_to(celula_pos(centro_img, 6, 6, i, j, cel))
                     for i in (1, 3) for j in (1, 3)]), color=RED, buff=0.08, stroke_width=5)
        msg3 = topo("escuro → claro: resposta grande", RED)
        self.play(Transform(janela_u, janela_b), FadeOut(msg), run_time=0.9); self.play(FadeIn(msg3), run_time=0.5)
        msg = msg3
        self.wait(1.2)
        acesas = VGroup()
        for i in range(4):
            for j in range(4):
                v = 0.95 if j == 1 else 0.05
                sq = Square(side_length=cel * 0.94, color=GREY_B, stroke_width=2,
                            fill_color=YELLOW, fill_opacity=v)
                sq.move_to(celula_pos(centro_mapa, 4, 4, i, j, cel))
                acesas.add(sq)
        self.play(LaggedStart(*[FadeIn(s) for s in acesas], lag_ratio=0.06), run_time=2.6)
        self.wait(1.4)
        self.play(FadeOut(janela_u), run_time=0.7)
        fecho = nota("ninguém programou: bordas emergem na 1ª camada", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
