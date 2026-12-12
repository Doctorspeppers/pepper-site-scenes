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



class CodificacaoPosicional(Scene):
    def construct(self):
        abertura(self, "Codificação posicional", Text("atenção não sabe a ordem", font_size=32, color=GREY_B))
        # chips todos do mesmo tamanho (maior texto + margem)
        larg_pal = max(Text(p, font_size=30).width for p in ["gato", "mordeu", "cão"]) + 0.7
        frase1 = [chip(p, TEAL, w=larg_pal, h=0.82).move_to([x, 1.9, 0]) for p, x in zip(["gato", "mordeu", "cão"], [-3.2, 0, 3.2])]
        anot_ordem = anotacao("a ordem muda o sentido", [0, 1.05, 0])
        self.play(LaggedStart(*[FadeIn(c) for c in frase1], lag_ratio=0.2),
                  FadeIn(anot_ordem), run_time=1.6)
        msg = topo("sem posição, embaralhar não muda nada", RED)
        self.play(Write(msg), run_time=1.2); self.wait(1.0)
        self.play(frase1[0].animate.move_to([3.2, 1.9, 0]),
                  frase1[2].animate.move_to([-3.2, 1.9, 0]), run_time=1.8)
        self.wait(1.4)
        self.play(FadeOut(VGroup(*frase1, anot_ordem)), run_time=0.9)
        axes = Axes(x_range=[0, 6.28, 3.14], y_range=[-1, 1, 1], x_length=7.6, y_length=2.6,
                    axis_config={"color": GREY_B}).move_to([-1.2, 0.75, 0])
        curvas = VGroup(
            axes.plot(lambda x: np.sin(x), x_range=[0, 6.28], color=TEAL, stroke_width=5),
            axes.plot(lambda x: np.sin(2 * x), x_range=[0, 6.28], color=YELLOW, stroke_width=5),
            axes.plot(lambda x: np.sin(4 * x), x_range=[0, 6.28], color=PURPLE, stroke_width=5))
        rot_curvas = Text("senos de frequências crescentes", font_size=30, color=GREY_B)\
            .next_to(axes, DOWN, buff=0.25)
        msg2 = topo("a solução: somar senos e cossenos", TEAL)
        self.play(Create(axes), FadeOut(msg), run_time=1.0); self.play(FadeIn(msg2), run_time=0.6)
        msg = msg2
        anot_freq = anotacao("frequência = escala", [4.85, 0.75, 0])
        self.play(LaggedStart(*[Create(c) for c in curvas], lag_ratio=0.3),
                  FadeIn(rot_curvas), FadeIn(anot_freq), run_time=2.8)
        self.wait(1.4)
        assinaturas = VGroup()
        for pos in range(6):
            x = -4.6 + 1.85 * pos
            for k, freq in enumerate([1, 2, 4, 8]):
                v = np.sin((pos + 1) * freq / 3.0) if k % 2 == 0 else np.cos((pos + 1) * freq / 3.0)
                h = 0.15 + 0.55 * abs(v)
                assinaturas.add(Rectangle(width=0.3, height=h, color=YELLOW,
                                          fill_color=YELLOW, fill_opacity=0.85)
                                .move_to([x - 0.55 + 0.37 * k, -2.15 + h / 2, 0]))
            assinaturas.add(Text(f"pos {pos + 1}", font_size=30, color=GREY_B).move_to([x, -2.55, 0]))
        anot_soma = anotacao("somado ao embedding", [4.85, -1.15, 0])
        self.play(FadeIn(assinaturas), FadeIn(anot_soma), run_time=1.8); self.wait(1.4)
        fecho = nota("cada posição ganha uma assinatura única", YELLOW)
        self.play(FadeOut(msg), run_time=0.6); self.play(FadeIn(fecho), run_time=0.6); self.wait(3.0)
