"""Cena da serie Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def cx(txt, pos, cor=BLUE, w=2.6, h=0.95, fs=30):
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura).
    # Blocos irmãos do mesmo diagrama recebem o mesmo w/h nas chamadas.
    # texto centrado linha a linha dentro da caixa (feedback Pepper)
    rotulo = VGroup(*[Text(l, font_size=fs, color=WHITE) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
    largura = max(w, rotulo.width + 0.7)
    altura = max(h, rotulo.height + 0.36)
    caixa = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    return VGroup(caixa, rotulo).move_to(pos)


def tx(txt, pos, cor=WHITE, fs=32):
    return VGroup(*[Text(l, font_size=fs, color=cor) for l in txt.split("\n")]).arrange(DOWN, buff=0.09).move_to(pos)


def linha(a, b, cor=GREY_B, w=4, op=1.0):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float),
                color=cor, stroke_width=w, stroke_opacity=op)


def seta(a, b, cor=GREY_B, w=5):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float),
                 color=cor, buff=0.05, stroke_width=w,
                 max_tip_length_to_length_ratio=0.18)


def ponto(pos, cor=YELLOW, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)


def curva(pts, cor=BLUE, w=5, op=1.0):
    c = VMobject(color=cor, stroke_width=w, stroke_opacity=op)
    c.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    return c


def nota(scene, atual, txt, cor=GREY_B):
    nova = Text(txt, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if atual is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(atual, shift=DOWN * 0.15),
                   FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova



class OEspectroDosVerificadores(Scene):
    def construct(self):
        abertura(self, "O espectro dos verificadores", Text("do espelho ao oráculo", font_size=32, color=GREY_B))
        n = nota(self, None, "quem diz se a tentativa deu certo?")
        cores = [RED, ORANGE, YELLOW, GREEN_B, GREEN]
        segmentos = VGroup(*[Rectangle(width=2.2, height=0.55, color=c, fill_color=c,
                                        fill_opacity=0.55, stroke_width=2).move_to([-4.4 + 2.2*i, 0.2, 0])
                             for i, c in enumerate(cores)])
        self.play(LaggedStart(*[FadeIn(s, shift=UP*0.3) for s in segmentos], lag_ratio=0.25), run_time=2.0)
        espelho = VGroup(Ellipse(width=1.1, height=1.7, color=BLUE, fill_color=BLUE, fill_opacity=0.18, stroke_width=4),
                         ponto([0, 0.15, 0], BLUE, 0.14)).move_to([-4.9, 1.95, 0])
        rot_esp = tx("o modelo se julga", [-4.9, -0.75, 0], RED, 30)
        semaforo = VGroup(RoundedRectangle(corner_radius=0.15, width=0.85, height=2.0, color=GREY_B, stroke_width=3),
                          ponto([0, 0.6, 0], RED, 0.17), ponto([0, 0, 0], YELLOW, 0.17),
                          ponto([0, -0.6, 0], GREEN, 0.17)).move_to([4.9, 1.95, 0])
        rot_sem = tx("testes executam", [4.9, -0.75, 0], GREEN, 30)
        self.play(FadeIn(espelho), FadeIn(rot_esp), run_time=1.0); self.wait(1.2)
        self.play(FadeIn(semaforo), FadeIn(rot_sem), run_time=1.0); self.wait(1.2)
        rotulos = [("autojulgamento", RED), ("crítico treinado", ORANGE), ("regras e tipos", YELLOW),
                   ("testes", GREEN_B), ("oráculo do mundo", GREEN)]
        for i, (txt, cor) in enumerate(rotulos):
            rot = tx(txt, [-4.4 + 2.2*i, -1.65, 0], cor, 24)
            if rot.width > 1.95:
                rot.scale(1.95 / rot.width)  # respiro entre rotulos
            self.play(FadeIn(rot, shift=UP*0.2), Indicate(segmentos[i], color=cor, scale_factor=1.08), run_time=0.95)
            self.wait(0.55)
        nota_menos = tx("← menos confiável", [-4.4, 0.85, 0], GREY_B, 25)
        nota_mais = tx("mais confiável →", [4.4, 0.85, 0], GREY_B, 25)
        nota_sinal = tx("sinal externo\nvale mais", [0, 2.1, 0], GREY_B, 25)
        marcador = ponto([-4.4, 0.2, 0], WHITE, 0.13)
        self.play(FadeIn(marcador), FadeIn(nota_menos), FadeIn(nota_mais), FadeIn(nota_sinal), run_time=0.7)
        n = nota(self, n, "quanto mais externo o verificador, mais confiável", YELLOW)
        self.play(marcador.animate.move_to([4.4, 0.2, 0]), run_time=3.2)
        self.wait(1.0)
        n = nota(self, n, "reflexão boa precisa de um sinal que não mente", GREEN)
        self.wait(3.0)
