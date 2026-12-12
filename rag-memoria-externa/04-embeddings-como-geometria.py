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


class EmbeddingsComoGeometria(Scene):
    def construct(self):
        abertura(self, 'Embeddings como geometria', Text('significado próximo, vetor próximo', font_size=32, color=GREY_B))
        leg = legenda("cada trecho vira um ponto no espaço")
        axes=Axes(x_range=[-5,5,1],y_range=[-3,3,1],x_length=10.5,y_length=5.2,axis_config={"color":GREY}).shift(UP*0.35)
        nota_eixo=rotulo("eixo = dimensão\ndo vetor (resumo 2D)",pos=[5.05,3.0,0],fs=22)
        self.play(Create(axes),FadeIn(nota_eixo),FadeIn(leg),run_time=1.5); self.wait(1.8)
        rng=np.random.default_rng(5)
        grupos=[((-2.8,1.2),BLUE,"contratos"),((2.6,1.3),TEAL,"código"),((0.4,-1.7),ORANGE,"receitas")]
        todos=VGroup(); rotulos=VGroup()
        for (cx,cy),cor,nome in grupos:
            pts=[Dot(axes.c2p(x,y),color=cor,radius=0.075) for x,y in rng.normal((cx,cy),0.42,(12,2))]
            todos.add(*pts)
            rotulos.add(rotulo(nome,cor=cor,pos=[axes.c2p(cx,cy+1.05)[0],axes.c2p(cx,cy+1.05)[1],0]))
        nota_ponto=rotulo("cada ponto =\num trecho",pos=[-5.15,-2.75,0],fs=25)
        self.play(LaggedStart(*[FadeIn(p,scale=0.5) for p in todos],lag_ratio=0.04),FadeIn(rotulos),FadeIn(nota_ponto),run_time=2.2); self.wait(2.0)
        q=Dot(axes.c2p(-2.35,0.75),color=YELLOW,radius=0.14)
        rot_q=rotulo("pergunta",cor=YELLOW,pos=[-3.95,-0.35,0],fs=28)  # fora do circulo e do eixo
        self.play(FadeIn(q),FadeIn(rot_q),FadeOut(leg),run_time=1.4); leg=legenda("a pergunta cai perto dos trechos do mesmo tema",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        circulo=Circle(radius=1.05,color=YELLOW,stroke_width=4).move_to(q.get_center())
        self.play(Create(circulo),FadeOut(leg),run_time=1.5); leg=legenda("vizinhos próximos = candidatos, mesmo sem palavras iguais",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
        self.play(Indicate(circulo,color=YELLOW),run_time=1.2); self.wait(2.2)
