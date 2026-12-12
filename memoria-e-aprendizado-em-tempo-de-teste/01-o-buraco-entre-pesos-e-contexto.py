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
    _linhas = [Text(_l, font_size=size, color=WHITE) for _l in s.split("\n")]
    t = VGroup(*_linhas).arrange(DOWN, buff=0.12) if len(_linhas) > 1 else _linhas[0]
    # Margem interna mínima (feedback do Pepper, 2026-12-11): 0.35 por lado;
    # a caixa cresce com o texto em vez de encolher a fonte.
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.12, width=largura, height=altura,
                         color=cor, fill_color=cor, fill_opacity=0.15,
                         stroke_width=3)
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



class OBuracoEntrePesosEContexto(Scene):
    def construct(self):
        abertura(self, "O buraco entre pesos e contexto", Text("duas memórias — e um vazio no meio", font_size=32, color=GREY_B))
        linha = Line(LEFT*6.2+DOWN*0.2, RIGHT*6.2+DOWN*0.2, color=GREY_B, stroke_width=4)
        tit = Text("escalas de tempo do aprendizado", font_size=32, color=GREY_B).move_to(UP*3.1)
        self.play(FadeIn(tit), Create(linha), run_time=1.6); self.wait(0.8)
        geo = caixa("pesos\ntreino: meses", BLUE, w=3.2, h=1.45).move_to(LEFT*4.3+UP*1.55)
        ageo = Text("gravado no treino;\nnão muda durante o uso", font_size=25, color=GREY_B).move_to(LEFT*4.3+DOWN*1.0)
        self.play(FadeIn(geo), FadeIn(ageo), Create(seta(LEFT*4.3+UP*0.75, LEFT*4.3+DOWN*0.05, BLUE)), run_time=1.6); self.wait(1.0)
        ctx = caixa("contexto\ncada token", TEAL, w=3.2, h=1.45).move_to(RIGHT*4.3+UP*1.55)
        actx = Text("só o que cabe na janela;\nsome ao fechar a conversa", font_size=25, color=GREY_B).move_to(RIGHT*4.3+DOWN*1.0)
        self.play(FadeIn(ctx), FadeIn(actx), Create(seta(RIGHT*4.3+UP*0.75, RIGHT*4.3+DOWN*0.05, TEAL)), run_time=1.6); self.wait(1.0)
        for i in range(3):
            self.play(Indicate(ctx, color=WHITE), run_time=0.7)
        self.wait(0.6)
        blab = Text("memória que aprende\ndurante o uso", font_size=30, color=RED).move_to(UP*1.35)
        # Mesma margem das caixas: largura = texto + 0.7, altura = texto + 0.36.
        buraco = DashedVMobject(RoundedRectangle(corner_radius=0.15, width=max(3.4, blab.width + 1.1), height=max(1.7, blab.height + 0.36), color=RED, stroke_width=4).move_to(UP*1.35), num_dashes=28)
        self.play(Create(buraco), FadeIn(blab), run_time=1.8); self.wait(1.4)
        n = nota("entre o geológico e o instantâneo, falta o meio-termo")
        self.play(FadeIn(n), run_time=0.9); self.wait(2.0)
        ex = Text("aprender hoje, usar amanhã, sem retreinar tudo", font_size=31, color=YELLOW).move_to(DOWN*1.95)
        self.play(FadeIn(ex, shift=UP*0.2), run_time=1.2); self.wait(1.8)
        n2 = nota("Hopfield, TTT e Titans atacam esse buraco", GREEN)
        self.play(Succession(FadeOut(n), FadeIn(n2)), run_time=1.0); self.wait(2.4)
