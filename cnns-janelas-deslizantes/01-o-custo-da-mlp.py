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



class CustoDaMlp(Scene):
    def construct(self):
        abertura(self, "O custo da MLP", Text("imagens não são listas", font_size=32, color=GREY_B))
        rng = np.random.default_rng(7)
        img = [[0.15 + 0.7 * float(np.exp(-((i - 2.5) ** 2 + (j - 2.5) ** 2) / 3.0)) for j in range(6)] for i in range(6)]
        imagem = grade(img, [-4.3, 0.7, 0], cel=0.52, cor=TEAL)
        rot_img = Text("224 × 224 × 3", font_size=32, color=TEAL).next_to(imagem, UP, buff=0.25)
        anot_img = anotacao("cada pixel vira uma entrada", [-4.3, -1.55, 0])
        self.play(FadeIn(imagem), FadeIn(rot_img), FadeIn(anot_img), run_time=1.6)
        self.wait(0.8)
        vetor = grade([[v] for v in [0.9, 0.3, 0.7, 0.2, 0.8, 0.4, 0.6, 0.25, 0.75, 0.35]],
                      [-1.5, 0.55, 0], cel=0.42, cor=YELLOW)
        seta = Arrow([-2.55, 0.7, 0], [-2.05, 0.7, 0], color=WHITE, buff=0.1, stroke_width=6)
        rot_vetor = Text("vetor achatado", font_size=30, color=YELLOW).next_to(vetor, DOWN, buff=0.25)
        self.play(GrowArrow(seta), FadeIn(vetor), FadeIn(rot_vetor), run_time=1.8)
        self.wait(0.8)
        neuronios = VGroup(*[Circle(radius=0.34, color=WHITE, fill_color=BLUE_E, fill_opacity=0.9)
                             .move_to([2.6, y, 0]) for y in [1.9, 1.0, 0.1, -0.8, -1.7]])
        linhas = VGroup()
        for k in range(10):
            origem = celula_pos([-1.5, 0.55, 0], 10, 1, k, 0, 0.42)
            for n in neuronios:
                linhas.add(Line(origem, n.get_center(), color=GREY_B, stroke_width=1.5, stroke_opacity=0.45))
        rot_oculta = Text("1.000 neurônios", font_size=30, color=BLUE).next_to(neuronios, UP, buff=0.3)
        anot_pesos = anotacao("cada linha é um peso aprendido", [3.0, -2.6, 0])
        self.play(Create(linhas), FadeIn(neuronios), FadeIn(rot_oculta),
                  FadeIn(anot_pesos), run_time=2.4)
        self.wait(0.8)
        conta = topo("150 mil entradas", YELLOW)
        self.play(Write(conta), run_time=1.0); self.wait(1.4)
        conta2 = topo("150 mil × 1.000", YELLOW)
        self.play(FadeOut(conta), run_time=0.5); self.play(FadeIn(conta2), run_time=0.5); conta = conta2; self.wait(1.4)
        conta3 = topo("= 150 milhões de pesos", RED)
        self.play(FadeOut(conta), run_time=0.5); self.play(FadeIn(conta3), run_time=0.5); conta = conta3; self.wait(2.0)
        self.play(FadeOut(VGroup(imagem, rot_img, vetor, rot_vetor, seta, neuronios, linhas, rot_oculta, conta, anot_img, anot_pesos)), run_time=1.0)
        def gato(cx, cy):
            m = [[0.08] * 5 for _ in range(5)]
            for i in range(5):
                for j in range(5):
                    m[i][j] = 0.08 + 0.85 * float(np.exp(-((i - cy) ** 2 + (j - cx) ** 2) / 1.4))
            return m
        g1 = grade(gato(1, 1), [-2.9, 0.75, 0], cel=0.62, cor=TEAL)
        g2 = grade(gato(3, 3), [2.9, 0.75, 0], cel=0.62, cor=TEAL)
        # detectores: mesmo tamanho (maior texto + margem), mesma altura
        larg_det = max(Text(t, font_size=30).width for t in ["detector A", "detector B"]) + 0.7
        d1 = chip("detector A", RED, w=larg_det, h=0.82).next_to(g1, DOWN, buff=0.35)
        d2 = chip("detector B", RED, w=larg_det, h=0.82).next_to(g2, DOWN, buff=0.35)
        anot_gato = anotacao("mesmo gato,\noutra posição", [0, 0.75, 0])
        self.play(FadeIn(g1), FadeIn(g2), FadeIn(anot_gato), run_time=1.6); self.wait(0.8)
        self.play(FadeIn(d1), FadeIn(d2), run_time=1.2); self.wait(1.2)
        fecho = nota("o mesmo padrão, reaprendido em cada posição", RED)
        self.play(Write(fecho), run_time=1.2); self.wait(2.8)
