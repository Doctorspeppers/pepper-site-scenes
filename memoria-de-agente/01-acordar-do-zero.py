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


class AcordarDoZero(Scene):
    def construct(self):
        abertura(self, 'Acordar do zero', Text('o custo de não ter memória', font_size=32, color=GREY_B))
        leg = legenda("ontem, a conversa foi longa e produtiva")
        usuario=caixa("usuário",w=2.3,h=1.0,cor=TEAL,pos=[-4.4,0.9,0])
        agente=caixa("agente",w=2.3,h=1.0,cor=BLUE,pos=[-0.6,0.9,0])
        nota_u=rotulo("conta o contexto",pos=[-4.4,1.85,0],fs=25)
        nota_a=rotulo("sem memória entre\nsessões",pos=[-0.6,1.95,0],fs=25)
        balao1=caixa("\u201cmeu projeto usa Laravel,\nprefiro respostas curtas…\u201d",w=5.5,h=1.15,cor=TEAL,pos=[-2.5,-1.05,0])
        self.play(FadeIn(usuario),FadeIn(agente),FadeIn(nota_u),FadeIn(nota_a),Create(seta([-3.2,0.9,0],[-1.85,0.9,0],TEAL)),FadeIn(leg),run_time=1.5); self.wait(1.8)
        self.play(FadeIn(balao1,shift=UP*0.3),run_time=1.2); self.wait(2.2)
        noite=rotulo("— nova sessão, dia seguinte —",cor=GREY_B,pos=[3.7,2.55,0],fs=26)
        agente2=caixa("agente\n(memória vazia)",w=3.4,h=1.15,cor=GREY,pos=[3.9,0.9,0])
        nota_a2=rotulo("começa do zero",pos=[3.9,1.95,0],fs=25)
        self.play(FadeIn(noite),FadeIn(agente2),FadeIn(nota_a2),FadeOut(leg),run_time=1.4); leg=legenda("hoje, ele acorda sem lembrar de nada",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.0)
        pergunta=caixa("\u201cqual stack você usa?\nPrefere respostas como?\u201d",w=5.0,h=1.15,cor=RED,pos=[3.9,-1.05,0])
        self.play(FadeIn(pergunta,shift=DOWN*0.3),run_time=1.2); self.wait(2.2)
        ciclo=CurvedArrow([2.2,-1.9,0],[-2.5,-1.9,0],angle=0.3,color=RED,stroke_width=5)
        self.play(Create(ciclo),FadeOut(leg),run_time=1.5); leg=legenda("e o usuário reexplica tudo, de novo",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
