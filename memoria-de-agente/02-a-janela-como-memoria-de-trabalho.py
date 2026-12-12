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


class AJanelaComoMemoriaDeTrabalho(Scene):
    def construct(self):
        abertura(self, 'A janela como memória de trabalho', Text('contexto finito, custo crescente', font_size=32, color=GREY_B))
        leg = legenda("a pilha de contexto enche a cada passo")
        moldura=RoundedRectangle(corner_radius=0.12,width=3.9,height=5.4,color=BLUE,fill_color=BLUE,fill_opacity=0.06,stroke_width=3).move_to([-3.9,0.2,0])
        rot=rotulo("janela",cor=BLUE,pos=[-3.9,3.15,0])
        nota_j=rotulo("enche a cada passo",pos=[-3.9,-2.85,0],fs=22)
        self.play(Create(moldura),FadeIn(rot),FadeIn(nota_j),FadeIn(leg),run_time=1.3); self.wait(1.8)
        cartoes=VGroup()
        for i in range(6):
            c=caixa(f"passo {i+1}",w=3.0,h=0.6,cor=TEAL if i<4 else RED,pos=[-3.9,-2.15+i*0.92,0],fs=24)  # respiro >=0.25
            cartoes.add(c)
            self.play(FadeIn(c,shift=UP*0.25),run_time=0.85); self.wait(0.85)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("três saídas: truncar, sumarizar, externalizar",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.0)
        estrategias=[("truncar\ncorta a base",RED,1.55),("sumarizar\ncomprime",YELLOW,1.55),("externalizar\npara um caderno",GREEN,-0.85)]
        # posições distintas
        posicoes=[(0.55,1.75),(4.55,1.75),(0.3,-1.15)]
        for (txt,cor,_),pos in zip(estrategias,posicoes):
            c=caixa(txt,w=3.4,h=1.15,cor=cor,pos=[pos[0],pos[1],0],fs=28)
            self.play(FadeIn(c,shift=RIGHT*0.3),run_time=1.05); self.wait(1.5)
        caderno=caixa("caderno\n(memória externa)",w=3.2,h=1.15,cor=GREEN,pos=[4.9,-1.15,0],fs=28)
        nota_cad=rotulo("fica fora da janela,\nbusca quando precisa",pos=[4.9,-2.35,0],fs=25)
        self.play(FadeIn(caderno),FadeIn(nota_cad),FadeIn(rotulo("›",cor=GREEN,pos=[2.62,-1.15,0],fs=36)),run_time=1.3); self.wait(2.4)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("gerir a janela é gerir a memória de trabalho",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
