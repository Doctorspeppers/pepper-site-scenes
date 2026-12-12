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



class MultiCabeca(Scene):
    def construct(self):
        abertura(self, "Multi-cabeça", Text("8 olhares ao mesmo tempo", font_size=32, color=GREY_B))
        palavras = ["o", "animal", "não", "atravessou", "a", "rua"]
        xs = [-5.0 + 2.0 * k for k in range(6)]
        # chips das palavras seguem a largura da palavra (token): uniformizar
        # pela maior ("atravessou") estouraria a fileira de 6 colunas
        chips_pal = [chip(p, TEAL, fs=26, h=0.82).move_to([x, 2.25, 0]) for p, x in zip(palavras, xs)]
        anot_frase = anotacao("mesma frase, 8 leituras", [-4.7, 2.95, 0])
        self.play(LaggedStart(*[FadeIn(c) for c in chips_pal], lag_ratio=0.12),
                  FadeIn(anot_frase), run_time=1.8)
        self.wait(0.7)
        cores = [RED, ORANGE, YELLOW, GREEN, TEAL, BLUE, PURPLE, PINK]
        destaques = [1, 3, 5, 0, 2, 4, 1, 3]  # posição destacada por cabeça
        relacoes = ["sujeito", "verbo", "objeto", "artigo", "negação", "lugar", "sujeito", "verbo"]
        linhas_cabeca = VGroup()
        for h in range(8):
            y = 1.35 - 0.44 * h
            rot = Text(f"cabeça {h + 1}", font_size=24, color=cores[h]).move_to([-5.9, y, 0])
            pontos = VGroup()
            for k, x in enumerate(xs):
                forte = (k == destaques[h])
                pontos.add(Dot([x, y, 0], color=cores[h], radius=0.17 if forte else 0.09)
                           .set_opacity(1.0 if forte else 0.35))
            rel = Text(relacoes[h], font_size=24, color=cores[h]).move_to([5.95, y, 0])
            linhas_cabeca.add(VGroup(rot, pontos, rel))
        self.play(LaggedStart(*[FadeIn(l) for l in linhas_cabeca], lag_ratio=0.22), run_time=3.2)
        self.wait(1.6)
        msg = topo("cada cabeça destaca uma relação", YELLOW)
        self.play(Write(msg), run_time=1.2); self.wait(1.8)
        segmentos = VGroup()
        for h in range(8):
            segmentos.add(Rectangle(width=0.72, height=0.6, color=cores[h],
                                    fill_color=cores[h], fill_opacity=0.75)
                          .move_to([-3.6 + 0.98 * h, -2.65, 0]))
        rot_concat = Text("concatena", font_size=30, color=GREY_B).next_to(segmentos, LEFT, buff=0.3)
        saida = chip("saída", YELLOW, fs=32, h=0.85).move_to([5.35, -2.65, 0])
        seta = Arrow([3.72, -2.65, 0], [4.34, -2.65, 0], color=YELLOW, buff=0.03, stroke_width=6)
        self.play(FadeIn(segmentos), FadeIn(rot_concat), GrowArrow(seta), FadeIn(saida),
                  run_time=1.8)
        self.wait(1.4)
        fecho = nota("oito cabeças, oito relações, uma saída", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
