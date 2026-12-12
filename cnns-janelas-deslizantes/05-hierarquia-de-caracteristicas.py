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



class HierarquiaDeCaracteristicas(Scene):
    def construct(self):
        abertura(self, "Hierarquia de características", Text("de bordas a objetos", font_size=32, color=GREY_B))
        rng = np.random.default_rng(11)
        etapas = [("bordas", TEAL, 4), ("texturas", BLUE, 3), ("partes", PURPLE, 2)]
        grupos, rotulos = [], []
        xs = [-4.9, -1.7, 1.5]
        for (nome, cor, n), x in zip(etapas, xs):
            mat = rng.uniform(0.1, 1.0, size=(n, n)).tolist()
            g = grade(mat, [x, 0.75, 0], cel=0.62, cor=cor)
            grupos.append(g)
            rotulos.append(Text(nome, font_size=32, color=cor).next_to(g, DOWN, buff=0.3))
        objeto = chip("gato", YELLOW, fs=34, h=0.85).move_to([4.9, 0.75, 0])
        rot_obj = Text("objeto", font_size=32, color=YELLOW).next_to(objeto, DOWN, buff=0.3)
        anot_etapas = [anotacao(t, [x, -1.75, 0]) for t, x in
                       zip(["linhas e cantos", "padrões repetidos", "olho, orelha…", "a classe final"],
                           [-4.9, -1.7, 1.5, 4.9])]
        setas = VGroup(*[Arrow([x + 1.05, 0.75, 0], [x + 2.15, 0.75, 0], color=WHITE,
                               buff=0.05, stroke_width=6) for x in [-4.9, -1.7, 1.5]])
        for g, r, an in zip(grupos, rotulos, anot_etapas):
            self.play(FadeIn(g), FadeIn(r), FadeIn(an), run_time=1.3)
            self.wait(0.5)
        self.play(LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.3),
                  FadeIn(objeto), FadeIn(rot_obj), FadeIn(anot_etapas[3]), run_time=2.0)
        self.wait(1.6)
        tudo = VGroup(*grupos, *rotulos, objeto, rot_obj, setas, *anot_etapas)
        self.play(FadeOut(tudo), run_time=1.0)
        img = [[0.1 + 0.75 * float(np.exp(-((i - 3) ** 2 + (j - 3) ** 2) / 4.0)) for j in range(7)] for i in range(7)]
        imagem = grade(img, [-3.6, 0.45, 0], cel=0.62, cor=TEAL)
        rot_i = Text("imagem original", font_size=32, color=TEAL).next_to(imagem, UP, buff=0.25)
        self.play(FadeIn(imagem), FadeIn(rot_i), run_time=1.4)
        msg = None
        caixa_r = None
        for k, (lado, cor, texto) in enumerate([(3, TEAL, "camada 1: cada neurônio vê 3×3"),
                                                (5, BLUE, "camada 2: o campo cresce"),
                                                (7, PURPLE, "camada 3: vê quase tudo")]):
            alvo = SurroundingRectangle(
                VGroup(*[Square(side_length=0.62).move_to(
                    celula_pos([-3.6, 0.45, 0], 7, 7, 3 + a, 3 + b, 0.62))
                    for a in (-(lado // 2), lado // 2) for b in (-(lado // 2), lado // 2)]),
                color=cor, buff=0.07, stroke_width=5)
            novo = Text(texto, font_size=34, color=cor).move_to([3.1, 0.45, 0])
            anims = [Write(novo) if k == 0 else FadeOut(msg)]
            if k == 0:
                anims.append(FadeIn(anotacao("janela que ele enxerga", [3.1, -0.55, 0])))
            anims.append(Create(alvo) if caixa_r is None else Transform(caixa_r, alvo))
            if caixa_r is None:
                caixa_r = alvo
            self.play(*anims, run_time=1.1)
            if k > 0:
                self.play(FadeIn(novo), run_time=0.5)
            msg = novo
            self.wait(1.4)
        fecho = nota("campo receptivo cresce; os conceitos também", YELLOW)
        self.play(Write(fecho), run_time=1.2); self.wait(3.0)
