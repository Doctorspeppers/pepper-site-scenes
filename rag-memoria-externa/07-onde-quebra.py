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


class OndeQuebra(Scene):
    def construct(self):
        abertura(self, 'Onde quebra', Text('falhas por etapa do pipeline', font_size=32, color=GREY_B))
        leg = legenda("cada etapa do RAG falha do seu jeito")
        etapas=[("chunking",BLUE,-5.2),("embedding",TEAL,-2.6),("busca",GREEN,0.0),
                ("rerank",YELLOW,2.6),("geração",ORANGE,5.2)]  # respiro 0.3 entre blocos
        papeis=["fatia\ndocumentos","vira\nvetor","acha\nvizinhos","reordena\ncandidatos","escreve\nresposta"]
        caixas=[]; notas=[]
        for (txt,cor,x),papel in zip(etapas,papeis):
            c=caixa(txt,w=2.3,h=1.05,cor=cor,pos=[x,1.35,0],fs=24); caixas.append(c)
            notas.append(rotulo(papel,pos=[x,2.55,0],fs=25))
        setas=VGroup(*[rotulo("›",cor=GREY_B,pos=[etapas[i][2]+1.3,1.35,0],fs=34) for i in range(4)])
        self.play(LaggedStart(*[FadeIn(c) for c in caixas],lag_ratio=0.2),FadeIn(VGroup(*notas)),FadeIn(setas),FadeIn(leg),run_time=1.8); self.wait(2.0)
        sintomas=["corte\nsepara ideia","tema vizinho\nconfunde","vizinho certo\nfica de fora",
                  "trecho bom\ncai no rank","ignora fonte\ne inventa"]
        for c,s in zip(caixas,sintomas):
            sint=caixa(s,w=2.3,h=1.05,cor=RED,pos=[c.get_center()[0],-0.75,0],fs=21)
            self.play(Indicate(c,color=RED),FadeIn(sint,shift=DOWN*0.25),run_time=1.15); self.wait(1.55)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("diagnosticar é achar em qual etapa quebrou",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("sem medir por etapa, todo conserto é chute",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
