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



class TresRespostasAIncerteza(Scene):
    def construct(self):
        abertura(self, "Três respostas à incerteza", Text("tokens, difusão ou representação abstrata", font_size=32, color=GREY_B))
        tits = [("autorregressivo", BLUE), ("difusão", TEAL), ("JEPA", GREEN)]
        painels = []
        for i,(nome,cor) in enumerate(tits):
            c = LEFT*4.2+RIGHT*(i*4.2)+UP*1.05
            moldura = RoundedRectangle(corner_radius=0.15, width=3.5, height=3.6, color=cor, stroke_width=3).move_to(c)
            tit = Text(nome, font_size=31, color=cor).move_to(c+UP*2.2)
            painels.append(VGroup(moldura, tit))
        self.play(LaggedStart(*[FadeIn(p) for p in painels], lag_ratio=0.2), run_time=2.0); self.wait(0.8)
        w_tok = max(Text(t, font_size=28).width for t in ("x₁","x₂","x₃","x₄")) + 0.7
        tokens = VGroup(*[caixa(t, BLUE, w=w_tok, h=0.62, size=28).move_to(LEFT*5.15+RIGHT*(i%2)*1.9+UP*(1.55-(i//2)*1.05)) for i,t in enumerate(["x₁","x₂","x₃","x₄"])])
        anot_ar = Text("prevê o próximo\ntoken, um a um", font_size=25, color=GREY_B).move_to(LEFT*4.2+DOWN*1.35)
        self.play(LaggedStart(*[FadeIn(t, scale=0.7) for t in tokens], lag_ratio=0.2), FadeIn(anot_ar), run_time=1.8); self.wait(1.0)
        ruido = nuvem(ORIGIN+UP*1.15, n=34, esp=0.62, cor=TEAL, seed=8)
        limpo = curva(lambda x: 0.7*np.sin(1.8*x), -1.2, 1.2, centro=UP*0.95, sx=1.05, sy=0.9, cor=TEAL)
        anot_dif = Text("remove ruído até\nformar a imagem", font_size=25, color=GREY_B).move_to(DOWN*1.35)
        self.play(FadeIn(ruido), FadeIn(anot_dif), run_time=1.4); self.wait(0.7)
        self.play(FadeOut(ruido), Create(limpo), run_time=1.8); self.wait(1.0)
        p1 = Dot(RIGHT*3.3+UP*0.35, color=GREEN, radius=0.12); p2 = Dot(RIGHT*5.1+UP*1.75, color=YELLOW, radius=0.12)
        seta_j = seta(p1.get_center(), p2.get_center(), GREEN)
        zlab = MathTex(r"s_x \to s_y", color=GREEN).move_to(RIGHT*4.2+DOWN*0.15)
        anot_jepa = Text("prevê a representação,\nnão o pixel", font_size=25, color=GREY_B).move_to(RIGHT*4.2+DOWN*1.35)
        self.play(FadeIn(p1), FadeIn(p2), Create(seta_j), FadeIn(zlab), FadeIn(anot_jepa), run_time=1.8); self.wait(1.2)
        eq = MathTex(r"\mathcal{L}=\|P_\phi(E_\theta(x),z)-E_{\bar\theta}(y)\|^2", color=YELLOW).scale(1.05).to_edge(DOWN, buff=0.4)
        anot_z = Text("z: o que pode variar (latente)", font_size=25, color=GREY_B).move_to(DOWN*2.55)
        self.play(Write(eq), FadeIn(anot_z), run_time=2.0); self.wait(2.2)
        n = nota("JEPA: prever no espaço abstrato, onde o ruído some", GREEN)
        self.play(FadeOut(eq), FadeIn(n), run_time=1.2); eq = n; self.wait(2.4)
