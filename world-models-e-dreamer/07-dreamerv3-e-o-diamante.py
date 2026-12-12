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



class DreamerV3EODiamante(Scene):
    def construct(self):
        abertura(self, "DreamerV3 e o diamante", Text("um algoritmo, muitos mundos", font_size=32, color=GREY_B))
        nomes = [("Atari", BLUE), ("robô", TEAL), ("Minecraft", GREEN)]
        caixas = []
        for i,(nome,cor) in enumerate(nomes):
            c = caixa(nome, cor, w=3.1, h=1.15, size=34).move_to(LEFT*4.2+RIGHT*(i*4.2)+UP*1.7)
            caixas.append(c)
        self.play(LaggedStart(*[FadeIn(c, shift=UP*0.25) for c in caixas], lag_ratio=0.2), run_time=2.0); self.wait(1.0)
        centro = caixa("DreamerV3", YELLOW, w=3.1, h=1.0, size=34).move_to(DOWN*0.35)
        setas = VGroup(*[seta(c.get_bottom(), centro.get_top(), GREY_B) for c in caixas])
        self.play(Create(setas), FadeIn(centro), run_time=1.8); self.wait(1.2)
        n = nota("mesma receita, sem ajuste fino por domínio")
        self.play(FadeIn(n), run_time=0.9); self.wait(1.8)
        passos = VGroup(*[Dot(LEFT*4.8+i*0.8*RIGHT+DOWN*1.75, color=GREEN, radius=0.08) for i in range(12)])
        diamante = RegularPolygon(n=4, color=TEAL, fill_color=TEAL, fill_opacity=0.7, stroke_width=3).scale(0.34).move_to(RIGHT*5.3+DOWN*1.75)
        dlab = Text("diamante", font_size=30, color=TEAL).next_to(diamante, UP, buff=0.25)
        anot_passos = Text("cada ponto: um subobjetivo\n(madeira, mesa, picareta...)", font_size=25, color=GREY_B).move_to(LEFT*1.5+DOWN*2.65)
        self.play(LaggedStart(*[FadeIn(p) for p in passos], lag_ratio=0.1), FadeIn(diamante, scale=1.4), FadeIn(dlab), FadeIn(anot_passos), run_time=2.6); self.wait(1.4)
        n2 = nota("sequência longa de subobjetivos, tudo no sonho", GREEN)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); n = n2; self.wait(2.0)
        pergunta = Text("precisamos mesmo prever pixels?", font_size=38, color=YELLOW).move_to(UP*0.7)
        self.play(FadeOut(VGroup(*caixas)), FadeOut(setas), FadeOut(centro), FadeOut(passos), FadeOut(diamante), FadeOut(dlab), FadeOut(anot_passos), FadeIn(pergunta), run_time=1.8); self.wait(1.4)
        vetores = nuvem(DOWN*1.15, n=30, esp=0.5, cor=BLUE, seed=5)
        anot_vet = Text("vetores: o estado em números", font_size=25, color=GREY_B).move_to(UP*0.18)
        self.play(FadeIn(vetores), FadeIn(anot_vet), run_time=1.6); self.wait(1.2)
        n3 = nota("ponte para o JEPA: prever representação, não pixel", GREEN)
        self.play(FadeOut(n), FadeIn(n3), run_time=1.0); n = n3; self.wait(2.4)
