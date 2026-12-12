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


class TreeOfThoughts(Scene):
    def construct(self):
        abertura(self, 'Tree of Thoughts', Text('raciocínio como busca com retrocesso', font_size=32, color=GREY_B))
        leg = legenda("cada nó é um estado parcial do raciocínio")
        raiz=ponto([0,2.45,0],BLUE,0.14); rot_raiz=rotulo("problema",cor=BLUE,pos=[0,2.95,0])
        self.play(FadeIn(raiz),FadeIn(rot_raiz),FadeIn(leg),run_time=1.2); self.wait(1.8)
        nivel1=[(-3.6,1.15),(0,1.15),(3.6,1.15)]
        nos1=VGroup(*[ponto([x,y,0],TEAL,0.12) for x,y in nivel1])
        lig1=VGroup(*[Line([0,2.45,0],[x,y,0],color=GREY_B,stroke_width=3) for x,y in nivel1])
        notas=VGroup(rotulo("6",cor=GREY_B,pos=[-3.6,0.62,0]),rotulo("9",cor=GREEN,pos=[0,0.62,0]),
                     rotulo("4",cor=RED,pos=[3.6,0.62,0]))
        nota_nota=rotulo("nota = promessa\ndo ramo",pos=[5.2,1.15,0],fs=23)
        self.play(Create(lig1),FadeIn(nos1),FadeIn(notas),FadeIn(nota_nota),FadeOut(leg),run_time=1.6); leg=legenda("ramos são gerados e pontuados",TEAL); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        nivel2=[(-1.5,-0.35),(1.5,-0.35)]
        nos2=VGroup(*[ponto([x,y,0],TEAL,0.12) for x,y in nivel2])
        lig2=VGroup(*[Line([0,1.15,0],[x,y,0],color=GREY_B,stroke_width=3) for x,y in nivel2])
        beco=rotulo("beco sem saída ✗",cor=RED,pos=[-1.5,-0.95,0])
        self.play(Create(lig2),FadeIn(nos2),FadeIn(beco),run_time=1.5); self.wait(2.2)  # sem Indicate em objeto recem-FadeIn (some)
        volta=CurvedArrow([-1.35,-0.25,0],[-0.15,1.0,0],angle=0.5,color=YELLOW,stroke_width=5)
        nota_volta=rotulo("volta e tenta\noutro caminho",pos=[-4.75,-0.35,0],fs=23)
        self.play(Create(volta),FadeIn(nota_volta),FadeOut(leg),run_time=1.5); leg=legenda("a busca retrocede e tenta o outro ramo",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        solucao=caixa("solução",w=2.2,h=0.95,cor=GREEN,pos=[1.5,-1.75,0])
        self.play(Create(seta([1.5,-0.5,0],[1.5,-1.3,0],GREEN)),FadeIn(solucao),
                  FadeOut(leg),run_time=1.5); leg=legenda("explorar, avaliar, voltar atrás: busca, não reflexo",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)
