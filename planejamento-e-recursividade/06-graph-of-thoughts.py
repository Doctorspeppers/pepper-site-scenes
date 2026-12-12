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


class GraphOfThoughts(Scene):
    def construct(self):
        abertura(self, 'Graph of Thoughts', Text('combinar ideias, não só ramificar', font_size=32, color=GREY_B))
        leg = legenda("dois rascunhos parciais, cada um com uma virtude")
        a=caixa("rascunho A\n(estrutura boa)",w=3.4,h=1.15,cor=BLUE,pos=[-3.9,1.55,0])
        b=caixa("rascunho B\n(exemplos bons)",w=3.4,h=1.15,cor=TEAL,pos=[-3.9,-1.15,0])
        self.play(FadeIn(a),FadeIn(b),FadeIn(leg),run_time=1.4); self.wait(2.2)
        fusao=caixa("fusão:\nestrutura + exemplos",w=4.0,h=1.25,cor=GREEN,pos=[0.7,0.2,0],fs=28)
        nota_no=rotulo("nó = ideia parcial",pos=[0.7,2.6,0],fs=25)
        self.play(Create(seta([-2.15,1.35,0],[-1.4,0.55,0],BLUE)),Create(seta([-2.15,-0.95,0],[-1.4,-0.15,0],TEAL)),
                  FadeIn(fusao,shift=RIGHT*0.3),FadeIn(nota_no),FadeOut(leg),run_time=1.7); leg=legenda("a fusão combina o melhor dos dois",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        frente1=caixa("frente 1:\nintrodução",w=2.9,h=1.15,cor=YELLOW,pos=[4.75,1.55,0],fs=28)
        frente2=caixa("frente 2:\nconclusão",w=2.9,h=1.15,cor=ORANGE,pos=[4.75,-1.15,0],fs=28)
        nota_refina=rotulo("também dá p/ refinar\no mesmo nó",pos=[0.7,-2.2,0],fs=25)
        self.play(Create(seta([2.75,0.55,0],[3.2,1.35,0],YELLOW)),Create(seta([2.75,-0.15,0],[3.2,-0.95,0],ORANGE)),
                  FadeIn(frente1),FadeIn(frente2),FadeIn(nota_refina),FadeOut(leg),run_time=1.7); leg=legenda("o nó melhor alimenta duas frentes ao mesmo tempo",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
        self.play(Indicate(fusao,color=GREEN),FadeOut(leg),run_time=1.4); leg=legenda("grafo, não árvore: ideias também se somam",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)
