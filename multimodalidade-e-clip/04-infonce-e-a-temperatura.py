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


class InfoNCEETemperatura(Scene):
    def construct(self):
        abertura(self, "InfoNCE e a temperatura", Text("softmax sobre similaridades", font_size=32, color=GREY_B))
        sims = [0.30, 0.10, 0.05]
        probs = [0.93, 0.05, 0.02]
        cores = [GREEN, ORANGE, RED]
        nomes = ["par certo", "outro texto", "outro texto"]
        xs = [-3.6, 0.0, 3.6]
        base_y = -1.7
        eixo = Line([-5.6, base_y, 0], [5.6, base_y, 0], color=GREY_B, stroke_width=4)
        barras = VGroup()
        vals = VGroup()
        rots = VGroup()
        for x, s, c, n in zip(xs, sims, cores, nomes):
            h = 0.6 + s * 7
            b = Rectangle(width=1.7, height=h, color=c, fill_color=c, fill_opacity=0.55).move_to([x, base_y + h/2, 0])
            barras.add(b)
            vals.add(rotulo(f"{s:.2f}".replace(".", ","), [x, base_y + h + 0.45, 0], c, 34))
            rots.add(rotulo(n, [x, base_y - 0.5, 0], GREY_B))
        self.play(Create(eixo), LaggedStart(*[FadeIn(b) for b in barras], lag_ratio=0.2),
                  FadeIn(vals), FadeIn(rots), run_time=2.6)
        leg = legenda(self, None, "similaridades brutas: perto demais umas das outras")
        self.wait(2.6)
        eq = MathTex(r"\mathcal{L} = -\log \frac{e^{s/\tau}}{\sum_j e^{s_j/\tau}}", color=YELLOW).scale(1.05).move_to([0, 2.75, 0])
        nota = rotulo("−log pune prob. baixa do par certo", [0, -2.9, 0], GREY_B, 25)
        self.play(Write(eq), FadeIn(nota), run_time=2.2)
        leg = legenda(self, leg, "dividir por τ pequeno amplia as diferenças", YELLOW)
        self.wait(2.4)
        anims = []
        novos_vals = VGroup()
        for b, v, x, p, c in zip(barras, vals, xs, probs, cores):
            h = 0.35 + p * 3.6
            alvo = Rectangle(width=1.7, height=h, color=c, fill_color=c, fill_opacity=0.75).move_to([x, base_y + h/2, 0])
            anims.append(Transform(b, alvo))
            novos_vals.add(rotulo(f"{p:.2f}".replace(".", ","), [x, base_y + h + 0.45, 0], c, 36))
        anims += [FadeOut(vals), FadeIn(novos_vals)]
        nota2 = rotulo("τ é aprendido junto com as redes", [0, -2.9, 0], GREY_B, 25)
        anims += [FadeOut(nota), FadeIn(nota2)]
        self.play(*anims, run_time=3.0, rate_func=smooth)
        leg = legenda(self, leg, "viram probabilidades: 0,93 contra 0,05 e 0,02", GREEN)
        self.wait(3.4)
