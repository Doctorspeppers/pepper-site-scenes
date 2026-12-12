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



class EsculpirUmaSpline(Scene):
    def construct(self):
        abertura(self, "Esculpir uma spline", Text("B-splines: cada coeficiente manda num pedaço", font_size=32, color=GREY_B))
        centro = UP*0.55
        ax = eixos(centro=centro, w=10.5, h=4.2, xr=(-3,3), yr=(-2,2))
        def bump(x, c): return max(0.0, 1-abs(x-c)/1.1)**2
        centros = [-2.2,-1.1,0.0,1.1,2.2]; cores=[BLUE,TEAL,GREEN,YELLOW,RED]
        morros = VGroup(*[curva(lambda x, c=c: bump(x,c)*1.15-1.1, -3, 3, centro=centro, sx=1.68, sy=0.95, cor=cores[i]) for i,c in enumerate(centros)])
        labs = VGroup(*[MathTex(r"B_%d"%i, color=cores[i]).move_to(centro+np.array([c*1.68+(0.42 if i==2 else 0),-1.55,0])) for i,c in enumerate(centros)])
        anot_b = Text("Bₘ: morro fixo · cₘ: altura aprendida", font_size=25, color=GREY_B).move_to(UP*3.15)
        self.play(Create(ax), LaggedStart(*[Create(m) for m in morros], lag_ratio=0.15), FadeIn(labs), FadeIn(anot_b), run_time=2.6); self.wait(1.0)
        n = nota("morros locais sobre o eixo x"); self.play(FadeIn(n), run_time=0.8); self.wait(1.4)
        coef = [0.3, 1.1, -0.5, 0.9, 0.2]
        def soma_curva(cs, cor=WHITE):
            return curva(lambda x: sum(cs[i]*bump(x,centros[i]) for i in range(5))-0.15, -3, 3, centro=centro, sx=1.68, sy=0.95, cor=cor)
        cur = soma_curva(coef)
        self.play(Create(cur), run_time=1.8); self.wait(1.0)
        eq = MathTex(r"\phi(x)=\sum_m c_m B_m(x)", color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(n), FadeIn(eq), run_time=1.2); n = eq; self.wait(1.6)
        coef2 = coef.copy(); coef2[2] = 1.3
        ponto = Dot(centro+np.array([0, (1.3-0.15)*0.95, 0]), color=GREEN, radius=0.1)
        clab = MathTex(r"c_2\uparrow", color=GREEN).next_to(ponto, RIGHT, buff=0.25)
        self.play(Transform(cur, soma_curva(coef2)), FadeIn(ponto), FadeIn(clab), run_time=2.2); self.wait(1.4)
        n2 = nota("mexeu em c₂: só a vizinhança dele mudou", GREEN)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); n = n2; self.wait(1.8)
        coef3 = coef2.copy(); coef3[4] = -0.9
        self.play(Transform(cur, soma_curva(coef3)), FadeOut(ponto), FadeOut(clab), run_time=2.0); self.wait(2.2)
