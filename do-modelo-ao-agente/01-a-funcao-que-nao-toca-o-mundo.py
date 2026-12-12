from manim import *
import numpy as np

# Guardrail (ver scenes/GUIA-DE-CENAS.md): 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60

def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    if t.width > 12.5:
        t.scale(12.5 / t.width)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)

def caixa(txt, w=2.8, h=1.05, cor=BLUE, pos=ORIGIN, fs=30):
    _linhas = [Text(_l, font_size=fs, color=WHITE) for _l in txt.split("\n")]
    t = VGroup(*_linhas).arrange(DOWN, buff=0.12) if len(_linhas) > 1 else _linhas[0]
    # Margem interna mínima (feedback do Pepper, 2026-12-11): 0.35 por lado;
    # a caixa cresce com o texto em vez de encolher a fonte.
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.12, width=largura, height=altura,
                         color=cor, fill_color=cor, fill_opacity=0.16,
                         stroke_width=3)
    t.move_to(r.get_center())
    g = VGroup(r, t)
    g.move_to(pos)
    return g

def rotulo(txt, cor=GREY_B, pos=ORIGIN, fs=32):
    t = Text(txt, font_size=fs, color=cor)
    if t.width > 12.6:
        t.scale(12.6 / t.width)
    t.move_to(pos)
    return t

def legenda(txt, cor=YELLOW):
    t = Text(txt, font_size=32, color=cor)
    if t.width > 12.6:
        t.scale(12.6 / t.width)
    t.to_edge(DOWN, buff=0.35)
    return t

def seta(p1, p2, cor=YELLOW):
    return Arrow(np.array(p1, dtype=float), np.array(p2, dtype=float), buff=0.05,
                 color=cor, stroke_width=5, max_tip_length_to_length_ratio=0.16)

def ponto(pos, cor=BLUE, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)

def barra(x, h, cor=BLUE, base=-1.6, w=0.55):
    r = Rectangle(width=w, height=h, color=cor, fill_color=cor, fill_opacity=0.75, stroke_width=2)
    r.move_to([x, base + h / 2, 0])
    return r


class AFuncaoQueNaoTocaOMundo(Scene):
    def construct(self):
        abertura(self, 'A função que não toca o mundo', Text('LLM: contexto entra, distribuição sai', font_size=32, color=GREY_B))
        leg = legenda("o modelo só transforma texto em texto provável")
        # Texto quebrado em 3 linhas: com margem, a caixa não invade as barras.
        mundo = caixa("mundo\n(arquivos, APIs,\npessoas)", w=3.4, h=1.5, cor=GREY, pos=[4.5,0.55,0])
        modelo = caixa("LLM", w=2.5, h=1.5, cor=BLUE, pos=[-1.6,0.55,0], fs=36)
        formula = MathTex(r"P(x_{n+1}\mid x_1\ldots x_n)", color=BLUE).move_to([-1.6,2.15,0])
        self.play(FadeIn(modelo), FadeIn(formula), FadeIn(leg), run_time=1.4); self.wait(2.2)
        toks = VGroup(*[caixa(t, w=1.15, h=0.62, cor=TEAL, pos=[-5.5,1.7-i*1.05,0], fs=30)
                        for i,t in enumerate(["x1","x2","xn"])])
        setas_in = VGroup(*[seta([-4.85,1.7-i*1.05,0],[-2.95,0.75,0], TEAL) for i in range(3)])
        anot = Text("contexto: tudo que\njá foi dito", font_size=25, color=GREY_B).move_to([-5.5,-1.3,0])
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT*0.3) for t in toks], lag_ratio=0.25),
                  Create(setas_in), FadeIn(anot), run_time=1.8); self.wait(2.0)
        alturas=[0.55,1.35,0.85,0.35]
        barras=VGroup(*[barra(-0.1+i*0.75,h,BLUE if i==1 else GREY_B,base=-0.25) for i,h in enumerate(alturas)])
        nomes=VGroup(*[rotulo(t,pos=[-0.1+i*0.75,-0.62,0],fs=30) for i,t in enumerate(["a","o","de","zz"])])
        seta_out=seta([-0.25,0.55,0],[0.75,0.55,0],YELLOW)
        anot2 = Text("altura = chance\ndo próximo token", font_size=25, color=GREY_B).move_to([1.95,2.5,0])
        self.play(Create(seta_out), LaggedStart(*[GrowFromEdge(b,DOWN) for b in barras],lag_ratio=0.2),
                  FadeIn(nomes), FadeIn(anot2), run_time=1.8); self.wait(2.0)
        self.play(FadeIn(mundo), Succession(FadeOut(leg), FadeIn(leg := legenda("nenhuma seta chega ao mundo: nada muda lá fora", RED))), run_time=1.4)
        self.wait(2.4)
        xis = VGroup(Line([4.25,-0.6,0],[4.75,-1.1,0],color=RED,stroke_width=6),
                     Line([4.25,-1.1,0],[4.75,-0.6,0],color=RED,stroke_width=6))
        sem = rotulo("sem ação nem observação", cor=RED, pos=[4.5,-1.6,0], fs=28)
        self.play(Create(xis), FadeIn(sem), run_time=1.2); self.wait(2.4)
        self.play(Indicate(modelo, color=YELLOW), Succession(FadeOut(leg), FadeIn(leg := legenda("prever o próximo token não é agir no ambiente", GREEN))), run_time=1.6)
        self.wait(2.8)
