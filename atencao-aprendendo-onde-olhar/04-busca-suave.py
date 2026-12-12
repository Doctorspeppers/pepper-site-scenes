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



class BuscaSuave(Scene):
    def construct(self):
        abertura(self, "Busca suave", Text("query, keys e values", font_size=32, color=GREY_B))
        # query recuada e keys avançadas: com a margem nova nada se sobrepõe;
        # keys entre si e values entre si têm todos o mesmo tamanho
        consulta = chip("query: dormiu?", PURPLE, fs=32, h=0.85).move_to([-4.85, 0.55, 0])
        anot_q = anotacao("o que procuro", [-4.85, -0.4, 0])
        self.play(FadeIn(consulta), FadeIn(anot_q), run_time=1.2); self.wait(0.7)
        larg_keys = max(Text(t, font_size=32).width for t in ["key: gato", "key: sofá"]) + 0.7
        keys = [chip("key: gato", TEAL, fs=32, w=larg_keys, h=0.85).move_to([-1.2, 1.55, 0]),
                chip("key: sofá", TEAL, fs=32, w=larg_keys, h=0.85).move_to([-1.2, -0.45, 0])]
        setas = VGroup(Arrow([-3.0, 0.8, 0], [-2.7, 1.45, 0], color=PURPLE, buff=0.05, stroke_width=6),
                       Arrow([-3.0, 0.3, 0], [-2.7, -0.35, 0], color=PURPLE, buff=0.05, stroke_width=6))
        anot_k = anotacao("o que cada palavra oferece", [-1.2, 2.4, 0])
        self.play(LaggedStart(*[FadeIn(k) for k in keys], lag_ratio=0.3),
                  LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.3),
                  FadeIn(anot_k), run_time=1.9)
        msg = topo("produto escalar query · key", PURPLE)
        self.play(Write(msg), run_time=1.1); self.wait(0.8)
        pontos = [Text("2,0", font_size=34, color=YELLOW).next_to(keys[0], RIGHT, buff=0.3),
                  Text("0,0", font_size=34, color=YELLOW).next_to(keys[1], RIGHT, buff=0.3)]
        self.play(FadeIn(pontos[0]), FadeIn(pontos[1]), run_time=1.2); self.wait(1.4)
        msg2 = topo("softmax: pontuações viram pesos", YELLOW)
        self.play(FadeOut(msg), run_time=0.55); self.play(FadeIn(msg2), run_time=0.55)
        msg = msg2
        pesos_txt = [Text("0,88", font_size=34, color=GREEN).move_to(pontos[0].get_center()),
                     Text("0,12", font_size=34, color=GREEN).move_to(pontos[1].get_center())]
        barras = VGroup()
        for k, peso in enumerate([0.88, 0.12]):
            y = 1.55 - 2.0 * k
            # escala menor: a barra não alcança o chip do value
            barras.add(Rectangle(width=1.35 * peso, height=0.42, color=GREEN,
                                 fill_color=GREEN, fill_opacity=0.8).move_to([2.05 + 0.675 * peso, y, 0]))
        anot_pesos = anotacao("pesos somam 1", [2.9, -1.55, 0])
        self.play(FadeOut(pontos[0]), FadeOut(pontos[1]),
                  FadeIn(barras), FadeIn(anot_pesos), run_time=0.9)
        self.play(FadeIn(pesos_txt[0]), FadeIn(pesos_txt[1]), run_time=0.9)
        self.wait(1.6)
        larg_values = max(Text(t, font_size=30).width for t in ["value: gato", "value: sofá"]) + 0.7
        values = [chip("value: gato", BLUE, fs=30, w=larg_values, h=0.82).move_to([5.15, 1.55, 0]),
                  chip("value: sofá", BLUE, fs=30, w=larg_values, h=0.82).move_to([5.15, -0.45, 0])]
        anot_v = anotacao("o conteúdo entregue", [5.0, 2.4, 0])
        self.play(LaggedStart(*[FadeIn(v) for v in values], lag_ratio=0.3),
                  FadeIn(anot_v), run_time=1.5)
        self.wait(0.8)
        contexto = chip("contexto = 0,88·v(gato) + 0,12·v(sofá)", YELLOW, fs=32).move_to([0, -2.35, 0])
        msg3 = topo("média ponderada dos values", YELLOW)
        self.play(FadeIn(contexto), FadeOut(msg), run_time=1.0); self.play(FadeIn(msg3), run_time=0.6)
        msg = msg3
        self.wait(1.8)
        fecho = nota("busca suave: não escolhe um, mistura todos", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
