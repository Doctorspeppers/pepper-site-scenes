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



class OlharDeVolta(Scene):
    def construct(self):
        abertura(self, "Olhar de volta", Text("atenção: pesos para cada posição", font_size=32, color=GREY_B))
        entrada = ["o", "gato", "preto", "dormiu", "no", "sofá"]
        saida = ["the", "black", "cat", "slept"]
        xs_in = [-5.4 + 2.16 * k for k in range(6)]
        xs_out = [-3.9 + 2.6 * k for k in range(4)]
        # chips de cada fileira: todos do mesmo tamanho (maior texto + margem)
        larg_in = max(Text(p, font_size=23).width for p in entrada) + 0.7
        larg_out = max(Text(p, font_size=32).width for p in saida) + 0.7
        chips_in = [chip(p, TEAL, fs=23, w=larg_in, h=0.82).move_to([x, -1.9, 0]) for p, x in zip(entrada, xs_in)]
        rot_in = Text("entrada", font_size=30, color=TEAL).move_to([-5.4, -2.75, 0])
        anot_in = anotacao("cada palavra vira um vetor h", [1.2, -2.75, 0])
        self.play(LaggedStart(*[FadeIn(c) for c in chips_in], lag_ratio=0.15),
                  FadeIn(rot_in), FadeIn(anot_in), run_time=1.9)
        self.wait(0.7)
        # alphas[t][j]: peso da saída t sobre a entrada j
        alphas = [[0.85, 0.05, 0.03, 0.03, 0.02, 0.02],
                  [0.05, 0.15, 0.72, 0.03, 0.03, 0.02],
                  [0.05, 0.78, 0.10, 0.03, 0.02, 0.02],
                  [0.02, 0.08, 0.03, 0.80, 0.04, 0.03]]
        msg = None
        for t, (palavra, x) in enumerate(zip(saida, xs_out)):
            chip_out = chip(palavra, BLUE, fs=32, w=larg_out, h=0.85).move_to([x, 1.9, 0])
            feixes = VGroup()
            for j, a in enumerate(alphas[t]):
                feixes.add(Line([xs_in[j], -1.5, 0], [x, 1.5, 0], color=YELLOW,
                                stroke_width=2 + 26 * a, stroke_opacity=0.25 + 0.75 * a))
            novo = topo(f'gerando "{palavra}": olha para a entrada', BLUE)
            anims = [FadeIn(chip_out), LaggedStart(*[Create(f) for f in feixes], lag_ratio=0.1)]
            if t == 0:
                anims.append(FadeIn(anotacao("palavra sendo gerada", [-3.9, 2.7, 0])))
            anims.append(Write(novo) if msg is None else FadeOut(msg))
            self.play(*anims, run_time=1.5)
            if msg is not None:
                self.play(FadeIn(novo), run_time=0.5)
            msg = novo
            self.wait(1.3)
            self.play(FadeOut(feixes), run_time=0.7)
        fecho = nota("a espessura do feixe é o peso αₜⱼ", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
