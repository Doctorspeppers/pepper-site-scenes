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


class OverSmoothing(Scene):
    def construct(self):
        abertura(self, "Over-smoothing", Text("camadas demais apagam a identidade", font_size=32, color=GREY_B))
        rng = np.random.default_rng(7)
        pos = [np.array([3.4*np.cos(a), 0.65 + 2.0*np.sin(a), 0]) for a in np.linspace(0, 2*np.pi, 9)[:-1]]
        pos.append(np.array([0, 0.65, 0]))
        lig = [(i, (i+1) % 8) for i in range(8)] + [(8, i) for i in range(0, 8, 2)]
        linhas = VGroup(*[aresta(pos[i], pos[j]) for i, j in lig])
        cores0 = [RED, ORANGE, YELLOW, GREEN, TEAL, BLUE, PURPLE, PINK, WHITE]
        nos = VGroup(*[no(p, "", c, r=0.36) for p, c in zip(pos, cores0)])
        self.play(FadeIn(linhas), LaggedStart(*[FadeIn(n) for n in nos], lag_ratio=0.12), run_time=2.4)
        nota = rotulo("cor = vetor de características do nó", [0, 3.3, 0], GREY_B, 25)
        self.play(FadeIn(nota), run_time=0.8)
        leg = legenda(self, None, "cada nó começa com uma cor própria")
        self.wait(2.0)
        cinza = "#8a8f98"
        for camada in range(1, 5):
            frac = camada / 4
            anims = []
            for n, c0 in zip(nos, cores0):
                alvo = interpolate_color(c0, ManimColor(cinza), frac)
                anims.append(n[0].animate.set_fill(alvo, opacity=0.55).set_stroke(alvo))
            leg = legenda(self, leg, f"camada {camada}: as cores se misturam com os vizinhos")
            self.play(*anims, run_time=1.5)
            self.wait(0.4)
        leg = legenda(self, leg, "over-smoothing: todos os nós ficam iguais", RED)
        self.wait(2.6)
        # antídoto: residual devolve as cores
        anims = [n[0].animate.set_fill(c, opacity=0.5).set_stroke(c) for n, c in zip(nos, cores0)]
        eq = MathTex(r"h \leftarrow h + \mathrm{GNN}(h)", color=GREEN).scale(1.0).to_edge(DOWN, buff=0.35)
        self.play(*anims, FadeOut(leg), Write(eq), run_time=2.6)
        self.wait(2.2)
        self.play(FadeOut(eq), run_time=0.5)
        leg = legenda(self, None, "conexões residuais guardam quem cada nó era", GREEN)
        self.wait(3.2)
