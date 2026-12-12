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



class EsteiraDaLstm(Scene):
    def construct(self):
        abertura(self, "A esteira da LSTM", Text("três portas sobre a célula", font_size=32, color=GREY_B))
        esteira = Line([-5.8, 1.55, 0], [5.8, 1.55, 0], color=YELLOW, stroke_width=14)
        seta_esteira = Arrow([5.0, 1.55, 0], [6.15, 1.55, 0], color=YELLOW, buff=0, stroke_width=8)
        rot_c = MathTex(r"\mathbf{c}_t", color=YELLOW).next_to(esteira, UP, buff=0.3).shift(LEFT * 4.6)
        pacote = Dot([-5.2, 1.55, 0], color=WHITE, radius=0.17)
        anot_esteira = anotacao("memória de longo prazo", [3.9, 2.25, 0])
        self.play(Create(esteira), GrowArrow(seta_esteira), Write(rot_c),
                  FadeIn(anot_esteira), run_time=1.8)
        self.play(FadeIn(pacote), run_time=0.7); self.wait(0.6)
        portas = [("esquecer  f", RED, -3.9, "f decide o que apagar da esteira"),
                  ("entrada  i", GREEN, 0.0, "i decide o que escrever de novo"),
                  ("saída  o", BLUE, 3.9, "o decide o que mostrar como hₜ")]
        # portas: todas do mesmo tamanho (maior texto + margem), mesma altura
        larg_portas = max(Text(nome, font_size=32).width for nome, _, _, _ in portas) + 0.7
        caixas, setas = [], []
        for nome, cor, x, _ in portas:
            caixas.append(caixa(nome, cor, w=larg_portas, h=0.9, fs=32).move_to([x, -0.35, 0]))
            setas.append(Arrow([x, 0.18, 0], [x, 1.32, 0], color=cor, buff=0.05, stroke_width=6))
        palavra = chip("palavra nova", GREY_B).move_to([0, -1.75, 0])
        self.play(LaggedStart(*[FadeIn(c) for c in caixas], lag_ratio=0.25),
                  LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.25), run_time=2.2)
        anot_palavra = anotacao("entra em todas as portas", [0, -2.55, 0])
        self.play(FadeIn(palavra), FadeIn(anot_palavra), run_time=0.9); self.wait(0.6)
        msg = None
        for (nome, cor, x, texto), cx in zip(portas, caixas):
            novo = topo(texto, cor)
            anims = [Indicate(cx, color=cor, scale_factor=1.12),
                     pacote.animate.move_to([x, 1.55, 0])]
            anims.append(Write(novo) if msg is None else FadeOut(msg))
            self.play(*anims, run_time=1.2)
            if msg is not None:
                self.play(FadeIn(novo), run_time=0.5)
            msg = novo
            self.wait(1.1)
        self.play(pacote.animate.move_to([5.6, 1.55, 0]), run_time=1.2); self.wait(0.6)
        eq = MathTex(r"\mathbf{c}_t = \mathbf{f}_t \odot \mathbf{c}_{t-1} + \mathbf{i}_t \odot \tilde{\mathbf{c}}_t",
                     color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeOut(msg), Write(eq), run_time=1.6); self.wait(3.2)
