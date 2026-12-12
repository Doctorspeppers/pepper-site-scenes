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



class GuardarOSujeito(Scene):
    def construct(self):
        abertura(self, "Guardar o sujeito", Text("uma dimensão acesa por muito tempo", font_size=32, color=GREY_B))
        linha1 = ["Maria,", "que", "os", "alunos"]
        linha2 = ["viram", "ontem,", "sorriu."]
        # chips das palavras: todos do mesmo tamanho (maior texto + margem)
        larg_pal = max(Text(p, font_size=30).width for p in linha1 + linha2) + 0.7
        chips = {}
        for k, palavra in enumerate(linha1):
            chips[palavra] = chip(palavra, GREY_B, w=larg_pal, h=0.82).move_to([-4.2 + 2.8 * k, 2.15, 0])
        for k, palavra in enumerate(linha2):
            chips[palavra] = chip(palavra, GREY_B, w=larg_pal, h=0.82).move_to([-2.8 + 2.8 * k, 1.15, 0])
        ordem = linha1 + linha2
        self.play(LaggedStart(*[FadeIn(chips[p]) for p in ordem], lag_ratio=0.15), run_time=2.2)
        self.wait(0.8)
        # Memória: 6 dimensões; a primeira (sujeito) fica acesa, as outras piscam.
        barras, rotulos = [], []
        for k in range(6):
            x = -3.4 + 1.35 * k
            fundo = Rectangle(width=0.8, height=1.7, color=GREY_B, stroke_width=2,
                              fill_color=GREY_B, fill_opacity=0.08).move_to([x, -1.15, 0])
            barras.append(fundo)
        rot_sujeito = Text("sujeito", font_size=30, color=YELLOW).next_to(barras[0], DOWN, buff=0.2)
        rot_outras = Text("outras dimensões", font_size=30, color=GREY_B).next_to(barras[3], DOWN, buff=0.2)
        anot_celula = anotacao("célula de memória (cₜ)", [0, 0.35, 0])
        self.play(FadeIn(VGroup(*barras)), FadeIn(rot_sujeito), FadeIn(rot_outras),
                  FadeIn(anot_celula), run_time=1.4)
        def nivel(k, frac, cor):
            h = 1.7 * frac
            return Rectangle(width=0.8, height=h, color=cor, fill_color=cor, fill_opacity=0.85)\
                .move_to([-3.4 + 1.35 * k, -2.0 + h / 2, 0])
        niveis = [nivel(0, 0.04, YELLOW)] + [nivel(k, 0.04, TEAL) for k in range(1, 6)]
        anot_outras = anotacao("outras dimensões\nmudam sempre", [5.6, -1.15, 0])
        self.play(FadeIn(VGroup(*niveis)), FadeIn(anot_outras), run_time=0.9); self.wait(0.5)
        rng = np.random.default_rng(5)
        moldura = None
        for passo, palavra in enumerate(ordem):
            alvo = SurroundingRectangle(chips[palavra], color=WHITE, buff=0.1, stroke_width=4)
            novos = [nivel(0, 0.92, YELLOW)]
            for k in range(1, 6):
                novos.append(nivel(k, float(rng.uniform(0.15, 0.95)), TEAL))
            anims = [Transform(n, nv) for n, nv in zip(niveis, novos)]
            anims.append(Create(alvo) if moldura is None else Transform(moldura, alvo))
            if moldura is None:
                moldura = alvo
            self.play(*anims, run_time=1.25)
            self.wait(0.45)
        self.play(Indicate(chips["sorriu."], color=YELLOW, scale_factor=1.15),
                  Indicate(niveis[0], color=YELLOW, scale_factor=1.1), run_time=1.4)
        self.wait(1.0)
        fecho = nota("a célula guarda o sujeito até o verbo chegar", YELLOW)
        self.play(Write(fecho), run_time=1.2); self.wait(3.0)
