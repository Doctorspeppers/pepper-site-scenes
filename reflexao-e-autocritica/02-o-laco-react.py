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



class OLacoReAct(Scene):
    def construct(self):
        abertura(self, "O laço ReAct", Text("pensar, agir, observar", font_size=32, color=GREY_B))
        n = nota(self, None, "raciocínio e ação se alternam, passo a passo")
        pensar = cx("pensar", [-3.4, 1.9, 0], BLUE, 2.9, 0.95)
        agir = cx("agir", [-5.1, -1.1, 0], ORANGE, 2.9, 0.95)
        observar = cx("observar", [-1.55, -1.1, 0], GREEN, 2.9, 0.95)
        nota_pensar = tx("planeja o próximo passo", [-3.4, 2.85, 0], GREY_B, 25)
        nota_agir = tx("chama uma ferramenta", [-5.15, -2.1, 0], GREY_B, 22)
        nota_observar = tx("lê o resultado real", [-1.4, -2.1, 0], GREY_B, 22)
        setas = VGroup(seta([-4.3, 1.45, 0], [-4.9, -0.45, 0], ORANGE),
                       seta([-3.55, -1.1, 0], [-3.35, -1.1, 0], GREEN),
                       seta([-1.9, -0.45, 0], [-2.6, 1.45, 0], BLUE))
        # seta agir->observar mais longa, por cima da nota
        setas[1] = seta([-3.68, -1.1, 0], [-3.08, -1.1, 0], GREEN)
        self.play(FadeIn(pensar, shift=DOWN*0.3), FadeIn(nota_pensar), run_time=0.9); self.wait(0.8)
        self.play(Create(setas[0]), FadeIn(agir, shift=DOWN*0.3), FadeIn(nota_agir), run_time=1.1); self.wait(0.8)
        self.play(Create(setas[1]), FadeIn(observar, shift=DOWN*0.3), FadeIn(nota_observar), run_time=1.1); self.wait(0.8)
        self.play(Create(setas[2]), run_time=0.9)
        n = nota(self, n, "a observação volta e muda o próximo pensamento")
        self.wait(1.6)
        titulo_fita = tx("histórico h", [3.9, 2.95, 0], YELLOW, 34)
        nota_fita = tx("tudo entra\nno contexto", [1.05, -1.1, 0], GREY_B, 20)  # longe da legenda
        self.play(FadeIn(titulo_fita), FadeIn(nota_fita), run_time=0.7)
        itens = [("pensamento", BLUE), ("ação: buscar", ORANGE), ("observação", GREEN),
                 ("pensamento", BLUE), ("ação: testar", ORANGE), ("observação", GREEN)]
        pulso = ponto([-3.4, 2.65, 0], YELLOW, 0.11)  # sobre a borda, nao sobre o texto
        self.play(FadeIn(pulso), run_time=0.5)
        destinos = [[-5.1,-0.35,0], [-1.55,-0.35,0], [-3.4,2.65,0]]
        for i, (txt, cor) in enumerate(itens):
            item = cx(txt, [3.9, 2.1 - 0.9 * i, 0], cor, 3.4, 0.6, 25)  # respiro >=0.25 entre chips
            self.play(pulso.animate.move_to(destinos[i % 3]), FadeIn(item, shift=LEFT*0.3), run_time=1.0)
            self.wait(0.45)
        n = nota(self, n, "o contexto cresce: e a memória do laço", YELLOW)
        self.wait(3.0)
