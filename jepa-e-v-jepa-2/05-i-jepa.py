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



class IJepa(Scene):
    def construct(self):
        abertura(self, "I-JEPA", Text("imaginar o bloco que falta — sem desenhar pixel", font_size=32, color=GREY_B))
        mascarados = (5,6,9,10,13,14)
        img = grade(6, 5, cel=0.62, cor=BLUE, centro=LEFT*3.9+UP*0.7, preenchidos=tuple(i for i in range(30) if i not in mascarados))
        for i in mascarados:
            img[i].set_fill(GREY_D, opacity=0.85); img[i].set_stroke(GREY_B)
        tit = Text("imagem com blocos mascarados", font_size=27, color=BLUE).move_to(LEFT*4.05+UP*2.95)
        anot_mask = Text("blocos cinza: escondidos", font_size=25, color=GREY_B).move_to(LEFT*3.9+DOWN*2.9)
        self.play(FadeIn(tit), FadeIn(img), FadeIn(anot_mask), run_time=1.8); self.wait(1.2)
        w_ep = max(Text(s, font_size=30).width for s in ("codificador", "preditor")) + 0.7
        enc = caixa("codificador", BLUE, w=w_ep, h=0.95).move_to(LEFT*3.9+DOWN*1.95)
        self.play(Create(seta(LEFT*3.9+DOWN*0.92, enc.get_top(), BLUE)), FadeIn(enc), run_time=1.4); self.wait(0.9)
        w_pos = max(Text("pos %d"%i, font_size=28).width for i in range(3)) + 0.7
        pos = VGroup(*[caixa("pos %d"%i, YELLOW, w=w_pos, h=0.7, size=28).move_to(RIGHT*0.4+UP*(1.9-i*0.95)) for i in range(3)])
        plab = Text("tokens de posição", font_size=28, color=YELLOW).move_to(RIGHT*0.75+UP*2.85)
        self.play(FadeIn(plab), LaggedStart(*[FadeIn(p) for p in pos], lag_ratio=0.2), run_time=1.8); self.wait(1.0)
        pred = caixa("preditor", GREEN, w=w_ep, h=0.95).move_to(RIGHT*3.3+UP*0.7)
        self.play(Create(seta(enc.get_right(), pred.get_bottom()+LEFT*0.6, GREEN)), Create(seta(pos[1].get_right(), pred.get_left(), YELLOW)), FadeIn(pred), FadeIn(Text("posição + contexto\nvisível", font_size=25, color=GREY_B).move_to(RIGHT*2.85+DOWN*0.55)), run_time=1.8); self.wait(1.0)
        saida = nuvem(RIGHT*5.45+UP*0.7, n=20, esp=0.38, cor=GREEN, seed=4)
        slab = Text("representações\nimaginadas", font_size=27, color=GREEN).move_to(RIGHT*5.35+DOWN*0.75)
        self.play(Create(seta(pred.get_right(), RIGHT*5.05+UP*0.7, GREEN)), FadeIn(saida), FadeIn(slab), run_time=1.8); self.wait(1.4)
        n = nota("nenhum pixel desenhado: só o significado do bloco")
        self.play(FadeIn(n), run_time=0.9); self.wait(2.2)
        n2 = nota("mascarar em blocos força entender a cena, não a textura", GREEN)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); self.wait(2.4)
