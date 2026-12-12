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


class ToolformerAprenderAUsar(Scene):
    def construct(self):
        abertura(self, 'Toolformer: aprender a usar', Text('só ficam as chamadas que ajudam', font_size=32, color=GREY_B))
        leg = legenda("candidatas a chamada são testadas no texto")
        texto=caixa("\u201ca capital da França é ___\u201d",w=5.2,h=1.0,cor=BLUE,pos=[-2.6,1.85,0])
        self.play(FadeIn(texto),FadeIn(leg),run_time=1.3); self.wait(2.0)
        cand=[("buscar(\u201ccapital França\u201d)",GREEN,"ajuda ✓"),("calcular(2+2)",RED,"não ajuda ✗"),
              ("traduzir(\u201cFrança\u201d)",GREY,"tanto faz"),]
        caixas=[]; vereditos=[]
        for i,(txt,cor,veredito) in enumerate(cand):
            c=caixa(txt,w=4.8,h=0.8,cor=cor,pos=[-2.6,0.6-i*1.1,0]); caixas.append(c)
            v=rotulo(veredito,cor=cor,pos=[1.05,0.55-i*1.05,0]); vereditos.append(v)
            self.play(FadeIn(c,shift=RIGHT*0.3),FadeIn(v),run_time=1.1); self.wait(1.5)
        axes=Axes(x_range=[0,4,1],y_range=[0,3,1],x_length=3.6,y_length=2.6,
                  axis_config={"color":GREY_B}).move_to([4.35,1.15,0])
        curva=axes.plot(lambda x: 2.6*np.exp(-0.9*x)+0.35,color=GREEN,stroke_width=5)
        rot_eixo=rotulo("perda (erro de previsão)",cor=GREY_B,pos=[4.35,2.85,0],fs=28)
        aeixo = Text("passos com a chamada →", font_size=25, color=GREY_B).move_to([4.35,-0.55,0])
        self.play(Create(axes),FadeIn(rot_eixo),FadeIn(aeixo),Create(curva),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("fica a chamada que reduz o erro de previsão",GREEN))),run_time=1.8); self.wait(2.4)
        self.play(FadeOut(caixas[1]),FadeOut(caixas[2]),FadeOut(vereditos[1]),FadeOut(vereditos[2]),Indicate(caixas[0],color=GREEN),run_time=1.4)
        self.play(Succession(FadeOut(leg), FadeIn(leg := legenda("o modelo aprende a usar ferramentas sozinho",TEAL))),run_time=1.2); self.wait(2.6)
