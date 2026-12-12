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


class PlanoExplicitoVersusReflexos(Scene):
    def construct(self):
        abertura(self, 'Plano explícito versus reflexos', Text('planejar antes ou decidir a cada passo', font_size=32, color=GREY_B))
        leg = legenda("à esquerda, o roteiro inteiro antes da partida")
        tit_e=rotulo("plano explícito",cor=BLUE,pos=[-4.1,2.7,0],fs=34)
        tit_d=rotulo("reflexos",cor=ORANGE,pos=[4.1,2.7,0],fs=34)
        div=Line([0,2.9,0],[0,-1.3,0],color=GREY,stroke_width=3)  # para antes da caixa de sintese
        self.play(FadeIn(tit_e),FadeIn(tit_d),Create(div),FadeIn(leg),run_time=1.3); self.wait(1.8)
        rota_e=VGroup(*[ponto([-5.6+i*0.95,1.7-0.55*i,0],BLUE,0.1) for i in range(4)])
        linha_e=VGroup(*[Line(rota_e[i].get_center(),rota_e[i+1].get_center(),color=BLUE,stroke_width=4) for i in range(3)])
        nota_plano=rotulo("rota decidida\nantes de agir",pos=[-4.35,-1.25,0],fs=23)
        self.play(Create(linha_e),FadeIn(rota_e),FadeIn(nota_plano),run_time=1.6); self.wait(2.0)
        pts_d=[(2.3,1.7),(3.4,1.15),(3.1,0.2),(4.6,-0.35),(5.5,-1.15)]
        rota_d=VGroup()
        for i,(x,y) in enumerate(pts_d):
            rota_d.add(ponto([x,y,0],ORANGE,0.1))
            if i>0:
                seg=Line(pts_d[i-1]+(0,),pts_d[i]+(0,),color=ORANGE,stroke_width=4)
                self.play(Create(seg),FadeIn(rota_d[-1]),run_time=0.85); self.wait(0.7)
        nota_reflexo=rotulo("decide olhando\no passo anterior",pos=[4.85,-1.95,0],fs=23)
        self.play(FadeIn(nota_reflexo),FadeOut(leg),run_time=1.2); leg=legenda("à direita, o caminho nasce passo a passo",ORANGE); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        espinha=caixa("síntese: espinha dorsal fixa\n+ etapas adaptativas",w=5.4,h=1.15,cor=GREEN,pos=[-0.4,-2.15,0],fs=28)
        self.play(FadeIn(espinha,shift=UP*0.3),FadeOut(leg),run_time=1.5); leg=legenda("planejar a estrutura, adaptar a execução",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)
