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


class Consolidacao(Scene):
    def construct(self):
        abertura(self, 'Consolidação', Text('extrair, reconciliar, escrever com proveniência', font_size=32, color=GREY_B))
        leg = legenda("ao fim da sessão, nem tudo merece virar memória")
        candidatos=VGroup(*[caixa(t,w=3.3,h=0.7,cor=GREY_B,pos=[-4.6,2.1-i*1.02,0],fs=27)  # respiro >=0.25
                            for i,t in enumerate(["fato novo","repetição","palpite","preferência"])])
        nota_cand=rotulo("trechos da conversa",pos=[-4.6,2.85,0],fs=23)
        self.play(LaggedStart(*[FadeIn(c,shift=RIGHT*0.3) for c in candidatos],lag_ratio=0.2),FadeIn(nota_cand),FadeIn(leg),run_time=1.7); self.wait(2.0)
        funil=VGroup(Line([-2.7,2.3,0],[-0.6,0.6,0],color=TEAL,stroke_width=5),
                     Line([-2.7,-1.7,0],[-0.6,-0.1,0],color=TEAL,stroke_width=5))
        rot_f=rotulo("consolidação",cor=TEAL,pos=[-1.3,2.75,0],fs=28)
        nota_funil=rotulo("descarta repetição\ne palpite",pos=[-1.55,-2.45,0],fs=25)
        self.play(Create(funil),FadeIn(rot_f),FadeIn(nota_funil),FadeOut(leg),run_time=1.4); leg=legenda("o funil extrai e filtra os candidatos",TEAL); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        antigo=caixa("fato antigo:\n\u201cmora em Curitiba\u201d",w=4.1,h=1.15,cor=GREY,pos=[2.6,1.55,0])
        novo=caixa("fato novo:\n\u201cmora em Joinville\u201d",w=4.1,h=1.15,cor=GREEN,pos=[2.6,-0.15,0])
        self.play(FadeIn(antigo),FadeIn(novo),Create(seta([-0.5,0.25,0],[0.8,0.25,0],GREEN)),run_time=1.4); self.wait(2.0)
        carimbo=caixa("proveniência:\nsessão de 11/12 ✓",w=4.1,h=1.15,cor=YELLOW,pos=[2.6,-1.85,0])
        nota_novo=rotulo("o novo\nsubstitui",pos=[5.75,-0.15,0],fs=23)
        self.play(FadeOut(antigo),Indicate(novo,color=GREEN),FadeIn(carimbo),FadeIn(nota_novo),
                  FadeOut(leg),run_time=1.5); leg=legenda("conflito reconciliado, com data e origem",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)
