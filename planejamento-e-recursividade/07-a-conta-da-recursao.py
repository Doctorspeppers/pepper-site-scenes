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


class AContaDaRecursao(Scene):
    def construct(self):
        abertura(self, 'A conta da recursão', Text('custo exponencial e limites práticos', font_size=32, color=GREY_B))
        leg = legenda("cada agente delega para três outros")
        niveis=[(2.35,[0]),(1.15,[-3.6,0,3.6]),(-0.15,[-5.2,-3.6,-2.0,-1.6,0,1.6,2.0,3.6,5.2])]
        cores=[BLUE,TEAL,YELLOW]
        grupos=[]
        for (y,xs),cor in zip(niveis,cores):
            g=VGroup(*[ponto([x,y,0],cor,0.11) for x in xs]); grupos.append(g)
        contador=rotulo("agentes: 1",cor=GREY_B,pos=[0,-1.35,0],fs=34)
        nota_coord=rotulo("1 coordenador",pos=[-2.7,2.35,0],fs=25)
        self.play(FadeIn(grupos[0]),FadeIn(contador),FadeIn(nota_coord),FadeIn(leg),run_time=1.3); self.wait(1.8)
        lig1=VGroup(*[Line([0,2.35,0],[x,1.15,0],color=GREY_B,stroke_width=2) for x in niveis[1][1]])
        nota_delega=rotulo("cada um delega\np/ mais três",pos=[5.1,1.9,0],fs=25)
        contador2=rotulo("agentes: 4",cor=GREY_B,pos=[0,-1.35,0],fs=34)
        self.play(Create(lig1),FadeIn(grupos[1]),FadeIn(nota_delega),FadeOut(contador),FadeIn(contador2),run_time=1.4); contador=contador2; self.wait(1.8)
        lig2=VGroup()
        for x_pai in niveis[1][1]:
            for dx in [-1.6,0,1.6]:
                lig2.add(Line([x_pai,1.15,0],[x_pai+dx,-0.15,0],color=GREY,stroke_width=2))
        contador3=rotulo("agentes: 13 … próximo nível: 40",cor=RED,pos=[0,-1.35,0],fs=34)
        leg2=legenda("a profundidade multiplica o custo exponencialmente",RED)
        self.play(Create(lig2),FadeIn(grupos[2]),FadeOut(contador),FadeIn(contador3),
                  FadeOut(leg),FadeIn(leg2),run_time=1.7); contador=contador3; leg=leg2; self.wait(2.6)
        tetos=caixa("tetos: profundidade ≤ 2\norçamento por tarefa",w=4.9,h=1.15,cor=GREEN,pos=[0,-2.35,0])
        self.play(FadeIn(tetos,shift=UP*0.3),FadeOut(grupos[2]),FadeOut(lig2),run_time=1.5); self.wait(2.4)
        leg3=legenda("recursão útil é recursão com limite",GREEN)
        self.play(FadeOut(leg),FadeIn(leg3),run_time=1.2); self.wait(2.8)
