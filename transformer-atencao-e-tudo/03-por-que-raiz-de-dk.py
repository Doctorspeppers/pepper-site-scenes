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



class PorQueRaizDeDk(Scene):
    def construct(self):
        abertura(self, "Por que raiz de dₖ?", Text("softmax saturado não aprende", font_size=32, color=GREY_B))
        rotulos = ["key A", "key B", "key C"]
        ys = [1.7, 0.55, -0.6]
        def barras(valores, cor, escala):
            g = VGroup()
            for v, y in zip(valores, ys):
                g.add(Rectangle(width=max(0.15, escala * v), height=0.55, color=cor,
                                fill_color=cor, fill_opacity=0.8)
                      .move_to([-2.6 + max(0.15, escala * v) / 2, y, 0]))
            return g
        rot = VGroup(*[Text(r, font_size=32, color=TEAL).move_to([-4.1, y, 0]) for r, y in zip(rotulos, ys)])
        self.play(FadeIn(rot), run_time=1.0)
        msg = topo("pontuações grandes: 12, 8, 4", RED)
        b1 = barras([12, 8, 4], RED, 0.42)
        nums1 = VGroup(*[Text(v, font_size=32, color=RED).move_to([3.35, y, 0])
                         for v, y in zip(["12", "8", "4"], ys)])
        anot_qk = anotacao("pontuação = q·k", [5.45, 1.7, 0])
        self.play(Write(msg), FadeIn(b1), FadeIn(nums1), FadeIn(anot_qk), run_time=1.7); self.wait(1.4)
        msg2 = topo("softmax satura: 0,98 / 0,02 / 0,00", RED)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(msg2), run_time=0.6)
        msg = msg2
        b2 = barras([0.98, 0.02, 0.0], RED, 5.0)
        nums2 = VGroup(*[Text(v, font_size=32, color=RED).move_to([3.35, y, 0])
                         for v, y in zip(["0,98", "0,02", "0,00"], ys)])
        anot_soft = anotacao("softmax → pesos", [5.45, 0.55, 0])
        self.play(Transform(b1, b2), FadeOut(nums1), FadeIn(anot_soft), run_time=1.2); self.play(FadeIn(nums2), run_time=0.6); nums1 = nums2; self.wait(1.4)
        grad = Text("gradiente ≈ 0: nada aprende", font_size=34, color=RED).move_to([0, -1.85, 0])
        self.play(Write(grad), run_time=1.2); self.wait(1.8)
        msg3 = topo("dividir por √64 = 8: 1,5 / 1,0 / 0,5", GREEN)
        self.play(FadeOut(msg), FadeOut(grad), run_time=0.7); self.play(FadeIn(msg3), run_time=0.7)
        msg = msg3
        b3 = barras([1.5, 1.0, 0.5], GREEN, 2.6)
        nums3 = VGroup(*[Text(v, font_size=32, color=GREEN).move_to([3.35, y, 0])
                         for v, y in zip(["1,5", "1,0", "0,5"], ys)])
        anot_dk = anotacao("dₖ: tamanho da key", [4.6, -2.6, 0])
        self.play(Transform(b1, b3), FadeOut(nums1), FadeIn(anot_dk), run_time=1.1); self.play(FadeIn(nums3), run_time=0.5); nums1 = nums3; self.wait(1.3)
        msg4 = topo("softmax saudável: 0,51 / 0,31 / 0,19", GREEN)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(msg4), run_time=0.6)
        msg = msg4
        b4 = barras([0.51, 0.31, 0.19], GREEN, 5.0)
        nums4 = VGroup(*[Text(v, font_size=32, color=GREEN).move_to([3.35, y, 0])
                         for v, y in zip(["0,51", "0,31", "0,19"], ys)])
        self.play(Transform(b1, b4), FadeOut(nums1), run_time=1.1); self.play(FadeIn(nums4), run_time=0.5); self.wait(1.5)
        fecho = nota("escala restaurada, o gradiente volta a fluir", GREEN)
        self.play(Write(fecho), run_time=1.2); self.wait(3.0)
