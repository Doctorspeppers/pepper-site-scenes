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
    rotulo = Text(txt, font_size=fs, color=WHITE)
    # margem interna minima: 0.35 por lado (largura) e 0.18 por lado (altura)
    largura = max(w, rotulo.width + 0.7)
    altura = max(h, rotulo.height + 0.36)
    caixa = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    return VGroup(caixa, rotulo).move_to(pos)


def tx(txt, pos, cor=WHITE, fs=32):
    return Text(txt, font_size=fs, color=cor).move_to(pos)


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



class PapeisComoContextos(Scene):
    def construct(self):
        abertura(self, "Papéis como contextos", Text("especialização é contexto e ferramentas", font_size=32, color=GREY_B))
        n = nota(self, None, "o mesmo problema, três janelas diferentes")
        problema = cx("problema", [0, 2.95, 0], YELLOW, 2.8, 0.75, 32)
        self.play(FadeIn(problema), run_time=0.9)
        self.wait(1.0)
        papeis = [("pesquisador", -4.2, BLUE, ["fontes", "resumos", "web"], "traz a evidência"),
                  ("codificador", 0, ORANGE, ["código", "testes", "terminal"], "produz a mudança"),
                  ("revisor", 4.2, GREEN, ["diff", "regras", "histórico"], "barra o erro")]
        # caixas irmas uniformes: mesma largura (maior texto do grupo + 0.7) e altura
        w_agentes = max(3.0, max(Text(p[0], font_size=30).width for p in papeis) + 0.7)
        w_chips = max(2.6, max(Text(it, font_size=27).width for p in papeis for it in p[3]) + 0.7)
        grupos = []
        for nome, x, cor, itens, papel in papeis:
            agente = cx(nome, [x, 1.55, 0], cor, w_agentes, 0.9, 30)
            contexto = RoundedRectangle(corner_radius=0.12, width=3.4, height=3.0, color=cor,
                                        fill_color=cor, fill_opacity=0.07, stroke_width=3).move_to([x, -0.8, 0])
            linhas = VGroup(*[cx(it, [x, 0.15 - 0.9*i, 0], cor, w_chips, 0.58, 27) for i, it in enumerate(itens)])
            rot_ctx = tx("contexto", [x, 0.95, 0], cor, 25)
            anot = tx(papel, [x, -2.72, 0], GREY_B, 25)
            grupos.append(VGroup(agente, contexto, linhas, rot_ctx, anot))
        for g in grupos:
            self.play(FadeIn(g, shift=UP*0.3), run_time=1.1)
            self.wait(0.7)
        fios = VGroup(seta([-1.25, 2.72, 0], [-3.55, 2.08, 0], BLUE),
                      Arrow(np.array([0, 2.52, 0], dtype=float), np.array([0, 2.03, 0], dtype=float), color=ORANGE, buff=0.03, stroke_width=7, max_tip_length_to_length_ratio=0.45),
                      seta([1.25, 2.72, 0], [3.55, 2.08, 0], GREEN))
        self.play(Create(fios), run_time=1.2)
        self.wait(1.4)
        n = nota(self, n, "não é só o prompt: é o que cada um pode ver e fazer", YELLOW)
        for g in grupos:
            self.play(Indicate(g[1], scale_factor=1.04), run_time=0.9)
            self.wait(0.4)
        n = nota(self, n, "papéis diferentes enxergam recortes diferentes", GREEN)
        self.wait(3.0)
