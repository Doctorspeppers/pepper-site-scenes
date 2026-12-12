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



class NtmProcessadorEMemoria(Scene):
    def construct(self):
        abertura(self, "NTM: processador + memória", Text("Neural Turing Machine, 2014", font_size=32, color=GREY_B))
        ctrl = caixa("controlador\nLSTM", BLUE, w=2.9, h=1.5, size=31).move_to(LEFT*4.3+UP*1.35)
        actrl = Text("decide onde ler\ne o que escrever", font_size=25, color=GREY_B).move_to(LEFT*4.3+DOWN*0.05)
        self.play(FadeIn(ctrl), FadeIn(actrl), run_time=1.4); self.wait(0.8)
        mem = grade(8, 5, cel=0.52, cor=GREEN, centro=RIGHT*2.6+UP*1.15, preenchidos=(9,10,17,26,35))
        mlab = Text("matriz de memória", font_size=30, color=GREEN).move_to(RIGHT*2.6+UP*2.95)
        self.play(FadeIn(mlab), FadeIn(mem), run_time=1.8); self.wait(1.0)
        leitura = seta(mem.get_left()+UP*0.55, ctrl.get_right()+UP*0.35, YELLOW)
        escrita = seta(ctrl.get_right()+DOWN*0.35, mem.get_left()+DOWN*0.55, RED)
        llab = Text("leitura suave", font_size=29, color=YELLOW).move_to(LEFT*0.75+UP*2.35)
        elab = Text("escrita suave", font_size=29, color=RED).move_to(LEFT*0.75+UP*0.15)
        self.play(Create(leitura), FadeIn(llab), run_time=1.4); self.wait(0.8)
        anot = Text("suave = pesos em todas as linhas,\nnão um endereço único", font_size=25, color=GREY_B).move_to(RIGHT*0.9+DOWN*0.72)
        self.play(Create(escrita), FadeIn(elab), FadeIn(anot), run_time=1.4); self.wait(1.2)
        seq = VGroup(*[caixa(t, TEAL, w=1.0, h=0.68, size=30).move_to(LEFT*4.6+RIGHT*(i*1.25)+DOWN*1.55) for i,t in enumerate(["A","B","C","A","B","C"])])
        slab = Text("copiar a sequência:", font_size=30, color=TEAL).move_to(LEFT*4.6+DOWN*0.85)
        self.play(FadeIn(slab), LaggedStart(*[FadeIn(s) for s in seq[:3]], lag_ratio=0.2), run_time=1.8); self.wait(0.9)
        self.play(LaggedStart(*[FadeIn(s, scale=1.2) for s in seq[3:]], lag_ratio=0.25), run_time=1.8); self.wait(1.2)
        eq = MathTex(r"r_t=\sum_i w_t(i)\,M_t(i)", color=YELLOW).scale(1.15).to_edge(DOWN, buff=0.4)
        anot2 = Text("rₜ: leitura = mistura ponderada das linhas Mₜ(i)", font_size=25, color=GREY_B).move_to(DOWN*2.5)
        self.play(FadeIn(anot2), Write(eq), run_time=1.8); self.wait(2.2)
        n = nota("atenção sobre memória externa: o avô do RAG e dos agentes", GREEN)
        self.play(Succession(FadeOut(eq), FadeIn(n)), run_time=1.2); self.wait(2.4)
