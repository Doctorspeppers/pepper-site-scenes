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



class FechamentoDaParte1(Scene):
    def construct(self):
        abertura(self, "Fechamento da Parte 1", Text("todas as peças sobre a mesa", font_size=32, color=GREY_B))
        pecas = [("neurônio", BLUE), ("CNN", TEAL), ("atenção", GREEN), ("Transformer", YELLOW),
                 ("difusão", RED), ("grafos", BLUE), ("world model", TEAL), ("JEPA", GREEN), ("memória", YELLOW)]
        objs = []
        for i,(nome,cor) in enumerate(pecas):
            pos = LEFT*4.4+RIGHT*((i%3)*4.4)+UP*(2.15-(i//3)*1.55)
            objs.append(caixa(nome, cor, w=3.3, h=1.05, size=31).move_to(pos))
        self.play(LaggedStart(*[FadeIn(o, shift=UP*0.2) for o in objs], lag_ratio=0.12), run_time=2.8); self.wait(1.4)
        n = nota("18 posts de arquiteturas — cada uma, uma aposta")
        self.play(FadeIn(n), run_time=0.9); self.wait(2.0)
        self.play(FadeOut(VGroup(*objs)), run_time=1.4); self.wait(0.5)
        laco = Circle(radius=2.05, color=GREEN, stroke_width=5).move_to(UP*0.75)
        self.play(Create(laco), run_time=2.0); self.wait(0.7)
        etapas = [("perceber", UP*3.15, BLUE, "lê o ambiente", UP*2.3),
                  ("planejar", RIGHT*3.35+UP*0.75, YELLOW, "escolhe o\npróximo passo", RIGHT*5.3+UP*0.75),
                  ("agir", DOWN*1.75, RED, "mexe no mundo\n(com ferramentas)", DOWN*2.55),
                  ("lembrar", LEFT*3.35+UP*0.75, TEAL, "guarda o que\njá aconteceu", LEFT*5.3+UP*0.75)]
        for nome, pos, cor, papel, apos in etapas:
            lab = Text(nome, font_size=34, color=cor).move_to(pos)
            anot = Text(papel, font_size=25, color=GREY_B).move_to(apos)
            self.play(FadeIn(lab, scale=1.15), FadeIn(anot), run_time=0.95); self.wait(0.45)
        centro_lab = Text("agente", font_size=38, color=WHITE).move_to(UP*0.75)
        self.play(FadeIn(centro_lab, scale=1.2), run_time=1.2); self.wait(1.4)
        n2 = nota("montadas, as peças viram um laço: a Parte 2 começa", GREEN)
        self.play(Succession(FadeOut(n), FadeIn(n2)), run_time=1.2); self.wait(2.6)
