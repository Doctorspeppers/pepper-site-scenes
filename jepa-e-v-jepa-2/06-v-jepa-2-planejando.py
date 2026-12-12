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



class VJepa2Planejando(Scene):
    def construct(self):
        abertura(self, "V-JEPA 2 planejando", Text("testar futuros no latente, executar um passo", font_size=32, color=GREY_B))
        base = Dot(LEFT*4.9+DOWN*1.5, color=GREY_B, radius=0.16)
        braco1 = Line(base.get_center(), LEFT*3.7+UP*0.7, color=BLUE, stroke_width=9)
        braco2 = Line(LEFT*3.7+UP*0.7, LEFT*2.5+UP*1.35, color=BLUE, stroke_width=7)
        garra = Dot(LEFT*2.5+UP*1.35, color=YELLOW, radius=0.13)
        tit = Text("braço robótico", font_size=31, color=BLUE).move_to(LEFT*3.7+UP*2.75)
        self.play(FadeIn(tit), Create(braco1), Create(braco2), FadeIn(base), FadeIn(garra), run_time=2.0); self.wait(1.0)
        # Um marcador só para o objetivo; o rótulo fica acima dele, fora
        # do alcance das curvas e dos pontos finais do leque.
        objetivo = Dot(RIGHT*4.8+UP*1.75, color=GREEN, radius=0.16)
        olab = Text("imagem-objetivo", font_size=30, color=GREEN)
        olab.next_to(objetivo, UP, buff=0.35)
        self.play(FadeIn(objetivo), FadeIn(olab), run_time=1.2); self.wait(0.9)
        # A melhor candidata termina NO marcador do objetivo (sem ponto
        # verde duplicado); os demais fins ficam abaixo do rótulo.
        fins = [objetivo.get_center() + np.array([dx, dy, 0.0])
                for dx, dy in [(0.0, 0.0), (-1.6, -1.2), (-0.8, -0.6),
                               (0.9, -1.6), (-2.4, -0.1)]]
        cores = [GREEN, RED, YELLOW, RED, GREY_B]
        origem = garra.get_center()
        leque = VGroup()
        for i, (fim, cor) in enumerate(zip(fins, cores)):
            # Bézier cúbica: nasce exatamente no ponto da garra e termina
            # exatamente no fim, sem overshoot de spline suave.
            c1 = origem + (fim - origem) * 0.25 + UP * 0.45
            c2 = fim - (fim - origem) * 0.25 + UP * 0.45
            caminho = CubicBezier(origem, c1, c2, fim, color=cor,
                                  stroke_width=4, stroke_opacity=0.8)
            if i == 0:
                leque.add(caminho, VGroup())  # fim = marcador do objetivo
            else:
                leque.add(caminho, Dot(fim, color=cor, radius=0.09))
        anot_leque = Text("cada curva: um futuro\ntestado no latente", font_size=25, color=GREY_B).move_to(RIGHT*1.2+DOWN*1.75)
        self.play(LaggedStart(*[Create(c) for c in leque[::2]], lag_ratio=0.15), FadeIn(leque[1::2]), FadeIn(anot_leque), run_time=2.6); self.wait(1.2)
        n = nota("cada candidata é pontuada pela distância latente ao objetivo")
        # Indicate só no marcador: escalar a curva a faria nascer
        # antes da garra e passar do objetivo.
        self.play(FadeIn(n), Indicate(objetivo, color=WHITE, scale_factor=1.2), run_time=1.8); self.wait(1.8)
        eq = MathTex(r"a^*=\arg\min_a\ \| \hat s(a)-s_{\text{obj}} \|", color=YELLOW).to_edge(DOWN, buff=0.35)
        anot_eq = Text("ŝ(a): futuro previsto da ação a", font_size=25, color=GREY_B).move_to(DOWN*2.6)
        self.play(FadeOut(n), FadeIn(eq), FadeIn(anot_eq), run_time=1.2); n = eq; self.wait(2.0)
        # Ao executar o passo, o leque antigo sai: ele nasceu na
        # posição anterior da garra e o replanejamento parte da nova.
        self.play(garra.animate.move_to(LEFT*1.7+UP*1.6), braco2.animate.put_start_and_end_on(LEFT*3.7+UP*0.7, LEFT*1.7+UP*1.6), FadeOut(leque), FadeOut(anot_leque), run_time=1.6); self.wait(0.8)
        n2 = nota("executa um passo e replaneja (MPC)", GREEN)
        self.play(FadeOut(n), FadeIn(n2), run_time=1.0); n = n2; self.wait(2.4)
