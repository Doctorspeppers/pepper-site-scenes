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



class AArquiteturaJepa(Scene):
    def construct(self):
        abertura(self, "A arquitetura JEPA", Text("dois codificadores, um preditor, um fantasma", font_size=32, color=GREY_B))
        w_diag = max(Text(s, font_size=30).width for s in ("contexto x", "alvo y", "E (θ)", "E (θ̄) EMA", "preditor P")) + 0.7
        ctx = caixa("contexto x", BLUE, w=w_diag, h=1.0).move_to(LEFT*4.6+UP*1.8)
        alvo = caixa("alvo y", TEAL, w=w_diag, h=1.0).move_to(LEFT*4.6+DOWN*0.9)
        enc1 = caixa("E (θ)", BLUE, w=w_diag, h=1.0).move_to(LEFT*1.2+UP*1.8)
        enc2 = caixa("E (θ̄) EMA", TEAL, w=w_diag, h=1.0).move_to(LEFT*1.2+DOWN*0.9)
        anot_ctx = Text("parte visível da entrada", font_size=25, color=GREY_B).move_to(LEFT*4.6+UP*2.75)
        anot_alvo = Text("parte escondida (o alvo)", font_size=25, color=GREY_B).move_to(LEFT*4.6+DOWN*1.8)
        self.play(FadeIn(ctx), FadeIn(alvo), FadeIn(anot_ctx), FadeIn(anot_alvo), run_time=1.4); self.wait(0.8)
        self.play(Create(seta(ctx.get_right(), enc1.get_left(), BLUE)), FadeIn(enc1), run_time=1.4); self.wait(0.7)
        self.play(Create(seta(alvo.get_right(), enc2.get_left(), TEAL)), FadeIn(enc2), run_time=1.4); self.wait(1.0)
        sx = Dot(RIGHT*1.35+UP*1.8, color=BLUE, radius=0.12); sy = Dot(RIGHT*1.35+DOWN*0.9, color=TEAL, radius=0.12)
        lx = MathTex(r"s_x", color=BLUE).next_to(sx, UP, buff=0.2); ly = MathTex(r"s_y", color=TEAL).next_to(sy, DOWN, buff=0.2)
        self.play(Create(seta(enc1.get_right(), sx.get_center(), BLUE)), Create(seta(enc2.get_right(), sy.get_center(), TEAL)), FadeIn(sx), FadeIn(sy), FadeIn(lx), FadeIn(ly), FadeIn(Text("s: representação (vetor)", font_size=25, color=GREY_B).move_to(RIGHT*1.35+UP*2.8)), run_time=1.8); self.wait(1.0)
        pred = caixa("preditor P", GREEN, w=w_diag, h=1.0).move_to(RIGHT*3.9+UP*0.45)
        anot_pred = Text("chuta o alvo", font_size=25, color=GREY_B).move_to(RIGHT*3.55+DOWN*0.4)
        self.play(Create(seta(sx.get_center(), pred.get_top()+LEFT*0.5, GREEN)), FadeIn(pred), FadeIn(anot_pred), run_time=1.5); self.wait(0.8)
        sy_hat = Dot(RIGHT*5.9+DOWN*0.9, color=YELLOW, radius=0.12)
        lh = MathTex(r"\hat s_y", color=YELLOW).next_to(sy_hat, DOWN, buff=0.2)
        self.play(Create(seta(pred.get_right(), sy_hat.get_center(), YELLOW)), FadeIn(sy_hat), FadeIn(lh), run_time=1.5); self.wait(0.9)
        dist = DashedLine(sy.get_center(), sy_hat.get_center(), color=RED, stroke_width=4)
        dlab = Text("distância = perda", font_size=30, color=RED).move_to(RIGHT*3.6+DOWN*1.75)
        self.play(Create(dist), FadeIn(dlab), run_time=1.4); self.wait(1.2)
        n = nota("o alvo usa EMA: um fantasma atrasado dos pesos, sem gradiente")
        self.play(FadeIn(n), Indicate(enc2, color=YELLOW), run_time=1.8); self.wait(2.4)
