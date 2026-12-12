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


class OFracassoDoTextoLivre(Scene):
    def construct(self):
        abertura(self, 'O fracasso do texto livre', Text('parsing frágil de linguagem natural', font_size=32, color=GREY_B))
        leg = legenda("mesma intenção, três frases diferentes")
        parser=caixa("parser\n(regex)",w=2.5,h=1.2,cor=GREY,pos=[4.3,0.6,0])
        apar = Text("regex: padrão fixo\nde texto esperado", font_size=25, color=GREY_B).move_to([4.3,1.95,0])
        self.play(FadeIn(parser),FadeIn(apar),FadeIn(leg),run_time=1.2); self.wait(1.8)
        frases=["\u201cleia o arquivo dados.csv\u201d","\u201cabre aí o dados.csv, por favor\u201d",
                "\u201cquero ver o conteúdo de dados.csv!!\u201d"]
        for i,f in enumerate(frases):
            y=1.9-i*1.35
            # Frases uniformes; fonte menor para a maior caber com margem sem invadir o parser.
            cartao=caixa(f,w=6.0,h=0.95,cor=BLUE,pos=[-3.3,y,0],fs=27)
            self.play(FadeIn(cartao,shift=RIGHT*0.3),run_time=1.0); self.wait(1.2)
            self.play(Create(seta([-0.25,y,0],[2.95,0.75,0],RED)),run_time=0.9)
            erro=rotulo("✗ não casou",cor=RED,pos=[4.3,-0.55-i*0.0,0]) if i==0 else rotulo("✗ de novo",cor=RED,pos=[4.3,-1.25,0]) if i==1 else rotulo("✗ sempre frágil",cor=RED,pos=[4.3,-1.95,0])
            self.play(FadeIn(erro),Indicate(parser,color=RED),run_time=1.0); self.wait(1.5)
        self.play(Succession(FadeOut(leg), FadeIn(leg := legenda("linguagem livre varia; o parser, não",RED))),run_time=1.2); self.wait(2.4)
        contrato=caixa("contrato estruturado\n→ próxima parte",w=4.1,h=1.05,cor=GREEN,pos=[-3.3,-2.3,0])
        acon = Text("formato fixo que\na máquina confere", font_size=25, color=GREY_B).move_to([1.1,-2.3,0])
        self.play(FadeIn(contrato,shift=UP*0.3),FadeIn(acon),run_time=1.2); self.wait(2.6)
