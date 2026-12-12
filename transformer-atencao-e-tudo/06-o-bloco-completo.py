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


def chip(texto, cor=BLUE, fs=30):
    t = Text(texto, font_size=fs)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.0, t.width + 0.7),
                         height=max(0.66, t.height + 0.36), color=cor, fill_color=cor,
                         fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    t = Text(texto, font_size=fs)
    # Guardrail: margem interna mínima de 0.35 de cada lado; a caixa cresce
    # com o texto em vez de o texto vazar (feedback do Pepper, 2026-12-11).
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



class BlocoCompleto(Scene):
    def construct(self):
        abertura(self, "O bloco completo", Text("atenção, resíduo e MLP", font_size=32, color=GREY_B))
        etapas = [("saída", YELLOW, 2.62), ("+ resíduo · LayerNorm", GREEN, 1.56),
                  ("MLP", PURPLE, 0.5), ("+ resíduo · LayerNorm", GREEN, -0.56),
                  ("atenção multi-cabeça", BLUE, -1.62), ("entrada", TEAL, -2.68)]
        explicacoes = ["vetores finais do bloco",
                       "soma o original + normaliza",
                       "cada token, sozinho",
                       "soma o original + normaliza",
                       "tokens trocam informação",
                       "embeddings + posição"]
        # Guardrail: blocos de um diagrama têm TODOS o mesmo tamanho
        # (largura do maior texto + margem), alinhados numa coluna.
        largura = max(Text(nome, font_size=30).width for nome, _, _ in etapas) + 0.7
        caixas = [caixa(nome, cor, w=largura, h=0.78, fs=30).move_to([-3.7, y, 0])
                  for nome, cor, y in etapas]
        notas = []
        for k, txt in enumerate(explicacoes):
            nota_k = Text(txt, font_size=25, color=GREY_B)
            nota_k.move_to([0, etapas[k][2], 0]).align_to(caixas[k], UP)
            nota_k.shift(RIGHT * (largura / 2 + 0.45 + nota_k.width / 2 - 0))
            nota_k.move_to([ -3.7 + largura / 2 + 0.45 + nota_k.width / 2, etapas[k][2], 0])
            notas.append(nota_k)
        setas = VGroup(*[Arrow([-3.7, etapas[k + 1][2] + 0.39, 0], [-3.7, etapas[k][2] - 0.39, 0],
                               color=WHITE, buff=0.02, stroke_width=6) for k in range(5)])
        # caminhos residuais à direita
        residuais = VGroup(
            Arrow([6.1, -2.68, 0], [6.1, -0.56, 0], color=GREEN, buff=0.05, stroke_width=6),
            Arrow([6.1, -0.56, 0], [6.1, 1.56, 0], color=GREEN, buff=0.05, stroke_width=6))
        rot_res = Text("resíduo", font_size=25, color=GREEN).rotate(PI / 2).next_to(residuais, RIGHT, buff=0.22)
        for k in reversed(range(len(caixas))):
            self.play(FadeIn(caixas[k]), FadeIn(notas[k]), run_time=0.95)
            self.wait(0.35)
        self.play(LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.15), run_time=1.8)
        self.wait(0.8)
        self.play(LaggedStart(*[GrowArrow(a) for a in residuais], lag_ratio=0.3),
                  FadeIn(rot_res), run_time=1.8)
        self.wait(1.2)
        pulso = Dot([-3.7, -2.68, 0], color=YELLOW, radius=0.16)
        self.play(FadeIn(pulso), run_time=0.6)
        for _, _, y in reversed(etapas[:-1]):
            self.play(pulso.animate.move_to([-3.7, y, 0]), run_time=0.8)
        self.wait(0.8)
        msg = topo("o gradiente volta pelo resíduo, sem atenuar", RED)
        grad = Dot([6.1, 1.56, 0], color=RED, radius=0.16)
        self.play(Write(msg), FadeIn(grad), FadeOut(pulso), run_time=1.3)
        self.play(grad.animate.move_to([6.1, -2.68, 0]), run_time=2.2)
        self.wait(1.2)
        fecho = nota("empilhe N blocos: isso é o Transformer", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
