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



class JanelaDeslizante(Scene):
    def construct(self):
        abertura(self, "A janela deslizante", Text("um filtro que varre a imagem", font_size=32, color=GREY_B))
        img = [[0.1, 0.2, 0.9, 0.9, 0.2],
               [0.1, 0.3, 0.9, 0.8, 0.2],
               [0.2, 0.2, 0.8, 0.9, 0.3],
               [0.8, 0.8, 0.2, 0.2, 0.1],
               [0.9, 0.7, 0.2, 0.1, 0.1]]
        centro_img, centro_mapa, cel = [-3.9, 0.45, 0], [3.9, 0.45, 0], 0.72
        imagem = grade(img, centro_img, cel=cel, cor=TEAL)
        mapa = grade([[0.03] * 3 for _ in range(3)], centro_mapa, cel=cel, cor=YELLOW)
        rot_i = Text("imagem", font_size=32, color=TEAL).next_to(imagem, UP, buff=0.25)
        rot_m = Text("mapa de características", font_size=32, color=YELLOW).next_to(mapa, UP, buff=0.25)
        kernel = grade([[0.9, 0.15, 0.9], [0.15, 0.9, 0.15], [0.9, 0.15, 0.9]], [0, 1.55, 0], cel=0.5, cor=PURPLE)
        rot_k = Text("filtro 3×3", font_size=32, color=PURPLE).next_to(kernel, DOWN, buff=0.25)
        anot_i = anotacao("pixels da imagem", [-3.9, -1.75, 0])
        anot_m = anotacao("resposta em cada posição", [3.9, -1.25, 0])
        self.play(FadeIn(imagem), FadeIn(rot_i), FadeIn(mapa), FadeIn(rot_m),
                  FadeIn(anot_i), FadeIn(anot_m), run_time=1.8)
        anot_k = anotacao("mesmos pesos deslizam", [0, -0.05, 0])
        self.play(FadeIn(kernel), FadeIn(rot_k), FadeIn(anot_k), run_time=1.2); self.wait(0.8)
        pesos = [[1, 0, 1], [0, 1, 0], [1, 0, 1]]
        conta = topo("soma ponderada da janela", WHITE)
        self.play(Write(conta), run_time=0.9)
        janela = None
        for passo, (i, j) in enumerate([(0, 0), (0, 1), (0, 2), (1, 1), (2, 0), (2, 2)]):
            soma = sum(img[i + a][j + b] * pesos[a][b] for a in range(3) for b in range(3))
            alvo = SurroundingRectangle(
                VGroup(*[Square(side_length=cel).move_to(celula_pos(centro_img, 5, 5, i + a, j + b, cel))
                         for a in (0, 2) for b in (0, 2)]), color=RED, buff=0.08, stroke_width=5)
            celula_mapa = Square(side_length=cel * 0.94, color=GREY_B, stroke_width=2,
                                 fill_color=YELLOW, fill_opacity=float(np.clip(soma / 4.5, 0.05, 1.0)))
            celula_mapa.move_to(celula_pos(centro_mapa, 3, 3, i, j, cel))
            numero = Text(f"{soma:.1f}".replace(".", ","), font_size=28).move_to(celula_mapa.get_center())
            novo_texto = topo(f"soma ponderada = {soma:.1f}".replace(".", ","), RED)
            anims = [FadeOut(conta), FadeIn(celula_mapa), FadeIn(numero)]
            anims.append(Create(alvo) if janela is None else Transform(janela, alvo))
            if janela is None:
                janela = alvo
            self.play(*anims, run_time=1.0)
            self.play(FadeIn(novo_texto), run_time=0.5)
            conta = novo_texto
            self.wait(0.7)
        self.play(FadeOut(janela), run_time=0.8)
        fecho = nota("cada valor do mapa: quanto o padrão está ali", YELLOW)
        self.play(FadeOut(conta), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
