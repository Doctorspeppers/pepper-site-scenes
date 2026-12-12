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


def caixa(s, cor=BLUE, w=2.4, h=1.0, size=30):
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura);
    # a caixa cresce para caber o texto, nunca encolhe o texto.
    _lines = [Text(_l, font_size=size, color=WHITE) for _l in s.split("\n")]
    t = VGroup(*_lines).arrange(DOWN, buff=0.12) if len(_lines) > 1 else _lines[0]
    r = RoundedRectangle(corner_radius=0.12, width=max(w, t.width + 0.7),
                         height=max(h, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.15, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def nota(s, cor=YELLOW):
    t = Text(s, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if t.width > 12.4:
        t.scale(12.4 / t.width)
    return t


def seta(a, b, cor=GREY_B):
    return Arrow(a, b, color=cor, buff=0.08, stroke_width=5,
                 max_tip_length_to_length_ratio=0.18)


def curva(fn, x0=-3.0, x1=3.0, centro=ORIGIN, sx=1.0, sy=1.0, cor=BLUE):
    pts = [centro + np.array([sx * x, sy * fn(x), 0.0])
           for x in np.linspace(x0, x1, 90)]
    v = VMobject(color=cor, stroke_width=5)
    v.set_points_smoothly(pts)
    return v


def eixos(centro=ORIGIN, w=6.0, h=4.0, xr=(-3, 3), yr=(-2, 2)):
    ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
              x_length=w, y_length=h, tips=False,
              axis_config={"color": GREY_B, "stroke_width": 3})
    ax.move_to(centro)
    return ax


def grade(cols, rows, cel=0.42, cor=GREY_B, centro=ORIGIN, preenchidos=()):
    sqs = VGroup()
    for j in range(rows):
        for i in range(cols):
            idx = j * cols + i
            op = 0.55 if idx in preenchidos else 0.0
            s = Square(side_length=cel, color=cor, fill_color=cor,
                       fill_opacity=op, stroke_width=2)
            s.move_to(centro + np.array([(i - (cols - 1) / 2) * cel,
                                         ((rows - 1) / 2 - j) * cel, 0.0]))
            sqs.add(s)
    return sqs


def nuvem(centro, n=26, esp=0.55, cor=BLUE, seed=1):
    rng = np.random.default_rng(seed)
    return VGroup(*[Dot(centro + np.array([x, y, 0.0]), color=cor, radius=0.055)
                    for x, y in rng.normal(0, esp, (n, 2))])


def barra(x, altura, cor, base=-1.8, larg=0.7):
    r = Rectangle(width=larg, height=max(altura, 0.05), color=cor,
                  fill_color=cor, fill_opacity=0.55, stroke_width=3)
    r.move_to(np.array([x, base + max(altura, 0.05) / 2, 0.0]))
    return r



class OMundoRealECaro(Scene):
    def construct(self):
        abertura(self, "O mundo real é caro", Text("aprender caindo, de verdade, sai caro", font_size=32, color=GREY_B))
        chao = Line(LEFT*6.2+DOWN*1.6, LEFT*1.2+DOWN*1.6, color=GREY_B, stroke_width=4)
        tit1 = Text("mundo real", font_size=32, color=RED).move_to(LEFT*3.7+UP*2.9)
        def robo(centro, ang, cor=BLUE, op=1.0):
            corpo = Line(centro, centro+np.array([np.sin(ang)*1.3, np.cos(ang)*1.3, 0]), color=cor, stroke_width=7, stroke_opacity=op)
            cabeca = Dot(centro+np.array([np.sin(ang)*1.45, np.cos(ang)*1.45, 0]), color=cor, radius=0.16, fill_opacity=op)
            perna = Line(centro, centro+DOWN*0.7+LEFT*0.35, color=cor, stroke_width=5, stroke_opacity=op)
            perna2 = Line(centro, centro+DOWN*0.7+RIGHT*0.35, color=cor, stroke_width=5, stroke_opacity=op)
            return VGroup(corpo, cabeca, perna, perna2)
        r = robo(LEFT*3.7+DOWN*0.9, 0.15)
        anot_real = Text("tentativa real: lenta e arriscada", font_size=25, color=GREY_B).move_to(LEFT*3.7+DOWN*2.3)
        self.play(FadeIn(tit1), Create(chao), FadeIn(r), FadeIn(anot_real), run_time=1.6); self.wait(0.8)
        contador = Text("quedas: 1", font_size=34, color=RED).move_to(LEFT*3.7+UP*1.9)
        for i, ang in enumerate([0.9, -0.2, 1.25], start=1):
            novo = robo(LEFT*3.7+DOWN*0.9, ang, RED if ang>1 else BLUE)
            anims = [Transform(r, novo)]
            if i == 1: anims.append(FadeIn(contador))
            else:
                novo_cont = Text("quedas: %d"%(i*137), font_size=34, color=RED).move_to(LEFT*3.7+UP*1.9)
                anims += [FadeOut(contador), FadeIn(novo_cont)]
            self.play(*anims, run_time=1.5)
            if i > 1: contador = novo_cont
            self.wait(0.7)
        n = nota("cada tentativa custa tempo, peça quebrada, risco", RED)
        self.play(FadeIn(n), run_time=0.9); self.wait(1.8)
        bolha = Circle(radius=2.15, color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.06).move_to(RIGHT*3.7+UP*0.55)
        tit2 = Text("no sonho", font_size=32, color=GREEN).move_to(RIGHT*3.7+UP*3.05)
        sonhos = VGroup(*[robo(RIGHT*3.7+np.array([dx,dy,0]), ang, GREEN, 0.35) for dx,dy,ang in [(-1.1,0.5,0.8),(0.0,0.9,-0.5),(1.1,0.4,1.2),(-0.6,-0.7,-1.1),(0.7,-0.8,0.3)]])
        sonhos.scale(0.7, about_point=RIGHT*3.7+UP*0.55)
        anot_sonho = Text("milhares de quedas\nsem quebrar nada", font_size=25, color=GREY_B).move_to(RIGHT*3.7+DOWN*2.3)
        self.play(FadeIn(tit2), Create(bolha), LaggedStart(*[FadeIn(s) for s in sonhos], lag_ratio=0.15), FadeIn(anot_sonho), run_time=2.2); self.wait(1.2)
        eq = MathTex(r"10^7\ \text{passos imaginados} \gg \text{passos reais}", color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(n), FadeIn(eq), run_time=1.2); n = eq; self.wait(2.2)
        n2 = nota("world model: errar no sonho, acertar no mundo", GREEN)
        self.play(FadeOut(n), FadeIn(n2), Indicate(bolha, color=YELLOW), run_time=1.8); n = n2; self.wait(2.2)
