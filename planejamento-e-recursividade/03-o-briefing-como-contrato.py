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


class OBriefingComoContrato(Scene):
    def construct(self):
        abertura(self, 'O briefing como contrato', Text('o que atravessa a fronteira pai–filho', font_size=32, color=GREY_B))
        leg = legenda("coordenador e subagente vivem em bolhas separadas")
        bolha_pai=Circle(radius=1.9,color=BLUE,fill_color=BLUE,fill_opacity=0.08,stroke_width=3).move_to([-3.9,0.55,0])
        pai=caixa("coordenador",w=2.6,h=0.95,cor=BLUE,pos=[-3.9,0.55,0],fs=28)
        bolha_filho=Circle(radius=1.9,color=TEAL,fill_color=TEAL,fill_opacity=0.08,stroke_width=3).move_to([3.9,0.55,0])
        filho=caixa("subagente",w=2.6,h=0.95,cor=TEAL,pos=[3.9,0.55,0],fs=28)
        nota_pai=rotulo("vê o plano\ninteiro",pos=[-3.9,2.9,0],fs=25)
        nota_filho=rotulo("vê só o\nbriefing",pos=[3.9,2.9,0],fs=25)
        self.play(Create(bolha_pai),FadeIn(pai),FadeIn(nota_pai),Create(bolha_filho),FadeIn(filho),FadeIn(nota_filho),FadeIn(leg),run_time=1.6); self.wait(2.2)
        envelope=caixa("briefing: objetivo,\nlimites e formato",w=4.1,h=1.15,cor=YELLOW,pos=[-3.9,-2.15,0])
        self.play(FadeIn(envelope,shift=UP*0.3),FadeOut(leg),run_time=1.4); leg=legenda("só o briefing atravessa a fronteira",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.0)
        self.play(envelope.animate.move_to([3.9,-2.15,0]),run_time=1.9); self.wait(1.8)
        self.play(Indicate(filho,color=TEAL),FadeOut(leg),run_time=1.4); leg=legenda("o filho trabalha no contexto próprio, isolado",TEAL); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        resumo=caixa("resumo do resultado",w=4.1,h=1.15,cor=GREEN,pos=[3.9,-2.15,0])
        self.play(FadeOut(envelope),FadeIn(resumo),run_time=1.1); envelope=resumo
        self.play(envelope.animate.move_to([-3.9,-2.15,0]),FadeOut(leg),run_time=1.9); leg=legenda("e devolve um resumo — não o contexto inteiro",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)
