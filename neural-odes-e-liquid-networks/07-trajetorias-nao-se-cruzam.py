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


class TrajetoriasNaoSeCruzam(Scene):
    def construct(self):
        abertura(self, "Trajetórias não se cruzam", Text("o limite topológico dos fluxos de ODE", font_size=32, color=GREY_B))
        rng = np.random.default_rng(5)
        # duas classes entrelaçadas: anel interno azul, anel externo laranja
        internos = VGroup()
        externos = VGroup()
        for k in range(10):
            a = k * 2 * np.pi / 10
            internos.add(Dot([1.05*np.cos(a), 0.65 + 1.05*np.sin(a), 0], color=BLUE, radius=0.13))
            externos.add(Dot([2.35*np.cos(a + 0.31), 0.65 + 2.35*np.sin(a + 0.31), 0], color=ORANGE, radius=0.13))
        rot_i = rotulo("classe A", [0, 0.65, 0], BLUE, 32)
        self.play(LaggedStart(*[FadeIn(p) for p in internos], lag_ratio=0.1),
                  LaggedStart(*[FadeIn(p) for p in externos], lag_ratio=0.1), FadeIn(rot_i), run_time=2.8)
        nota = rotulo("anel laranja = classe B", [0, -2.45, 0], GREY_B, 25)
        self.play(FadeIn(nota), run_time=0.9)
        leg = legenda(self, None, "uma classe dentro da outra: separar sem cruzar?")
        self.wait(2.4)
        # tentativas de trajetória que teriam de cruzar
        tentativas = VGroup()
        for a in [0.5, 2.4, 4.4]:
            ini = np.array([1.05*np.cos(a), 0.65 + 1.05*np.sin(a), 0])
            fim = np.array([4.6*np.cos(a), 0.65 + 2.2*np.sin(a), 0])
            tentativas.add(DashedLine(ini, fim, color=RED, stroke_width=4))
        leg = legenda(self, leg, "sair do anel exige cruzar trajetórias — proibido", RED)
        nota2 = rotulo("fluxo de ODE: homeomorfismo\nnão rasga nem cola o espaço", [-4.2, 2.85, 0], GREY_B, 25)
        self.play(LaggedStart(*[Create(t) for t in tentativas], lag_ratio=0.3), FadeIn(nota2), run_time=2.6)
        self.wait(2.6)
        # levantar para dimensão extra
        self.play(FadeOut(tentativas), FadeOut(nota), FadeOut(nota2), run_time=0.8)
        plano = Line([-5.8, -1.15, 0], [5.8, -1.15, 0], color=GREY_B, stroke_width=3)
        rot_z = rotulo("dimensão extra z", [2.5, 3.25, 0], TEAL, 34)
        seta_z = seta([5.9, -1.15, 0], [5.9, 2.6, 0], TEAL, buff=0.02)
        leg = legenda(self, leg, "a saída: levantar uma classe para outra dimensão", TEAL)
        anims = [p.animate.shift(UP * 1.55 + LEFT * 2.6) for p in internos]
        anims += [p.animate.shift(RIGHT * 2.6) for p in externos]
        anims.append(rot_i.animate.shift(UP * 1.55 + LEFT * 2.6))
        self.play(Create(plano), GrowArrow(seta_z), FadeIn(rot_z), *anims, run_time=3.2)
        self.wait(2.2)
        leg = legenda(self, leg, "com z extra, a separação aparece (Neural ODE aumentada)", GREEN)
        self.play(Indicate(internos, color=BLUE), Indicate(externos, color=ORANGE), run_time=2.4)
        self.wait(3.2)
