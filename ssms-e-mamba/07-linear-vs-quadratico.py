"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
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


def legenda(scene, antiga, texto, cor=WHITE):
    """Legenda na faixa inferior; substitui a anterior, nunca empilha."""
    nova = Text(texto, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if antiga is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(antiga, shift=DOWN * 0.2), FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova


def no(p, rotulo="", cor=BLUE, r=0.34):
    c = Circle(radius=r, color=cor, fill_color=cor, fill_opacity=0.28, stroke_width=5)
    c.move_to(p)
    g = VGroup(c)
    if rotulo:
        g.add(Text(rotulo, font_size=30, color=WHITE).move_to(p))
    return g


def aresta(a, b, cor=GREY_B, largura=4):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float), color=cor, stroke_width=largura)


def seta(a, b, cor=YELLOW, largura=6, buff=0.4):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float), color=cor,
                 stroke_width=largura, buff=buff, max_tip_length_to_length_ratio=0.18)


def caixa(p, w, h, rotulo, cor=BLUE, fonte=30):
    # margem interna mínima: 0.35 por lado na horizontal, 0.18 na vertical
    texto = Text(rotulo, font_size=fonte, color=WHITE)
    r = RoundedRectangle(width=max(w, texto.width + 0.7),
                         height=max(h, texto.height + 0.36), corner_radius=0.12, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=4).move_to(p)
    return VGroup(r, texto.move_to(p))


def rotulo(texto, p, cor=WHITE, fonte=32):
    return Text(texto, font_size=fonte, color=cor).move_to(p)


class LinearVsQuadratico(Scene):
    def construct(self):
        abertura(self, "Linear vs. quadrático", Text("custo constante, memória comprimida", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=8.4, y_length=4.8,
                    axis_config={"color": GREY_B}).move_to([-1.4, 0.75, 0])
        rot_l = rotulo("comprimento L", [2.9, -2.0, 0], GREY_B)
        rot_c = rotulo("custo", [-5.15, 3.3, 0], GREY_B)
        self.play(Create(axes), FadeIn(rot_l), FadeIn(rot_c), run_time=1.8)
        quad = axes.plot(lambda t: 0.1 * t * t, x_range=[0, 10], color=RED, stroke_width=6)
        lin = axes.plot(lambda t: 0.75 * t, x_range=[0, 10], color=GREEN, stroke_width=6)
        rot_q = rotulo("atenção O(L²)", [1.9, 2.75, 0], RED, 34)
        rot_lin = rotulo("Mamba O(L)", [2.2, 0.35, 0], GREEN, 34)
        self.play(Create(quad), FadeIn(rot_q), run_time=2.4)
        leg = legenda(self, None, "a curva quadrática dispara com o contexto", RED)
        self.wait(2.0)
        nota = rotulo("estado fixo ≠\nmemória infinita", [4.9, 2.2, 0], GREY_B, 25)
        self.play(Create(lin), FadeIn(rot_lin), FadeIn(nota), run_time=2.4)
        leg = legenda(self, leg, "o SSM cresce em linha reta, estado de tamanho fixo", GREEN)
        self.wait(2.8)
        # o preço: cópia exata falha
        self.play(FadeOut(VGroup(axes, quad, lin, rot_q, rot_lin, rot_l, rot_c, nota)), run_time=1.0)
        w_seq = max(1.15, max(Text(str(v), font_size=34).width
                              for v in [7, 3, 9, 1, 8, 4, "?"]) + 0.7)
        seq = VGroup(*[caixa([-5.6 + k * 1.45, 1.9, 0], w_seq, 0.9, str(v), BLUE, 34)
                       for k, v in enumerate([7, 3, 9, 1, 8, 4])])
        estado = caixa([0, 0.35, 0], 3.4, 1.05, "estado fixo", TEAL, 32)
        seta1 = seta([0, 1.35, 0], [0, 0.95, 0], TEAL, buff=0.02)
        leg = legenda(self, leg, "o preço: tudo precisa caber num estado comprimido", TEAL)
        nota2 = rotulo("compressão perde detalhe", [4.1, 0.35, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(s) for s in seq], lag_ratio=0.15), FadeIn(estado), GrowArrow(seta1), FadeIn(nota2), run_time=2.8)
        self.wait(2.0)
        saida = VGroup(*[caixa([-5.6 + k * 1.45, -1.35, 0], w_seq, 0.9, str(v), GREEN if v != "?" else RED, 34)
                        for k, v in enumerate([7, 3, "?", 1, 8, 4])])
        seta2 = seta([0, -0.25, 0], [0, -0.8, 0], TEAL, buff=0.02)
        leg = legenda(self, leg, "cópia exata de longe pode falhar no gargalo", RED)
        self.play(GrowArrow(seta2), LaggedStart(*[FadeIn(s) for s in saida], lag_ratio=0.15), run_time=2.6)
        self.wait(3.4)
