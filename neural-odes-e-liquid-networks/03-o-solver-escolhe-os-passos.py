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


class SolverEscolhePassos(Scene):
    def construct(self):
        abertura(self, "O solver escolhe os passos", Text("profundidade adaptativa, exemplo a exemplo", font_size=32, color=GREY_B))
        def curva_fn(t):
            return 0.4 + 1.7 * np.exp(-((t - 5.2) ** 2) / 1.1) + 0.25 * np.sin(t * 0.7)
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 2.6, 1], x_length=10.6, y_length=4.5,
                    axis_config={"color": GREY_B}).move_to([0, 0.75, 0])
        curva = axes.plot(curva_fn, x_range=[0, 10], color=TEAL, stroke_width=6)
        self.play(Create(axes), run_time=1.6)
        self.play(Create(curva), run_time=2.6)
        leg = legenda(self, None, "uma trajetória com trecho suave e trecho curvo")
        self.wait(2.2)
        # passos: longos no suave, curtos na curva
        ts = [0, 1.8, 3.4, 4.3, 4.8, 5.2, 5.6, 6.1, 7.2, 8.6, 10]
        pontos = VGroup(*[Dot(axes.c2p(t, curva_fn(t)), color=YELLOW, radius=0.11) for t in ts])
        segs = VGroup(*[Line(axes.c2p(ts[k], curva_fn(ts[k])), axes.c2p(ts[k+1], curva_fn(ts[k+1])),
                             color=YELLOW, stroke_width=4) for k in range(len(ts) - 1)])
        w_nfe = max(3.0, max(Text(f"NFE: {k}", font_size=34).width for k in range(11)) + 0.7)
        contador = caixa([4.6, 2.85, 0], w_nfe, 0.9, "NFE: 0", YELLOW, 34)
        nota = rotulo("NFE: nº de avaliações de f", [1.1, 2.85, 0], GREY_B, 25)
        self.play(FadeIn(contador), FadeIn(nota), run_time=1.0)
        leg = legenda(self, leg, "passos longos no suave, curtos onde curva", YELLOW)
        for k in range(len(ts) - 1):
            novo = caixa([4.6, 2.85, 0], w_nfe, 0.9, f"NFE: {k+1}", YELLOW, 34)
            self.play(Create(segs[k]), FadeIn(pontos[k]), FadeOut(contador), FadeIn(novo), run_time=0.85)
            contador = novo
        self.play(FadeIn(pontos[-1]), run_time=0.6)
        self.wait(2.0)
        leg = legenda(self, leg, "exemplo fácil usa poucos passos; difícil, muitos", GREEN)
        suave = axes.plot(lambda t: 0.6 + 0.18 * t, x_range=[0, 10], color=GREEN, stroke_width=6)
        poucos = VGroup(*[Dot(axes.c2p(t, 0.6 + 0.18 * t), color=GREEN, radius=0.11) for t in [0, 3.3, 6.6, 10]])
        novo = caixa([4.6, 2.85, 0], w_nfe, 0.9, "NFE: 3", GREEN, 34)
        nota2 = rotulo("tolerância menor = mais passos e precisão", [-3.5, -2.4, 0], GREY_B, 25)
        self.play(FadeOut(segs), FadeOut(pontos), Transform(curva, suave), FadeIn(poucos),
                  FadeOut(contador), FadeIn(novo), FadeIn(nota2), run_time=2.8)
        self.wait(3.4)
