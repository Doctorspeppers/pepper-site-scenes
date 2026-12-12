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



class MVezesNVirandoMMaisN(Scene):
    def construct(self):
        abertura(self, "M x N virando M + N", Text("um protocolo no lugar do emaranhado", font_size=32, color=GREY_B))
        n = nota(self, None, "cada aplicação, uma integração sob medida para cada ferramenta")
        # as duas colunas sao irmas: mesma largura/altura e mesma fonte
        w_grupo = max(3.2, max(Text(t, font_size=29).width
                               for t in ["app 1", "ferramenta 1"]) + 0.7)
        apps = VGroup(*[cx("app " + str(i+1), [-5.0, 1.9 - 1.55*i, 0], BLUE, w_grupo, 0.9, 29) for i in range(3)])
        tools = VGroup(*[cx("ferramenta " + str(i+1), [5.0, 1.9 - 1.55*i, 0], ORANGE, w_grupo, 0.9, 29) for i in range(3)])
        anot_apps = tx("aplicações (clientes)", [-5.0, 2.85, 0], GREY_B, 25)
        anot_tools = tx("serviços externos", [5.0, 2.85, 0], GREY_B, 25)
        self.play(FadeIn(apps), FadeIn(tools), FadeIn(anot_apps), FadeIn(anot_tools), run_time=1.2)
        self.wait(0.9)
        fios = VGroup()
        for i in range(3):
            for j in range(3):
                fios.add(linha([-5.0 + w_grupo/2, 1.9 - 1.55*i, 0], [5.0 - w_grupo/2, 1.9 - 1.55*j, 0],
                               [BLUE, ORANGE, RED][(i + j) % 3], 3, 0.65))
        self.play(LaggedStart(*[Create(f) for f in fios], lag_ratio=0.15), run_time=2.6)
        contagem = tx("3 x 3 = 9 integrações", [0, 2.85, 0], RED, 36)
        self.play(FadeIn(contagem), run_time=0.8)
        self.wait(2.0)
        n = nota(self, n, "um protocolo padrão absorve o emaranhado", YELLOW)
        rot_mcp = tx("MCP", [0, 0, 0], GREEN, 40)
        barra = VGroup(RoundedRectangle(corner_radius=0.15, width=max(1.9, rot_mcp.width + 0.7),
                                        height=4.3, color=GREEN,
                                        fill_color=GREEN, fill_opacity=0.18, stroke_width=4),
                       rot_mcp).move_to([0, 0.35, 0])
        anot_mcp = tx("protocolo padrão", [0, -2.55, 0], GREY_B, 25)
        fios_novos = VGroup()
        for i in range(3):
            fios_novos.add(linha([-5.0 + w_grupo/2, 1.9 - 1.55*i, 0], [-1.0, 1.9 - 1.55*i, 0], BLUE, 4))
            fios_novos.add(linha([1.0, 1.9 - 1.55*i, 0], [5.0 - w_grupo/2, 1.9 - 1.55*i, 0], ORANGE, 4))
        self.play(FadeOut(fios), FadeIn(barra, scale=0.85), FadeIn(anot_mcp), run_time=1.4)
        self.play(LaggedStart(*[Create(f) for f in fios_novos], lag_ratio=0.15), run_time=1.8)
        nova_contagem = tx("3 + 3 = 6 ligações", [0, 2.85, 0], GREEN, 36)
        self.play(FadeOut(contagem), FadeIn(nova_contagem), run_time=1.0)
        contagem = nova_contagem
        self.wait(1.6)
        n = nota(self, n, "M x N vira M + N: cada lado fala uma língua só", GREEN)
        self.wait(3.0)
