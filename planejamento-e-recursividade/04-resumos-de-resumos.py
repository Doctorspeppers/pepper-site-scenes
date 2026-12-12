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
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura).
    # Blocos irmãos do mesmo diagrama recebem o mesmo w/h nas chamadas.
    # texto centrado linha a linha dentro da caixa (feedback Pepper)
    t = VGroup(*[Text(l, font_size=fs, color=WHITE) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    g = VGroup(r, t)
    g.move_to(pos)
    return g

def rotulo(txt, cor=GREY_B, pos=ORIGIN, fs=32):
    t = VGroup(*[Text(l, font_size=fs, color=cor) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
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
    return Arrow(np.array(p1, dtype=float), np.array(p2, dtype=float), buff=0.1,
                 color=cor, stroke_width=5, max_tip_length_to_length_ratio=0.16)

def ponto(pos, cor=BLUE, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)

def barra(x, h, cor=BLUE, base=-1.6, w=0.55):
    r = Rectangle(width=w, height=h, color=cor, fill_color=cor, fill_opacity=0.75, stroke_width=2)
    r.move_to([x, base + h / 2, 0])
    return r


class ResumosDeResumos(Scene):
    def construct(self):
        abertura(self, 'Resumos de resumos', Text('a nuance se perde a cada nível', font_size=32, color=GREY_B))
        leg = legenda("nas folhas, o trabalho é detalhado e concreto")
        folhas=VGroup(*[caixa(f"trabalho {i+1}\ndetalhes e\nexceções…",w=2.85,h=1.45,cor=TEAL,pos=[-4.8+i*3.2,-1.55,0]) for i in range(4)])
        self.play(LaggedStart(*[FadeIn(f,shift=UP*0.3) for f in folhas],lag_ratio=0.2),FadeIn(leg),run_time=1.8); self.wait(2.2)
        meio=VGroup(caixa("resumo A\n(mais curto)",w=2.9,h=1.0,cor=YELLOW,pos=[-3.2,0.45,0]),
                    caixa("resumo B\n(mais curto)",w=2.9,h=1.0,cor=YELLOW,pos=[3.2,0.45,0]))
        lig=VGroup(seta([-4.8,-0.8,0],[-3.6,-0.1,0],GREY_B),seta([-1.6,-0.8,0],[-2.8,-0.1,0],GREY_B),
                   seta([1.6,-0.8,0],[2.8,-0.1,0],GREY_B),seta([4.8,-0.8,0],[3.6,-0.1,0],GREY_B))
        nota_meio=rotulo("detalhe se perde\na cada resumo",pos=[0,-0.35,0],fs=25)
        self.play(Create(lig),FadeIn(meio),FadeIn(nota_meio),FadeOut(leg),run_time=1.6); leg=legenda("cada resumo encolhe — e vagifica",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        topo=caixa("\u201cfoi bem\u201d",w=2.9,h=1.0,cor=RED,pos=[0,2.25,0])
        lig2=VGroup(seta([-2.2,0.95,0],[-0.7,1.85,0],GREY_B),seta([2.2,0.95,0],[0.7,1.85,0],GREY_B))
        nota_topo=rotulo("conclusão sem\nas ressalvas",pos=[2.9,2.25,0],fs=25)
        self.play(Create(lig2),FadeIn(topo,shift=DOWN*0.3),FadeIn(nota_topo),run_time=1.4); self.wait(2.2)
        self.play(Indicate(topo,color=RED),FadeOut(leg),run_time=1.4); leg=legenda("no topo, sobra a conclusão sem as ressalvas",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
