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


class OFatoQueEnvelheceu(Scene):
    def construct(self):
        abertura(self, 'O fato que envelheceu', Text('memória desatualizada se autoconfirma', font_size=32, color=GREY_B))
        leg = legenda("uma preferência antiga entra na memória")
        cartao=caixa("preferência:\n\u201crespostas longas\u201d",w=4.0,h=1.2,cor=YELLOW,pos=[-3.6,0.8,0])
        nota_cartao=rotulo("gravado uma vez,\nvale p/ sempre?",pos=[-3.6,2.05,0],fs=25)
        self.play(FadeIn(cartao),FadeIn(nota_cartao),FadeIn(leg),run_time=1.3); self.wait(2.0)
        for i in range(3):
            uso=caixa(f"sessão {i+1}: resposta longa",w=4.9,h=0.7,cor=GREY_B,pos=[2.55,1.9-i*1.02,0],fs=27)  # respiro >=0.25
            self.play(FadeIn(uso,shift=RIGHT*0.3),Create(seta([-1.65,0.8,0],[0.35,1.9-i*1.02,0],YELLOW)),run_time=1.05)
            self.wait(1.25)
            self.play(Indicate(cartao,color=YELLOW),run_time=0.8)
        nota_uso=rotulo("reforça\no cartão",pos=[5.85,0.85,0],fs=23)
        self.play(FadeIn(nota_uso),FadeOut(leg),run_time=1.2); leg=legenda("cada uso reforça o cartão — mesmo vencido",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        correcao=caixa("usuário: \u201cagora prefiro\nrespostas curtas!\u201d",w=4.9,h=1.15,cor=TEAL,pos=[2.55,-1.85,0])
        self.play(FadeIn(correcao,shift=UP*0.3),run_time=1.2); self.wait(2.0)
        novo=caixa("preferência:\n\u201crespostas curtas\u201d",w=4.0,h=1.2,cor=GREEN,pos=[-3.6,0.8,0])
        self.play(FadeOut(cartao),FadeIn(novo),FadeOut(leg),run_time=1.5); cartao=novo; leg=legenda("sem correção explícita, o passado manda no presente",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)
