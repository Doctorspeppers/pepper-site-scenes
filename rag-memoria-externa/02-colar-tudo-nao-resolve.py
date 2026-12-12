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


class ColarTudoNaoResolve(Scene):
    def construct(self):
        abertura(self, 'Colar tudo não resolve', Text('custo e atenção diluída', font_size=32, color=GREY_B))
        leg = legenda("e se colarmos a biblioteca inteira no contexto?")
        janela=RoundedRectangle(corner_radius=0.15,width=7.6,height=4.3,color=BLUE,fill_color=BLUE,fill_opacity=0.07,stroke_width=3).move_to([-1.2,0.35,0])
        rot_j=rotulo("janela de contexto",cor=BLUE,pos=[-1.2,2.85,0])
        nota_j=rotulo("tudo que o modelo\nvê de uma vez",pos=[-4.9,2.85,0],fs=20)  # fora da janela, sem pontos por cima
        self.play(Create(janela),FadeIn(rot_j),FadeIn(nota_j),FadeIn(leg),run_time=1.4); self.wait(2.0)
        rng=np.random.default_rng(11)
        pontos=VGroup(*[ponto([-4.7+rng.random()*7.0,-1.55+rng.random()*3.8,0],GREY_B,0.045) for _ in range(110)])
        self.play(LaggedStart(*[FadeIn(p) for p in pontos],lag_ratio=0.01),run_time=2.2); self.wait(1.8)
        agulha=ponto([-0.4,0.5,0],YELLOW,0.13)
        rot_a=rotulo("trecho relevante",cor=YELLOW,pos=[0.95,0.95,0],fs=28)
        self.play(FadeIn(agulha),FadeIn(rot_a),
                  FadeOut(leg),run_time=1.5); leg=legenda("o trecho certo vira agulha num palheiro de tokens",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        contador=caixa("tokens:\n1.000.000",w=3.5,h=1.25,cor=RED,pos=[4.95,1.35,0])
        custo=caixa("custo e latência\nexplodem",w=3.5,h=1.25,cor=RED,pos=[4.95,-0.6,0])
        nota_custo=rotulo("paga por token,\na cada pergunta",pos=[4.95,-1.95,0],fs=25)
        self.play(FadeIn(contador),FadeIn(custo),FadeIn(nota_custo),run_time=1.4); self.wait(2.4)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("recuperar pouco e certo vence colar tudo",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
